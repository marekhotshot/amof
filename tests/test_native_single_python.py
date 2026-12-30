"""One governed existing Python source, with an offline model and parent actuator."""

from copy import deepcopy
from hashlib import sha256
from io import BytesIO
import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

from amof.execution_backends import amof_native as native


def tool(name, **args):
    return {"role": "assistant", "tool_calls": [
        {"id": "call-" + name, "function": {"name": name, "arguments": json.dumps(args)}}]}


def edit(before="one", after="two"):
    return tool("replace_text", path="main.py", expected_old=before, replacement=after,
                expected_file_sha256=sha256(f"value = '{before}'\n".encode()).hexdigest())


DONE = {"role": "assistant", "content": "Changed the value in main.py. Parent validation pending."}


class SinglePythonTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.workspace = self.root / "work"
        self.workspace.mkdir()
        self.source = self.workspace / "main.py"
        self.source.write_text("value = 'one'\n", encoding="utf-8")
        (self.workspace / "test_main.py").write_text("import main\n", encoding="utf-8")
        (self.root / "run").mkdir()
        for args in (["init", "-q"], ["add", "."], ["-c", "user.name=Fixture", "-c", "user.email=t@example.invalid",
                                                   "-c", "commit.gpgsign=false", "commit", "-qm", "base"]):
            subprocess.run(["git", *args], cwd=self.workspace, check=True, capture_output=True)
        self.calls = []
        self.requests = []

    def execute(self, replies, *, runner="amof-native-ticket-write", paths=None, governed="1", parent="ok"):
        paths = paths or ["main.py"]
        selection = native.build_selection(runner_id=runner, requested_capabilities=["read", "bounded_write"],
            approve_writable_roots=paths, readable_root=str(self.workspace), timeout_seconds=30)
        env = {"AMOF_NATIVE_EXACT_CODE_SCOPE_JSON": json.dumps(paths), "AMOF_NATIVE_GOVERNED_WRITE": governed,
               "AMOF_NATIVE_WRITE_SOCKET": "offline", "AMOF_NATIVE_WRITE_TOKEN": "fixture",
               "AMOF_NATIVE_SCRIPT": "", "AMOF_NATIVE_RUN_ID": "amof-native-fixture"}
        script = iter(replies)

        def chat(**kwargs):
            self.calls.append(deepcopy((kwargs["messages"], kwargs["tools"])))
            reply = next(script)
            return {"choices": [{"message": reply, "finish_reason": reply.get("_finish", "stop")}]}

        def reply(data):
            request = json.loads(data)
            self.requests.append(request)
            self.assertEqual(request["contract"], "amof.native_edit/v1")
            self.assertEqual(request["path"], "main.py")
            before = self.source.read_bytes()
            digest = sha256(before).hexdigest()
            if parent == "denied" or request["expected_file_sha256"] != digest:
                result = {"status": "DENIED", "reason": "stale hash"}
            elif parent == "missing":
                result = {"status": "COMPLETED"}
            elif parent == "unchanged":
                result = {"status": "COMPLETED", "actual_sha256": digest}
            else:
                self.assertEqual(before.count(request["expected_old"].encode()), 1)
                after = before.replace(request["expected_old"].encode(), request["replacement"].encode())
                if parent != "no_diff":
                    self.source.write_bytes(after)
                result = {"status": "COMPLETED", "actual_sha256": sha256(after).hexdigest()}
            conn.makefile.return_value = BytesIO(json.dumps(result).encode() + b"\n")

        with (patch.dict(os.environ, env),
              patch.object(native, "runtime_health", return_value={"ready": True}),
              patch.object(native, "_run_dir", return_value=self.root / "run"),
              patch.object(native, "_inference_transport", return_value=native.TRANSPORT_REMOTE_IAL),
              patch.object(native, "_chat_completion", side_effect=chat),
              patch("socket.socket") as socket):
            conn = socket.return_value.__enter__.return_value
            conn.sendall.side_effect = reply
            return native.run(manifest={"repos": [{"path": str(self.workspace)}]}, goal="Change the requested value.",
                              request_id="offline", studio_session_id=None, selection=selection, model="fixture")

    def test_real_edit_and_final_text_preserve_source_context_and_parent_hash(self):
        before = deepcopy(native._TOOL_SPECS)
        result = self.execute([tool("read_file", path="main.py"), edit(), DONE])
        self.assertEqual((result["status"], result["exit_code"]), ("completed", 0))
        self.assertEqual(result["changed_paths"], ["main.py"])
        self.assertEqual(self.source.read_text(), "value = 'two'\n")
        self.assertEqual(len(self.requests), 1)
        for messages, offered in self.calls:
            self.assertEqual({s["function"]["name"] for s in offered}, {"read_file", "replace_text"})
            for spec in offered:
                self.assertEqual(spec["function"]["parameters"]["properties"]["path"]["enum"], ["main.py"])
            prompt, = [m["content"] for m in messages if m["role"] == "user"]
            self.assertIn("Change the requested value.", prompt)
            self.assertNotIn("README.md", prompt)
            self.assertNotIn("create_or_update", prompt)
            self.assertIn("The parent owns validation", prompt)
        messages, _ = self.calls[-1]
        self.assertIn("value = 'one'", str([m["content"] for m in messages if m["role"] == "tool"][0]))
        self.assertIn(sha256(self.source.read_bytes()).hexdigest(), messages[-1]["content"])
        self.assertIn("answer in final text now and stop", messages[-1]["content"])
        self.assertIn("Do not write reports", messages[-1]["content"])
        self.assertEqual(native._TOOL_SPECS, before)

    def test_repair_keeps_prior_diff_and_records_edit_to_the_same_path(self):
        self.source.write_text("value = 'two'\n", encoding="utf-8")
        seed = {"main.py": sha256(self.source.read_bytes()).hexdigest()}
        with patch.dict(os.environ, {"AMOF_NATIVE_REPAIR_SEED_JSON": json.dumps(seed)}):
            result = self.execute([edit("two", "three"), DONE])
        self.assertEqual(result["status"], "completed")
        self.assertEqual(result["changed_paths"], ["main.py"])
        self.assertEqual(self.source.read_text(), "value = 'three'\n")

    def test_repair_blocks_stale_seed_before_worker(self):
        self.source.write_text("value = 'two'\n", encoding="utf-8")
        with patch.dict(os.environ, {"AMOF_NATIVE_REPAIR_SEED_JSON": json.dumps({"main.py": "a" * 64})}):
            result = self.execute([])
        self.assertEqual(result["stop_reason"], "repair_seed_rejected")
        self.assertEqual(self.calls, [])
        self.assertEqual(self.source.read_text(), "value = 'two'\n")

    def test_second_same_file_edit_can_use_the_updated_hash(self):
        result = self.execute([edit(), edit("two", "three"), DONE])
        self.assertEqual(result["status"], "completed")
        self.assertEqual(self.source.read_text(), "value = 'three'\n")
        self.assertEqual(len(self.requests), 2)

    def test_extra_writes_are_refused_before_parent_even_after_valid_edit(self):
        for name, path in (("write_file", ".amof/verification-result.md"), ("write_file", "main.py"),
                           ("replace_text", "README.md"), ("run_shell", "main.py"), ("read_file", "test_main.py")):
            with self.subTest(name=name, path=path):
                self.source.write_text("value = 'one'\n")
                self.requests.clear()
                result = self.execute([edit(), tool(name, path=path, content="not allowed"), DONE])
                self.assertEqual((result["status"], result["stop_reason"]), ("failed", "exact_python_tool_failed"))
                self.assertNotEqual(result["exit_code"], 0)
                self.assertEqual(len(self.requests), 1)
                self.assertFalse((self.workspace / ".amof").exists())
                self.assertFalse((self.workspace / "README.md").exists())

    def test_missing_or_unconfirmed_change_and_refusal_never_succeed(self):
        for scenario, replies, parent in (
            ("prose", [DONE], "ok"), ("denied", [edit(), DONE], "denied"),
            ("no hash", [edit(), DONE], "missing"), ("same hash", [edit(), DONE], "unchanged"),
            ("no diff", [edit(), DONE], "no_diff"), ("empty", [edit(), {}], "ok"),
            ("refusal", [edit(), {"refusal": "denied"}], "ok"),
            ("truncation", [edit(), {**DONE, "_finish": "length"}], "ok"),
            ("malformed content", [edit(), {"content": {"ok": True}}], "ok"),
            ("malformed tools", [edit(), {**DONE, "tool_calls": "invalid"}], "ok"),
            ("missing tools", [edit(), {**DONE, "_finish": "tool_calls"}], "ok"),
            ("validation failure", [edit(), {"content": "FAILED (failures=1)"}], "ok"),
            ("stale edit", [edit(), edit(), DONE], "ok"),
        ):
            with self.subTest(scenario=scenario):
                self.source.write_text("value = 'one'\n")
                result = self.execute(replies, parent=parent)
                self.assertEqual(result["status"], "failed")
                self.assertNotEqual(result["exit_code"], 0)

    def test_generic_new_file_multi_file_and_other_runner_stay_unchanged(self):
        for args in ({"runner": "other-runner"}, {"governed": "0"},
                     {"paths": ["new.py"]}, {"paths": ["main.py", "other.py"]}):
            with self.subTest(args=args):
                self.execute([DONE], **args)
                messages, offered = self.calls[-1]
                self.assertEqual({s["function"]["name"] for s in offered}, {"read_file", "replace_text", "write_file"})
                self.assertIn("create_or_update", next(m["content"] for m in messages if m["role"] == "user"))
                for spec in offered:
                    self.assertNotIn("enum", spec["function"]["parameters"]["properties"]["path"])


if __name__ == "__main__":
    unittest.main()
