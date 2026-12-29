"""The question rules travel with the bundle (`d-5ed7e8-2cf493`): the tool's `hook question` refuses what the home's
own guard refuses, and the close counts the questions a session asked."""

from __future__ import annotations

import json
from unittest import mock

from meta.tests.support import Base, bundle, init_repo

B = bundle


def ask(*questions: dict) -> dict:
    return {"tool_name": "AskUserQuestion", "tool_input": {"questions": list(questions)}}


def question(header: str, *labels: str) -> dict:
    return {"question": "Which?", "header": header,
            "options": [{"label": label, "description": "for example X, about 10 min"} for label in labels]}


class WhatAQuestionIsMissing(Base):
    """`question_shape`: the part of principle 15 a machine can judge without guessing at meaning. Measured over
    the questions one repository's sessions composed: about a fifth did not end in a question mark, about a tenth
    had one option explained three times as fully as another — the *same fidelity* the principle asks for — and
    about a tenth carried a header past the host's cap, which the host then cut. None of the three is a matter of
    taste, and none of them needs a model to see."""

    def shape(self, **question) -> list[str]:
        return B.question_shape([{"question": "Which?", "header": "Scope", **question}])

    def options(self, *pairs) -> list[dict]:
        return [{"label": label, "description": description} for label, description in pairs]

    def test_one_option_explained_far_more_than_another_is_named(self) -> None:
        found = self.shape(options=self.options(("A", "x" * 300), ("B", "short")))
        self.assertTrue(any("fidelity" in f for f in found), found)

    def test_options_explained_alike_pass(self) -> None:
        self.assertEqual(self.shape(options=self.options(("A", "x" * 120), ("B", "y" * 100))), [])

    def test_a_header_past_the_hosts_cap_is_named_with_the_cap(self) -> None:
        found = self.shape(header="A header far too long", options=self.options(("A", "x" * 40), ("B", "y" * 40)))
        self.assertTrue(any("12" in f for f in found), found)

    def test_a_question_that_does_not_ask_is_named(self) -> None:
        found = self.shape(question="Tell me the scope.", options=self.options(("A", "x" * 40), ("B", "y" * 40)))
        self.assertTrue(any("question mark" in f for f in found), found)

    def test_an_option_with_no_description_is_named(self) -> None:
        found = self.shape(options=self.options(("A", "x" * 40), ("B", "")))
        self.assertTrue(any("no description" in f for f in found), found)

    def test_a_recommendation_that_is_not_the_first_answer_is_named(self) -> None:
        found = self.shape(options=self.options(("A", "x" * 40), ("B (Recommended)", "y" * 40)))
        self.assertTrue(any("first" in f for f in found), found)

    def test_the_recommendation_first_passes(self) -> None:
        self.assertEqual(self.shape(options=self.options(("A (Recommended)", "x" * 40), ("B", "y" * 40))), [])

    def test_two_answers_that_read_the_same_are_named(self) -> None:
        found = self.shape(options=self.options(("Cut it now", "x" * 40), ("cut it now.", "y" * 40)))
        self.assertTrue(any("same" in f for f in found), found)

    def test_the_review_more_answer_is_not_held_to_the_fidelity_rule(self) -> None:
        """It is the hook's own sentence, short by design; holding it to the others' length would make every
        repaired question report a defect the author did not write."""
        self.assertEqual(self.shape(options=self.options(("A", "x" * 300), ("B", "y" * 290),
                                                         ("Revisar más", "short"))), [])


class WhatTheHookReformulates(Base):
    """The owner, 2026-12-29: a hook does not stop everything unless it must; it reformulates where it can.
    So a defect of shape that can be mended without inventing a word is mended, and the rest is said beside
    the question, which still reaches the owner. Only what the host cannot show at all is refused."""

    def setUp(self) -> None:
        super().setUp()
        self.repo = init_repo(self.root / "repo")

    def out(self, *questions: dict) -> dict:
        text = B.hook_question(self.repo, ask(*questions))
        return json.loads(text)["hookSpecificOutput"] if text else {}

    def asked(self, **extra) -> dict:
        return {"question": "Which?", "header": "Scope", "options": [
            {"label": "A", "description": "x" * 60}, {"label": "B", "description": "y" * 60}], **extra}

    def test_a_statement_is_given_its_question_mark_and_goes_through(self) -> None:
        out = self.out(self.asked(question="Tell me the scope."))
        self.assertNotEqual(out.get("permissionDecision"), "deny")
        self.assertEqual(out["updatedInput"]["questions"][0]["question"], "Tell me the scope.?".replace(".?", "?"))

    def test_the_recommendation_is_moved_first_without_changing_a_word(self) -> None:
        out = self.out(self.asked(options=[{"label": "A", "description": "x" * 60},
                                           {"label": "B (Recommended)", "description": "y" * 60}]))
        labels = [o["label"] for o in out["updatedInput"]["questions"][0]["options"]]
        self.assertEqual(labels[0], "B (Recommended)")
        self.assertIn("A", labels)

    def test_what_cannot_be_mended_without_inventing_words_is_said_beside_it(self) -> None:
        out = self.out(self.asked(options=[{"label": "A", "description": "x" * 300},
                                           {"label": "B", "description": "y"}]))
        self.assertNotEqual(out.get("permissionDecision"), "deny")
        self.assertIn("fidelity", out.get("additionalContext", ""))

    def test_a_question_with_nothing_wrong_is_left_alone(self) -> None:
        self.assertEqual(self.out(self.asked(options=[
            {"label": "A", "description": "x" * 60}, {"label": "B", "description": "y" * 60},
            {"label": "Revisar más", "description": "z" * 60}])), {})

    def test_more_questions_than_the_host_shows_is_still_refused(self) -> None:
        out = self.out(*[self.asked(header=f"H{n}") for n in range(5)])
        self.assertEqual(out["permissionDecision"], "deny")


class TheQuestionHook(Base):
    def setUp(self) -> None:
        super().setUp()
        self.repo = init_repo(self.root / "repo")

    def decision(self, event: dict) -> str:
        out = B.hook_question(self.repo, event)
        return json.loads(out)["hookSpecificOutput"]["permissionDecision"] if out else ""

    def test_a_full_decision_question_without_review_more_is_refused(self) -> None:
        self.assertEqual(self.decision(ask(question("Scope", "A", "B", "C", "D"))), "deny")

    def test_one_with_review_more_passes(self) -> None:
        self.assertEqual(self.decision(ask(question("Scope", "A", "Revisar más"))), "")

    def repaired(self, event: dict) -> dict:
        return json.loads(B.hook_question(self.repo, event))["hookSpecificOutput"]

    def test_a_decision_question_with_room_is_repaired_not_refused(self) -> None:
        out = self.repaired(ask(question("Scope", "A", "B")))
        self.assertNotEqual(out["permissionDecision"], "deny")
        labels = [o["label"] for o in out["updatedInput"]["questions"][0]["options"]]
        self.assertEqual(labels, ["A", "B", "Review more"])

    def set_language(self, tag: str) -> None:
        mock.patch.object(B, "effective_prefs", return_value={"conversation": None, "questions": tag,
                                                              "documentation": None}).start()
        self.addCleanup(mock.patch.stopall)

    def test_the_added_answer_is_written_in_the_owners_questions_language(self) -> None:
        self.set_language("es")
        out = self.repaired(ask(question("Alcance", "A", "B")))
        labels = [o["label"] for o in out["updatedInput"]["questions"][0]["options"]]
        self.assertEqual(labels, ["A", "B", "Revisar más"])

    def test_an_answer_added_in_another_language_still_passes_the_rule(self) -> None:
        self.set_language("es")
        out = self.repaired(ask(question("Alcance", "A", "B")))
        self.assertEqual(B.question_refusals(out["updatedInput"]["questions"]), [])

    def test_a_language_the_table_does_not_hold_falls_back_to_english(self) -> None:
        self.set_language("fr")
        out = self.repaired(ask(question("Scope", "A", "B")))
        labels = [o["label"] for o in out["updatedInput"]["questions"][0]["options"]]
        self.assertEqual(labels, ["A", "B", "Review more"])

    def test_the_repaired_input_passes_the_rule(self) -> None:
        out = self.repaired(ask(question("Scope", "A", "B")))
        self.assertEqual(B.question_refusals(out["updatedInput"]["questions"]), [])

    def test_a_full_question_is_refused_with_the_text_to_paste(self) -> None:
        out = self.repaired(ask(question("Scope", "A", "B", "C", "D")))
        self.assertEqual(out["permissionDecision"], "deny")
        self.assertIn("Review more", out["permissionDecisionReason"])
        self.assertIn("replace", out["permissionDecisionReason"])

    def test_too_many_questions_are_still_refused(self) -> None:
        out = self.repaired(ask(*[question(f"Q{i}", "A", "B") for i in range(5)]))
        self.assertEqual(out["permissionDecision"], "deny")

    def test_five_questions_in_one_message_are_refused(self) -> None:
        self.assertEqual(self.decision(ask(*[question(f"Q{i}", "A", "Review more") for i in range(5)])), "deny")

    def test_a_fact_question_is_exempt(self) -> None:
        self.assertEqual(self.decision(ask(question("Fact", "yes", "no"))), "")

    def test_another_tool_is_not_read(self) -> None:
        self.assertEqual(B.hook_question(self.repo, {"tool_name": "Bash", "tool_input": {}}), "")

    def test_the_hook_is_in_the_one_table(self) -> None:
        commands = [h.get("command", "") for e in B.bundle_hooks("T")["PreToolUse"] for h in e["hooks"]]
        self.assertTrue(any("hook question " in c for c in commands))


class QuestionsCountedAtTheClose(Base):
    def test_calls_questions_and_refusals_are_counted(self) -> None:
        folder = self.root / "transcripts"
        folder.mkdir()
        lines = [
            {"message": {"role": "assistant", "content": [{"type": "tool_use", "id": "a", "name": "AskUserQuestion",
                                                           "input": {"questions": [{}, {}]}}]}},
            {"message": {"role": "user", "content": [{"type": "tool_result", "tool_use_id": "a", "is_error": True,
                                                      "content": "refused"}]}},
            {"message": {"role": "assistant", "content": [{"type": "tool_use", "id": "b", "name": "AskUserQuestion",
                                                           "input": {"questions": [{}]}}]}},
            {"message": {"role": "user", "content": [{"type": "tool_result", "tool_use_id": "b", "content": "ok"}]}},
        ]
        (folder / "s1.jsonl").write_text("\n".join(json.dumps(l) for l in lines))
        counts = B.questions_asked([folder], "s1")
        self.assertEqual(counts, {"calls": 2, "questions": 3, "refused": 1, "answered": 1})
