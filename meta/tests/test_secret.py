"""`bundle.py secret`: a value the owner types, a command uses, and the agent never sees.

`d-5ed7e8-e377bc`: a value lives in the system keychain (or a dotenv file) and enters it only through a hidden dialog
the owner types into; nothing prints a value or its length. `d-5ed7e8-89b299`: one command over any source, a
keychain service or a dotenv file; the agent sees keys and whether each is set, and runs a command with the values
in that child's environment only. `d-5ed7e8-737376`: a PostToolUse hook replaces a value and its encodings in what
a command printed; the guard admits only the known forms of `secret run`.
"""

from __future__ import annotations

import base64
import contextlib
import io
import json
import os
import stat
import subprocess
import sys
import time
from pathlib import Path
from unittest import mock
from urllib.parse import quote

from meta.tests.support import Base, bundle, git, init_repo

B = bundle
VALUE = 's3cr3t "v@l" $HOME #x\\y'  # quotes, a dollar, a hash, a backslash: every dotenv escape at once


class FakeKeychain:
    """A keychain in memory: what the real backends do, without the machine's keychain."""

    def __init__(self) -> None:
        self.items: dict[tuple[str, str], str] = {}

    def has(self, service: str, key: str) -> bool:
        return (service, key) in self.items

    def get(self, service: str, key: str) -> str | None:
        return self.items.get((service, key))

    def put(self, service: str, key: str, value: str) -> None:
        self.items[(service, key)] = value

    def delete(self, service: str, key: str) -> bool:
        return self.items.pop((service, key), None) is not None


class Secret(Base):
    def setUp(self) -> None:
        super().setUp()
        self.work = self.root / "work"
        self.work.mkdir()
        self.keychain = FakeKeychain()
        cwd = os.getcwd()
        os.chdir(self.work)
        self.addCleanup(os.chdir, cwd)
        env = mock.patch.dict(os.environ, {"CLAUDE_CODE_SESSION_ID": ""})
        env.start()
        self.addCleanup(env.stop)

    def secret(self, *argv: str, prompter=None, runner=None) -> tuple[int, str, str]:
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = B.secret_main(list(argv), backend=self.keychain, prompter=prompter, runner=runner)
        return code, out.getvalue(), err.getvalue()

    def assertNoValue(self, *texts: str, value: str = VALUE) -> None:
        for text in texts:
            self.assertNotIn(value, text)
            self.assertNotIn(str(len(value)), text)


class Dotenv(Secret):
    TEXT = ("# a comment\n"
            "export A=plain\n"
            "B='single # kept'\n"
            'C="dq \\"x\\" \\n y"\n'
            "D=bare # a trailing comment\n"
            "\n"
            'E="two\n'
            'lines"\n'
            "F=\n")

    def test_it_reads_keys_quotes_comments_and_the_export_prefix(self) -> None:
        self.assertEqual(B.dotenv_parse(self.TEXT), {"A": "plain", "B": "single # kept", "C": 'dq "x" \n y',
                                                     "D": "bare", "E": "two\nlines", "F": ""})

    def test_a_write_keeps_every_other_line_and_leaves_the_file_to_the_owner_alone(self) -> None:
        path = self.work / ".env"
        path.write_text(self.TEXT)
        os.chmod(path, 0o644)
        source = B.secret_source(str(path))
        source.set("A", VALUE)
        source.set("G", "new")
        text = path.read_text()
        self.assertTrue(text.startswith("# a comment\nexport A="), text)
        self.assertIn("D=bare # a trailing comment\n", text)
        self.assertEqual(B.dotenv_parse(text)["A"], VALUE)
        self.assertEqual(B.dotenv_parse(text)["G"], "new")
        self.assertEqual(stat.S_IMODE(path.stat().st_mode), 0o600)

    def test_awkward_values_survive_a_write_and_a_read(self) -> None:
        source = B.secret_source(str(self.work / "x.env"))
        for value in (VALUE, "it's", "a\nb", "tab\there", "`cmd`", "ünï", "a=b", " lead"):
            with self.subTest(value=value):
                source.set("K", value)
                self.assertEqual(B.dotenv_parse((self.work / "x.env").read_text())["K"], value)
        self.assertEqual(stat.S_IMODE((self.work / "x.env").stat().st_mode), 0o600)

    def test_remove_and_rename_keep_the_rest(self) -> None:
        path = self.work / ".env"
        path.write_text(self.TEXT)
        source = B.secret_source(str(path))
        self.assertTrue(source.remove("E"))
        source.rename("B", "B2")
        data = B.dotenv_parse(path.read_text())
        self.assertNotIn("E", data)
        self.assertEqual(data["B2"], "single # kept")
        self.assertNotIn("B", data)
        self.assertIn("# a comment", path.read_text())
        with self.assertRaises(B.SecretError):
            source.rename("A", "C")  # a rename never overwrites a key


class Commands(Secret):
    def test_keys_names_each_key_and_whether_it_is_set_never_a_value(self) -> None:
        (self.work / ".env").write_text(f"A={B._dotenv_quote(VALUE)}\nEMPTY=\n")
        code, out, err = self.secret("keys", ".env")
        self.assertEqual(code, 0)
        self.assertEqual(out.split(), ["A", "set", "EMPTY", "empty"])
        self.assertNoValue(out, err)

    def test_ask_stores_what_the_owner_typed_and_says_only_that(self) -> None:
        asked = []
        code, out, err = self.secret("ask", "keychain:svc", "TOKEN",
                                     prompter=lambda text: asked.append(text) or VALUE)
        self.assertEqual((code, out.strip()), (0, "TOKEN stored"))
        self.assertNoValue(out, err)
        self.assertEqual(self.keychain.get("svc", "TOKEN"), VALUE)
        self.assertIn("TOKEN", asked[0])  # the dialog names what it asks for and where it goes
        self.assertIn("svc", asked[0])
        code, out, _ = self.secret("keys", "keychain:svc")
        self.assertEqual(out.split(), ["TOKEN", "set"])

    def test_a_cancelled_or_empty_dialog_changes_nothing(self) -> None:
        for answer in (None, ""):
            with self.subTest(answer=answer):
                code, out, err = self.secret("ask", ".env", "K", prompter=lambda text: answer)
                self.assertEqual(code, 1)
                self.assertIn("K unchanged", out + err)
                self.assertFalse((self.work / ".env").exists())

    def test_the_keychain_index_holds_names_only(self) -> None:
        self.secret("ask", "keychain:svc", "A", prompter=lambda text: VALUE)
        self.secret("ask", "keychain:svc", "B", prompter=lambda text: "other-value")
        self.secret("mv", "keychain:svc", "B", "C")
        index = B._secrets_dir() / "svc.keys"
        self.assertEqual(index.read_text().split(), ["A", "C"])
        self.assertEqual(stat.S_IMODE(index.stat().st_mode), 0o600)
        self.assertEqual(stat.S_IMODE(index.parent.stat().st_mode), 0o700)
        self.assertEqual(self.keychain.get("svc", "C"), "other-value")
        self.assertIsNone(self.keychain.get("svc", "B"))
        code, out, _ = self.secret("rm", "keychain:svc", "A")
        self.assertEqual((code, out.strip()), (0, "A removed"))
        self.assertEqual(index.read_text().split(), ["C"])
        self.assertIsNone(self.keychain.get("svc", "A"))

    def test_a_key_or_service_name_out_of_form_is_refused(self) -> None:
        for argv in (("ask", "keychain:svc", "BAD NAME"), ("ask", "keychain:svc", "9X"), ("keys", "keychain:../x"), ("keys", "keychain:")):
            with self.subTest(argv=argv):
                code, _, err = self.secret(*argv, prompter=lambda text: VALUE)
                self.assertEqual(code, 2)
                self.assertIn("secret", err)

    def test_run_hands_the_values_to_the_child_alone_and_passes_its_status(self) -> None:
        self.keychain.put("svc", "TOKEN", VALUE)
        (B._secrets_dir()).mkdir(parents=True, exist_ok=True)
        (B._secrets_dir() / "svc.keys").write_text("TOKEN\n")
        (self.work / ".env").write_text("OTHER=two\n")
        script = self.work / "child.py"
        script.write_text("import os, sys\n"
                          f"sys.exit(7 if os.environ.get('TOKEN') == {VALUE!r} and os.environ.get('OTHER') == 'two' "
                          "else 3)\n")
        seen = []

        def runner(argv, env=None, **kwargs):
            seen.append(argv)
            return subprocess.run(argv, env=env, **kwargs)

        code, out, err = self.secret("run", "keychain:svc", ".env", "--", sys.executable, str(script), runner=runner)
        self.assertEqual(code, 7)  # the child's own status: 7 when it saw both values
        self.assertNoValue(out, err, *[" ".join(a) for a in seen])
        self.assertNotIn("TOKEN", os.environ)

    def test_run_names_its_command_after_a_double_dash(self) -> None:
        for argv in (("run", ".env", "ls"), ("run", "--", "ls"), ("run", ".env", "--")):
            with self.subTest(argv=argv):
                self.assertEqual(self.secret(*argv)[0], 2)

    def test_a_missing_program_is_said_with_the_shells_status(self) -> None:
        (self.work / ".env").write_text("A=1\n")
        code, _, err = self.secret("run", ".env", "--", "no-such-program-here")
        self.assertEqual(code, 127)
        self.assertIn("no-such-program-here", err)

    def test_a_session_remembers_the_sources_it_used_never_their_values(self) -> None:
        (self.work / ".env").write_text(f"A={B._dotenv_quote(VALUE)}\n")
        with mock.patch.dict(os.environ, {"CLAUDE_CODE_SESSION_ID": "s-1"}):
            self.secret("run", ".env", "keychain:svc", "--", sys.executable, "-V")
        self.assertEqual(B._secret_remembered("s-1"), [str(self.work / ".env"), "keychain:svc"])
        record = next((B._secrets_dir() / "sessions").iterdir())
        self.assertNoValue(record.read_text())

    def test_old_session_records_are_dropped(self) -> None:
        sessions = B._secrets_dir() / "sessions"
        sessions.mkdir(parents=True)
        old = sessions / "old.txt"
        old.write_text("keychain:x\n")
        made = time.time()
        os.utime(old, (made, made))
        B._secret_remember(["keychain:y"], "new", clock=lambda: made + 6 * B.DAY_SECONDS)
        self.assertTrue(old.exists())  # a week is the limit, read on the clock given
        B._secret_remember(["keychain:y"], "new", clock=lambda: made + 8 * B.DAY_SECONDS)
        self.assertFalse(old.exists())
        self.assertEqual(B._secret_remembered("new"), ["keychain:y"])


class Backends(Secret):
    def test_the_macos_keychain_gets_the_value_on_standard_input_never_in_argv(self) -> None:
        calls = []

        def run(argv, input=None, **kwargs):
            calls.append((argv, input))
            if argv[1:2] == ["find-generic-password"]:
                return subprocess.CompletedProcess(argv, 0, "", 'password: "x"\n')
            return subprocess.CompletedProcess(argv, 0, "", "")

        mac = B.MacKeychain(run=run)
        mac.put("svc", "K", VALUE)
        argv, given = calls[0]
        self.assertEqual(argv, ["security", "-i"])
        self.assertIn(VALUE.encode().hex(), given)
        self.assertTrue(all(VALUE not in " ".join(a) for a, _ in calls))

    def test_the_macos_keychain_reads_both_forms_security_prints(self) -> None:
        for stderr, value in (('password: "plain"\n', "plain"),
                              ('password: 0x6E61C3AF7665  "na\\303\\257ve"\n', "naïve"),
                              ('password: 0x612022712220625C2063  "a "q" b\\134 c"\n', 'a "q" b\\ c')):
            with self.subTest(value=value):
                mac = B.MacKeychain(run=lambda argv, **kw: subprocess.CompletedProcess(argv, 0, "", stderr))
                self.assertEqual(mac.get("svc", "K"), value)
        missing = B.MacKeychain(run=lambda argv, **kw: subprocess.CompletedProcess(argv, 44, "", "not found"))
        self.assertIsNone(missing.get("svc", "K"))

    def test_the_machine_chooses_its_keychain_and_a_private_file_only_without_one(self) -> None:
        self.assertIsInstance(B.keychain_backend("darwin", lambda n: "/usr/bin/" + n), B.MacKeychain)
        self.assertIsInstance(B.keychain_backend("linux", lambda n: "/usr/bin/" + n if n == "secret-tool" else None),
                              B.SecretToolKeychain)
        files = B.keychain_backend("linux", lambda n: None)
        self.assertIsInstance(files, B.FileKeychain)
        files.put("svc", "K", VALUE)
        self.assertEqual(files.get("svc", "K"), VALUE)
        path = B._secrets_dir() / "svc.env"
        self.assertEqual(stat.S_IMODE(path.stat().st_mode), 0o600)
        self.assertEqual(stat.S_IMODE(path.parent.stat().st_mode), 0o700)

    def test_the_default_prompter_never_falls_back_to_a_visible_read(self) -> None:
        with mock.patch.object(B.sys, "platform", "linux"), mock.patch.object(B.shutil, "which", lambda n: None), \
                mock.patch.object(B.sys, "stdin", io.StringIO("typed\n")):
            with self.assertRaises(B.SecretError):
                B.secret_prompt("value of K")


class Redaction(Secret):
    def test_a_value_and_its_encodings_become_its_name(self) -> None:
        raw = VALUE.encode()
        printed = "\n".join([f"raw {VALUE}", f"b64 {base64.b64encode(raw).decode()}",
                             f"url {quote(VALUE, safe='')}", f"hex {raw.hex()}",
                             f"basic {base64.b64encode(b'user:' + raw).decode()}",
                             f"b64url {base64.urlsafe_b64encode(raw).decode().rstrip('=')}"])
        out = B.redact_secrets(printed, {"TOKEN": VALUE})
        self.assertEqual(out.count("[secret:TOKEN]"), 6, out)
        for form in B.secret_forms(VALUE):
            self.assertNotIn(form, out)

    def test_the_hook_replaces_what_the_model_sees_and_keeps_the_output_shape(self) -> None:
        (self.work / ".env").write_text(f"A={B._dotenv_quote(VALUE)}\n")
        response = {"stdout": f"got {VALUE}\n", "stderr": "", "interrupted": False, "isImage": False}
        event = {"tool_name": "Bash", "cwd": str(self.work), "session_id": "s-2",
                 "tool_input": {"command": "python3 .agents/tools/bundle.py secret run .env -- ./deploy"},
                 "tool_response": response}
        out = json.loads(B.hook_redact(self.work, event))["hookSpecificOutput"]
        self.assertEqual(out["hookEventName"], "PostToolUse")
        self.assertEqual(out["updatedToolOutput"], {**response, "stdout": "got [secret:A]\n"})

    def test_a_later_command_is_redacted_from_the_sources_the_session_used(self) -> None:
        (self.work / ".env").write_text(f"A={B._dotenv_quote(VALUE)}\n")
        first = {"tool_name": "Bash", "cwd": str(self.work), "session_id": "s-3",
                 "tool_input": {"command": "bundle.py secret run .env -- ./server > log.txt"},
                 "tool_response": {"stdout": "", "stderr": ""}}
        self.assertEqual(B.hook_redact(self.work, first), "")
        later = {**first, "tool_input": {"command": "tail log.txt"}, "tool_response": {"stdout": VALUE, "stderr": ""}}
        out = json.loads(B.hook_redact(self.work, later))
        self.assertEqual(out["hookSpecificOutput"]["updatedToolOutput"]["stdout"], "[secret:A]")

    def test_the_hook_is_silent_with_nothing_to_hide(self) -> None:
        event = {"tool_name": "Bash", "cwd": str(self.work), "session_id": "s-4",
                 "tool_input": {"command": "ls"}, "tool_response": {"stdout": "a b", "stderr": ""}}
        self.assertEqual(B.hook_redact(self.work, event), "")
        self.assertEqual(B.hook_redact(self.work, {"tool_name": "Read"}), "")

    def test_the_cli_wires_the_hook(self) -> None:
        self.assertIn("redact", B.HOOKS)


class Admission(Base):
    """B2 and B3: the guard refuses a direct read of a dotenv file or a keychain's dump, admits `bundle.py secret`,
    and admits `secret run` only with a command that cannot print the environment."""

    def setUp(self) -> None:
        super().setUp()
        self.repo = init_repo(self.root / "repo")
        home = mock.patch.dict(os.environ, {"HOME": str(self.root / "home")})
        home.start()
        self.addCleanup(home.stop)

    def verdict(self, command: str) -> tuple[str, str]:
        return B.guard_verdict(self.repo, command, cwd=self.repo)

    def test_the_secret_command_itself_passes(self) -> None:
        for command in ("python3 .agents/tools/bundle.py secret keys .env",
                        "python3 .agents/tools/bundle.py secret ask .env.local API_KEY",
                        "python3 -I .agents/tools/bundle.py secret rm .env K",
                        "bundle.py secret mv .env OLD NEW",
                        "python3 .agents/tools/bundle.py secret run .env keychain:svc -- npm test",
                        "python3 .agents/tools/bundle.py secret run .env -- python3 scripts/deploy.py --dry-run",
                        "python3 .agents/tools/bundle.py secret run .env -- curl -sS https://example.org | head"):
            with self.subTest(command=command):
                self.assertEqual(self.verdict(command)[0], "")

    def test_a_direct_read_of_a_dotenv_file_or_the_keychain_is_refused(self) -> None:
        for command in ("cat .env", "cat .envrc", "head .env.production", "cat ~/.config/agent-guides/secrets/svc.env",
                        "security find-generic-password -s svc -a K -w", "security find-generic-password -gs svc",
                        "security find-internet-password -s host -w", "security dump-keychain -d",
                        "security -i", "/usr/bin/security export -k login.keychain",
                        "secret-tool lookup service svc", "secret-tool search --all service svc",
                        "sh -c 'security find-generic-password -s svc -w'"):
            with self.subTest(command=command):
                self.assertEqual(self.verdict(command)[0], "deny")

    def test_reading_a_keychain_items_attributes_passes(self) -> None:
        self.assertEqual(self.verdict("security find-generic-password -s svc -a K")[0], "")

    def test_secret_run_refuses_a_command_that_prints_the_environment_and_says_why(self) -> None:
        tool = "python3 .agents/tools/bundle.py secret run .env --"
        for cmd, why in (("sh -c 'echo $KEY'", "shell"), ("bash", "shell"), ("env", "environment"),
                         ("printenv KEY", "environment"), ("env bash -c x", "shell"),
                         ("python3 -c 'import os; print(os.environ)'", "inline"), ("node -e 'x'", "inline"),
                         ("python3", "inline"), ("awk 'BEGIN{print ENVIRON[\"K\"]}'", "ENVIRON"),
                         ("jq -n env", "env"), ("cat /proc/self/environ", "environ"),
                         ("xargs sh", "shell"), ("cat .env", "secret"), ("ps eww", "ps")):
            with self.subTest(cmd=cmd):
                decision, reason = self.verdict(f"{tool} {cmd}")
                self.assertEqual(decision, "deny")
                self.assertIn(why, reason)

    def test_secret_run_without_its_double_dash_is_refused(self) -> None:
        decision, reason = self.verdict("python3 .agents/tools/bundle.py secret run .env npm test")
        self.assertEqual(decision, "deny")
        self.assertIn("--", reason)

    def test_another_script_named_after_the_tool_is_not_the_tool_run_through_python(self) -> None:
        self.assertEqual(self.verdict("python3 -c 'x' bundle.py secret keys .env")[0], "deny")


class Wiring(Base):
    def test_the_core_plugin_redacts_after_every_bash_command(self) -> None:
        from meta.tests.support import release
        hooks = json.loads(release().plugin_outputs()["plugins/ag-core/hooks/hooks.json"])["hooks"]
        bash = [e for e in hooks["PostToolUse"] if "Bash" in e.get("matcher", "").split("|")]
        self.assertEqual(len(bash), 1)
        self.assertIn("hook redact", bash[0]["hooks"][0]["command"])
        self.assertTrue({"Bash", "Read", "Grep", "BashOutput"} <= set(bash[0]["matcher"].split("|")))


class ReviewFindings(Secret):
    """The isolated review of the lane: each finding a test that fails without its fix."""

    def bash(self, command: str, stdout: str, session: str = "r") -> dict:
        return {"tool_name": "Bash", "cwd": str(self.work), "session_id": session,
                "tool_input": {"command": command}, "tool_response": {"stdout": stdout, "stderr": ""}}

    def test_a_source_that_cannot_be_read_withholds_the_output_and_is_never_remembered(self) -> None:
        (self.work / "blob.env").write_bytes(b"\xff\xfeA=\x00\x81\n")
        out = json.loads(B.hook_redact(self.work, self.bash("bundle.py secret keys blob.env", "anything")))
        shown = out["hookSpecificOutput"]["updatedToolOutput"]["stdout"]
        self.assertIn("withheld", shown)
        self.assertIn("blob.env", shown)
        self.assertEqual(B._secret_remembered("r"), [])
        with mock.patch.dict(os.environ, {"CLAUDE_CODE_SESSION_ID": "r2"}):
            code, out, err = self.secret("keys", "blob.env")
        self.assertEqual(code, 2)
        self.assertEqual(B._secret_remembered("r2"), [])

    def test_a_redaction_that_fails_withholds_the_output(self) -> None:
        (self.work / ".env").write_text(f"A={B._dotenv_quote(VALUE)}\n")
        with mock.patch.object(B, "redact_secrets", side_effect=RuntimeError("boom")):
            out = json.loads(B.hook_redact(self.work, self.bash("bundle.py secret run .env -- ./x", VALUE)))
        self.assertNotIn(VALUE, json.dumps(out))
        self.assertIn("withheld", out["hookSpecificOutput"]["updatedToolOutput"]["stdout"])
        event = json.dumps(self.bash("ls", VALUE))
        with mock.patch.dict(B.HOOKS, {"redact": mock.Mock(side_effect=RuntimeError("boom"))}), \
                mock.patch.object(B.sys, "stdin", io.StringIO(event)):
            printed = io.StringIO()
            with contextlib.redirect_stdout(printed), contextlib.redirect_stderr(io.StringIO()):
                B.main(["hook", "redact", "--repo", str(self.work)])
        self.assertNotIn(VALUE, printed.getvalue())
        self.assertIn("withheld", json.loads(printed.getvalue())["hookSpecificOutput"]["updatedToolOutput"]["stdout"])

    def test_a_read_or_a_search_after_the_session_used_a_source_is_redacted(self) -> None:
        (self.work / ".env").write_text(f"A={B._dotenv_quote(VALUE)}\n")
        B.hook_redact(self.work, self.bash("bundle.py secret run .env -- ./server > log.txt", ""))
        read = {"tool_name": "Read", "session_id": "r", "tool_input": {"file_path": "log.txt"},
                "tool_response": {"type": "text", "file": {"filePath": "log.txt", "content": f"x {VALUE} y"}}}
        out = json.loads(B.hook_redact(self.work, read))["hookSpecificOutput"]["updatedToolOutput"]
        self.assertEqual(out["file"]["content"], "x [secret:A] y")
        grep = {"tool_name": "Grep", "session_id": "r", "tool_input": {}, "tool_response": {"content": VALUE}}
        self.assertIn("[secret:A]", B.hook_redact(self.work, grep))

    def test_a_source_must_be_named_like_a_dotenv_file(self) -> None:
        for name in ("id_rsa", "notes.txt", "credentials"):
            (self.work / name).write_text("QUJDREVGR0g=\n")
            with self.subTest(name=name):
                code, out, err = self.secret("keys", name)
                self.assertEqual(code, 2)
                self.assertNotIn("QUJD", out + err)
        for name in (".env", ".env.local", "prod.env", ".envrc"):
            (self.work / name).write_text("A=1\n")
            with self.subTest(name=name):
                self.assertEqual(self.secret("keys", name)[0], 0)

    def test_a_key_may_hold_dots_and_dashes(self) -> None:
        code, out, _ = self.secret("ask", ".env", "a.b-c", prompter=lambda text: "value-long-enough")
        self.assertEqual((code, out.strip()), (0, "a.b-c stored"))

    def test_a_value_shorter_than_eight_characters_is_never_redacted(self) -> None:
        text = "PORT 3000 DEBUG true NAME abcdefg"
        self.assertEqual(B.redact_secrets(text, {"PORT": "3000", "DEBUG": "true", "NAME": "abcdefg"}), text)
        self.assertEqual(B.redact_secrets("k abcdefgh", {"K": "abcdefgh"}), "k [secret:K]")

    def test_a_json_escaped_value_is_redacted(self) -> None:
        out = B.redact_secrets(json.dumps({"k": VALUE}), {"TOKEN": VALUE})
        self.assertIn("[secret:TOKEN]", out)
        self.assertNotIn("v@l", out)

    def test_a_child_killed_by_a_signal_exits_as_the_shell_reports_it(self) -> None:
        (self.work / ".env").write_text("A=1\n")
        code, _, _ = self.secret("run", ".env", "--", sys.executable, "-c",
                                 "import os, signal; os.kill(os.getpid(), signal.SIGTERM)")
        self.assertEqual(code, 143)

    def test_a_write_goes_through_a_link_and_keeps_line_ends_and_comments(self) -> None:
        real = self.work / "real.env"
        real.write_text("A=1 # keep me\r\nB=2\r\n")
        link = self.work / ".env"
        link.symlink_to(real)
        B.secret_source(str(link)).set("A", "x y")
        self.assertTrue(link.is_symlink())
        text = real.read_bytes().decode()
        self.assertEqual(text, "A='x y' # keep me\r\nB=2\r\n")
        self.assertEqual(B.dotenv_parse(text), {"A": "x y", "B": "2"})

    def test_a_value_needing_no_escape_is_single_quoted(self) -> None:
        for value in ("a^b~c%", "a$b", "a b"):
            with self.subTest(value=value):
                self.assertEqual(B._dotenv_quote(value), f"'{value}'")


class ReviewAdmission(Admission):
    def test_an_expansion_in_a_bundle_call_is_refused(self) -> None:
        tool = "python3 .agents/tools/bundle.py"
        for command in (f"{tool} secret run keychain:s -- $(echo env)", f"{tool} secret run keychain:s -- `echo env`",
                        f'{tool} secret run keychain:s -- "$CMD"', f'{tool} secret run keychain:s -- "${{E:-env}}"',
                        f"S=secret; {tool} $S run keychain:s -- env", f"{tool} secret $(echo run) keychain:s -- env",
                        f"{tool} secret run $SRC -- npm test", "python3 $(echo bundle.py) secret run keychain:s -- env"):
            with self.subTest(command=command):
                self.assertEqual(self.verdict(command)[0], "deny")

    def test_a_source_not_named_like_a_dotenv_file_is_refused(self) -> None:
        tool = "python3 .agents/tools/bundle.py secret"
        for command in (f"{tool} keys ~/.ssh/id_rsa", f"{tool} rm notes.txt K", f"{tool} mv /etc/passwd A B",
                        f"{tool} run ~/.aws/credentials -- npm test"):
            with self.subTest(command=command):
                self.assertEqual(self.verdict(command)[0], "deny")
        self.assertEqual(self.verdict(f"{tool} keys prod.env")[0], "")

    def test_more_commands_that_print_the_environment_are_refused(self) -> None:
        tool = "python3 .agents/tools/bundle.py secret run keychain:s --"
        for cmd in ("bun -e x", "deno eval x", "lua -e x", "Rscript -e x", "osascript -e x", "osascript",
                    "pwsh -c x", "node --print=x", "node --eval=x", "node -p x", "find . -exec sh -c x ;",
                    "find . -execdir env ;", "script -q /dev/null sh", "busybox sh", "uv run python -c x",
                    "npx -y node -e x", "git -c core.pager=env log", "git -c 'alias.x=!env' x",
                    "python3 /dev/stdin", "cat /proc/1/env*", "cat /proc/*/environ", "ps eww"):
            with self.subTest(cmd=cmd):
                self.assertEqual(self.verdict(f"{tool} {cmd}")[0], "deny")
        for cmd in ("find . -name x", "uv run pytest", "git log", "npx prettier --check .", "node server.js"):
            with self.subTest(cmd=cmd):
                self.assertEqual(self.verdict(f"{tool} {cmd}")[0], "")

    def test_a_secret_path_is_read_after_normalising_it(self) -> None:
        for command in ("cat ~/.config/agent-guides/./secrets/x.env", "cat ~/.config//agent-guides/secrets/x.env",
                        "cat ~/.config/agent-guides/../agent-guides/secrets/a",
                        "cd ~/.config/agent-guides && cat secrets/svc.keys", "cat .en?", "cat .e*", "cat ~/.ss?/id_rsa",
                        "grep -r token ~/.config", "grep -r token ~/.config/agent-guides", "rg token ~/.config",
                        f"cat {B._secrets_dir()}/svc.env"):
            with self.subTest(command=command):
                self.assertEqual(self.verdict(command)[0], "deny")
        self.assertEqual(self.verdict("cat *.md")[0], "")
        self.assertEqual(self.verdict("grep -r token ~/.config/nvim")[0], "")


class SecondReview(Admission):
    """The second review of the lane: a glob inside a segment of the secrets folder, and git reading a dotenv file."""

    def test_a_glob_that_could_expand_into_the_secrets_folder_is_refused(self) -> None:
        for command in ("cat ~/.config/agent-guides/sec*/x.env", "cat ~/.config/agent-*/secrets/svc.keys",
                        "cat ~/.config/agent-guides/s?crets/a", "cat ~/.c*/agent-guides/secrets/a",
                        f"cat {B._secrets_dir().parent}/se*/svc.env"):
            with self.subTest(command=command):
                self.assertEqual(self.verdict(command)[0], "deny")
        self.assertEqual(self.verdict("cat ~/.config/agent-guides/pref*.toml")[0], "")

    def test_git_reading_a_dotenv_file_is_refused(self) -> None:
        for command in ("git show HEAD:.env", "git show :.env", "git show HEAD:config/.env.local",
                        "git diff --no-index /dev/null .env", "git cat-file -p HEAD:.env", "git log -p -- .env",
                        "git grep . -- .env", "git blame .env", "git -C sub show HEAD:.envrc"):
            with self.subTest(command=command):
                self.assertEqual(self.verdict(command)[0], "deny")
        for command in ("git log -- .env", "git rm --cached .env", "git check-ignore .env",
                        "git show HEAD:.env.example", "git commit -m 'keep .env out'"):
            with self.subTest(command=command):
                self.assertEqual(self.verdict(command)[0], "")
