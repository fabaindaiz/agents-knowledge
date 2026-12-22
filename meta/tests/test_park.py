"""A parked question keeps the task it blocks, because a run relaunches that task from it."""

from __future__ import annotations

from meta.tests.support import Base, bundle


class Park(Base):
    def test_a_parked_question_records_the_task_it_blocks(self) -> None:
        parked = bundle.now_park("", "which default?", "T4")

        self.assertEqual(parked, "which default? (blocks: T4)")

    def test_parking_keeps_what_was_parked_before(self) -> None:
        first = bundle.now_park("", "which default?", "T4")

        both = bundle.now_park(first, "which page?", "T7")

        self.assertEqual(both.split(bundle.NOW_PARKED),
                         ["which default? (blocks: T4)", "which page? (blocks: T7)"])

    def test_the_same_question_is_not_parked_twice(self) -> None:
        once = bundle.now_park("", "which default?", "T4")

        twice = bundle.now_park(once, "which default?", "T4")

        self.assertEqual(twice, once)

    def test_a_question_with_no_blocked_task_is_still_parked(self) -> None:
        self.assertEqual(bundle.now_park("", "is this worth it?"), "is this worth it?")

    def test_an_empty_question_is_refused_rather_than_parked_as_nothing(self) -> None:
        with self.assertRaises(bundle.RefusedError):
            bundle.now_park("", "   ", "T4")

    def test_unparking_removes_only_what_matches_and_says_how_many(self) -> None:
        parked = bundle.now_park(bundle.now_park("", "which default?", "T4"), "which page?", "T7")

        kept, gone = bundle.now_unpark(parked, "WHICH PAGE")

        self.assertEqual(kept, "which default? (blocks: T4)")
        self.assertEqual(gone, 1)

    def test_unparking_nothing_leaves_the_field_as_it_was(self) -> None:
        parked = bundle.now_park("", "which default?", "T4")

        kept, gone = bundle.now_unpark(parked, "no such question")

        self.assertEqual(kept, parked)
        self.assertEqual(gone, 0)

    def test_a_parked_question_survives_a_write_and_is_read_back(self) -> None:
        repo = self.root
        import subprocess
        subprocess.run(["git", "init", "-q", str(repo)], check=True, capture_output=True)
        bundle.now_write(repo, {"questions": bundle.now_park("", "which default?", "T4")}, session="s1")

        fields = bundle.now_read(bundle._now_dir(repo) / "s1.md")

        self.assertEqual(fields["questions"], "which default? (blocks: T4)")


class WaitsOnAQuestion(Base):
    HEAD = ["#", "Task", "State", "Waits on", "Est. (min)"]

    def test_a_task_may_wait_on_a_parked_question_and_is_listed_apart(self) -> None:
        body = [["1", "a thing", "done", "—", "10"],
                ["2", "another", "blocked", "question: which default, and who decides it?", "20"],
                ["3", "a third", "waiting", "1", "30"]]

        self.assertEqual(bundle.plan_parked(self.HEAD, body), [("2", "which default, and who decides it?")])

    def test_a_question_holding_a_comma_is_one_token_not_two(self) -> None:
        body = [["1", "a thing", "blocked", "question: this, that and the other?", "10"]]

        problems, ready = bundle._plan_waits(self.HEAD, body)

        self.assertEqual(problems, [], "the comma must not be read as a second task reference")
        self.assertEqual(ready, [])

    def test_a_task_waiting_on_tasks_is_not_a_parked_question(self) -> None:
        body = [["1", "a thing", "done", "—", "10"], ["2", "another", "waiting", "1", "20"]]

        self.assertEqual(bundle.plan_parked(self.HEAD, body), [])


class ParkingIsNotCorruptedByItsOwnPunctuation(Base):
    """A review of 2026-12-22 ran these: a question holding the separator was split in two on the next read,
    and unparking matched the `(blocks: ...)` suffix, so `unpark "task 1"` removed the ones blocking 10 and 12."""

    def test_a_question_holding_the_separator_is_refused_not_stored(self) -> None:
        with self.assertRaises(bundle.RefusedError):
            bundle.now_park("", "use a · b?", "3")

    def test_unparking_reads_the_question_and_not_the_task_it_blocks(self) -> None:
        parked = bundle.now_park(bundle.now_park("", "which default?", "task 10"), "which page?", "task 1")

        kept, gone = bundle.now_unpark(parked, "task 1")

        self.assertEqual(gone, 0, "`task 1` appears only in a blocks suffix, which is not the question")
        self.assertEqual(kept, parked)

    def test_unparking_still_matches_the_question_itself(self) -> None:
        parked = bundle.now_park(bundle.now_park("", "which default?", "task 10"), "which page?", "task 1")

        kept, gone = bundle.now_unpark(parked, "which page")

        self.assertEqual(gone, 1)
        self.assertEqual(kept, "which default? (blocks: task 10)")


class ACellMayNameBothTasksAndAQuestion(Base):
    HEAD = ["#", "Task", "State", "Waits on"]

    def rows(self, cell: str) -> list[list[str]]:
        return [["1", "a", "done", "—"], ["2", "b", "done", "—"], ["3", "c", "blocked", cell]]

    def test_a_task_and_a_question_in_one_cell_are_both_read(self) -> None:
        body = self.rows("2, question: which default?")

        problems, _ = bundle._plan_waits(self.HEAD, body)

        self.assertEqual(problems, [])
        self.assertEqual(bundle.plan_parked(self.HEAD, body), [("3", "which default?")])

    def test_a_question_holding_a_comma_is_not_cut_into_task_references(self) -> None:
        body = self.rows("question: which default, and who decides it?")

        problems, _ = bundle._plan_waits(self.HEAD, body)

        self.assertEqual(problems, [])
        self.assertEqual(bundle.plan_parked(self.HEAD, body), [("3", "which default, and who decides it?")])

    def test_a_task_number_that_is_no_row_is_still_caught_beside_a_question(self) -> None:
        body = self.rows("9, question: which default?")

        problems, _ = bundle._plan_waits(self.HEAD, body)

        self.assertTrue(any("task 9" in p for p in problems), problems)

    def test_a_row_waiting_only_on_tasks_is_ready_when_they_are_done(self) -> None:
        _, ready = bundle._plan_waits(self.HEAD, self.rows("1, 2"))

        self.assertEqual(ready, ["3"])

    def test_a_row_waiting_on_a_question_is_never_ready_on_its_own(self) -> None:
        _, ready = bundle._plan_waits(self.HEAD, self.rows("1, 2, question: which default?"))

        self.assertEqual(ready, [], "an answer, not a landing task, is what unblocks it")
