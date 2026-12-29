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
