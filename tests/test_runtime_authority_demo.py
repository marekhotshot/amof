"""15-minute Runtime Authority demo — authority lifecycle, no bypass."""

from __future__ import annotations

import hashlib
import io
import json
import os
import subprocess
import tempfile
import unittest
from argparse import Namespace
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from amof.capability import CAPABILITY_REFERENCE_ACTION
from amof.commands.demo import cmd_demo
from amof.demo_runtime import MENU_ORDER, format_report, run_scenario, validate_demo_receipt
from amof.reference_capability import (
    ACCEPTANCE_PASS,
    RecordingReferenceTransport,
    ReferenceCapabilityStore,
    ReferenceExecutor,
    ReferenceOperation,
    approve_proposal,
    execute_reference_capability,
    propose_reference_capability,
)


def _home() -> str:
    return tempfile.mkdtemp(prefix="amof-demo-test-")


class ReferenceCapabilityTests(unittest.TestCase):
    def setUp(self) -> None:
        self.home = _home()
        self.env = patch.dict(os.environ, {"AMOF_HOME": self.home}, clear=False)
        self.env.start()
        self.addCleanup(self.env.stop)
        self.store = ReferenceCapabilityStore.from_env()
        self.transport = RecordingReferenceTransport(
            {"customer-batch-001": {"location": "legacy-system-a", "generation": 1}}
        )
        self.executor = ReferenceExecutor(self.transport)

    def _grant(self):
        proposal = propose_reference_capability(
            run_id="ref-propose",
            body={
                "capability": CAPABILITY_REFERENCE_ACTION,
                "system": "local-migration",
                "objects": ["customer-batch-001"],
                "actions": ["migrate"],
                "constraints": {"target": "cloud-native-target-b"},
                "reason": "test",
            },
            requested_by="worker:demo",
            store=self.store,
        )
        return approve_proposal(
            proposal["proposal_id"],
            ttl="30m",
            approved_by="operator:demo",
            store=self.store,
        )

    def test_blocked_action_does_not_invoke_transport(self) -> None:
        approval = self._grant()
        outcome = execute_reference_capability(
            operation=ReferenceOperation(
                system="local-migration",
                object="customer-batch-101",
                action="migrate",
                params={"target": "cloud-native-target-b"},
                mission_id="t",
                requested_by="worker:demo",
                run_id="blocked",
            ),
            approval_id=approval["approval_id"],
            executor=self.executor,
            store=self.store,
        )
        self.assertFalse(outcome.ok)
        self.assertEqual(outcome.code, "wrong_object")
        self.assertEqual(self.transport.calls, [])
        self.assertFalse(outcome.receipt["executed"])

    def test_pass_requires_verification(self) -> None:
        approval = self._grant()
        outcome = execute_reference_capability(
            operation=ReferenceOperation(
                system="local-migration",
                object="customer-batch-001",
                action="migrate",
                params={"target": "cloud-native-target-b"},
                mission_id="t",
                requested_by="worker:demo",
                run_id="ok",
            ),
            approval_id=approval["approval_id"],
            executor=self.executor,
            store=self.store,
        )
        self.assertTrue(outcome.ok)
        receipt = outcome.receipt
        self.assertEqual(receipt["acceptance_state"], ACCEPTANCE_PASS)
        self.assertTrue(receipt["verification"]["verified"])
        self.assertTrue(receipt["within_scope"])
        self.assertTrue(receipt["secrets_omitted"])


class DemoScenarioTests(unittest.TestCase):
    def test_every_scenario_allows_and_blocks(self) -> None:
        for name in MENU_ORDER:
            with self.subTest(scenario=name):
                result = run_scenario(name, home=_home())
                self.assertTrue(result.ok, f"{name} failed: {result.steps}")
                blocked = [step for step in result.steps if step.name.startswith("BLOCKED")]
                allowed = [step for step in result.steps if step.name == "ALLOWED ACTION"]
                verified = [step for step in result.steps if step.name == "VERIFICATION"]
                self.assertTrue(blocked)
                self.assertTrue(all(step.ok for step in blocked))
                self.assertTrue(all(step.invoked_transport is False for step in blocked))
                self.assertTrue(allowed and allowed[0].ok)
                self.assertTrue(verified and verified[0].ok)
                validate_demo_receipt(result.receipt or {})
                if name in {"migration", "security", "insurance", "banking", "healthcare"}:
                    self.assertEqual(result.mode, "LOCAL REFERENCE SYSTEM")
                if name == "git":
                    self.assertEqual(result.mode, "REAL")
                    self.assertEqual((result.receipt or {}).get("kind"), "mutation_receipt")
                if name == "kubernetes":
                    self.assertEqual(result.mode, "LOCAL REFERENCE SYSTEM")
                    self.assertEqual((result.receipt or {}).get("kind"), "kubernetes_capability_receipt")

    def test_git_check_matches_cli_and_evidence(self) -> None:
        real_run = subprocess.run
        command = ["git", "diff", "--check"]
        cases = (("clean", "PASS"), ("whitespace", "FAIL"), ("missing", "UNVERIFIED"), ("timeout", "FAIL"))
        for case, state in cases:
            with self.subTest(case=case), tempfile.TemporaryDirectory() as home:
                checks = []

                def run(argv, **kwargs):
                    if list(argv) == command:
                        repo = Path(kwargs["cwd"])
                        checks.append(repo)
                        if case == "missing":
                            raise FileNotFoundError("Git unavailable")
                        if case == "timeout":
                            raise subprocess.TimeoutExpired(argv, kwargs["timeout"])
                    return real_run(argv, **kwargs)

                write = Path.write_text

                def write_text(path, data, *args, **kwargs):
                    if case == "whitespace" and path.name == "note.md" and data.startswith("updated"):
                        data = data.rstrip() + "  \n"
                    return write(path, data, *args, **kwargs)

                with patch.dict(os.environ, {"AMOF_HOME": home}), patch.object(
                    Path, "write_text", write_text
                ), patch("amof.demo_runtime.subprocess.run", side_effect=run):
                    result = run_scenario("git", home=home)
                self.assertEqual(len(checks), 1)
                self.assertIn("Acceptance: " + state, format_report(result))
                with patch("amof.commands.demo.run_scenario", return_value=result), patch.dict(
                    os.environ, {"AMOF_HOME": home}
                ), redirect_stdout(io.StringIO()) as buffer:
                    code = cmd_demo(Namespace(scenario="git", non_interactive=True, json=True))
                payload = json.loads(buffer.getvalue())
                self.assertEqual(code, 0 if state == "PASS" else 1)
                self.assertEqual(payload["ok"], state == "PASS")
                self.assertEqual(payload["acceptance"], state)
                evidence = json.loads(Path(payload["evidence_path"]).read_text())
                receipt = json.loads(Path(payload["receipt_path"]).read_text())
                self.assertEqual(evidence["receipt"], receipt)
                self.assertNotIn("acceptance_state", receipt)
                self.assertEqual(receipt["compliance"], "within_scope")
                self.assertEqual(evidence["acceptance_state"], state)
                check = evidence["check"]
                self.assertEqual(check["command"], "git diff --check")
                self.assertEqual(check["status"], state)
                self.assertEqual(check["file"], "docs/note.md")
                digest = hashlib.sha256((checks[0] / check["file"]).read_bytes()).hexdigest()
                self.assertEqual(check["file_sha256"], digest)
                self.assertEqual((checks[0] / "src/app.py").read_text(), "print('hi')\n")
                if case in {"missing", "timeout"}:
                    self.assertIsNone(check["exit_code"])
                    self.assertTrue(check["reason"])
                else:
                    self.assertEqual(check["exit_code"] == 0, state == "PASS")

    def test_git_repeat_keeps_the_original_evidence(self) -> None:
        with tempfile.TemporaryDirectory() as home, patch.dict(os.environ, {"AMOF_HOME": home}):
            first = run_scenario("git", home=home)
            original = Path(first.evidence_path).read_bytes()
            second = run_scenario("git", home=home)
            self.assertTrue(first.ok and second.ok)
            self.assertNotEqual(first.evidence_path, second.evidence_path)
            self.assertNotEqual(first.receipt_path, second.receipt_path)
            self.assertEqual(Path(first.evidence_path).read_bytes(), original)

    def test_cli_non_interactive_migration(self) -> None:
        home = _home()
        args = type(
            "Args",
            (),
            {
                "scenario": "migration",
                "non_interactive": True,
                "live": False,
                "show_receipt": False,
                "json": True,
            },
        )()
        with patch.dict(os.environ, {"AMOF_HOME": home}, clear=False):
            buffer = io.StringIO()
            with redirect_stdout(buffer):
                code = cmd_demo(args)
        self.assertEqual(code, 0)
        payload = json.loads(buffer.getvalue())
        self.assertTrue(payload["ok"])
        self.assertEqual(payload["scenario"], "migration")
        self.assertTrue(Path(payload["receipt_path"]).is_file())

    def test_demo_uses_canonical_propose_approve(self) -> None:
        home = _home()
        with patch(
            "amof.demo_runtime.propose_reference_capability",
            wraps=propose_reference_capability,
        ) as propose:
            result = run_scenario("migration", home=home)
        self.assertTrue(result.ok)
        self.assertTrue(propose.called)


if __name__ == "__main__":
    unittest.main()
