"""The question rules travel with the bundle (`d-5ed7e8-2cf493`): the tool's `hook question` refuses what the home's
own guard refuses, and the close counts the questions a session asked."""

from __future__ import annotations

import json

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

    def test_a_decision_question_without_review_more_is_refused(self) -> None:
        self.assertEqual(self.decision(ask(question("Scope", "A", "B"))), "deny")

    def test_one_with_review_more_passes(self) -> None:
        self.assertEqual(self.decision(ask(question("Scope", "A", "Revisar más"))), "")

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
