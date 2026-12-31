"""Run independent branch and synthetic-tree checks in a disposable workspace."""
import json
from dataclasses import replace
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from tests.test_promote_main_candidate_delta import _PrivateWorkspace, _git
from amof.commands.promote_main import PromoteMainInput, execute_promote_main_push, plan_promote_main_dry_run


class CombinedTreePromotionTests(unittest.TestCase):
    def test_only_the_tested_combination_passes(self):
        ws = _PrivateWorkspace()
        self.addCleanup(ws.cleanup)
        _git(ws.repo, "checkout", "main")
        (ws.repo / "producer.py").write_text("def entry(): return {'old': 7}\n")
        (ws.repo / "check.py").write_text("from producer import entry\nassert 7 in entry().values()\n")
        _git(ws.repo, "add", "producer.py", "check.py")
        _git(ws.repo, "commit", "-m", "Shared fixture")
        _git(ws.repo, "push", "origin", "main")
        base = ws.origin_main()
        _, producer = ws.make_candidate("AMOF-COMBINED-A-001", "producer",
                                          [("producer.py", "def entry(): return {'new': 7}\n")], base=base)
        branch, consumer = ws.make_candidate("AMOF-COMBINED-B-001", "consumer",
                                              [("check.py", "from producer import entry\nassert entry()['old'] == 7\n")], base=base)

        def test_tree(ref):
            with tempfile.TemporaryDirectory() as work:
                archive = subprocess.check_output(["git", "-C", str(ws.repo), "archive", ref])
                subprocess.run(["tar", "-xf", "-", "-C", work], input=archive, check=True)
                return subprocess.run([sys.executable, "-B", "check.py"], cwd=work, capture_output=True).returncode == 0

        self.assertTrue(test_tree(producer))
        self.assertTrue(test_tree(consumer))
        _git(ws.repo, "push", "origin", f"{producer}:refs/heads/main")

        def plan(bundle):
            return plan_promote_main_dry_run({"repos": []}, bundle, ecosystem=None, workspace_root=ws.temp_root)

        def push(bundle):
            return execute_promote_main_push({"repos": []}, replace(bundle, dry_run=False),
                                             ecosystem=None, workspace_root=ws.temp_root)

        request = PromoteMainInput("amof-private", "AMOF-COMBINED-B-001", branch,
                                   consumer, None, producer, "Disposable evidence", True)
        receipt_path = ws.temp_root / "combined.json"

        def report(bundle, current, tree, verdict):
            receipt_path.write_text(json.dumps({
                "schema": "amof.combined-tree-result/v1", "source_sha": bundle.source_sha,
                "expected_main_sha": current, "tree_sha": tree, "check": "python3 -B check.py", "verdict": verdict,
            }))
            return replace(bundle, require_combined_tree_result=receipt_path.name)

        bad = plan(request)
        self.assertTrue(bad.ok, bad.rejection_reason)
        self.assertFalse(test_tree(bad.synthetic_tree_sha))
        policy_path = ws.temp_root / ".amof-local/promotion-targets.yaml"
        policy_path.write_text(policy_path.read_text() + "    require_combined_tree_result: true\n")
        required = plan(request)
        self.assertFalse(required.ok)
        self.assertEqual(required.synthetic_tree_sha, bad.synthetic_tree_sha)
        self.assertFalse(push(request).ok)
        self.assertEqual(ws.origin_main(), producer)
        checked_bad = report(request, producer, bad.synthetic_tree_sha, "FAIL")
        self.assertFalse(plan(checked_bad).ok)
        self.assertFalse(push(checked_bad).ok)
        self.assertEqual(ws.origin_main(), producer)

        ref, fixed = ws.make_candidate("AMOF-COMBINED-FIX-001", "fixed",
                                         [("check.py", "from producer import entry\nassert entry()['new'] == 7\n")], base=producer)
        repaired = replace(request, ticket_id="AMOF-COMBINED-FIX-001", candidate_branch=ref, source_sha=fixed)
        good = plan(repaired)
        self.assertFalse(good.ok)
        self.assertIsNotNone(good.synthetic_tree_sha)
        self.assertTrue(test_tree(good.synthetic_tree_sha))
        checked = report(repaired, producer, good.synthetic_tree_sha, "PASS")
        self.assertTrue(plan(checked).validation_checks["combined_tree_verified"])
        self.assertFalse(plan(replace(request, require_combined_tree_result=receipt_path.name)).ok)

        _, advancing = ws.make_candidate("AMOF-COMBINED-UPDATE-001", "advance",
                                          [("extra.txt", "new main\n")], base=producer)
        _git(ws.repo, "push", "origin", f"{advancing}:refs/heads/main")
        rebased_plan = replace(checked, expected_main_sha=advancing)
        self.assertFalse(plan(rebased_plan).ok)
        new_tree = plan(replace(rebased_plan, require_combined_tree_result=None)).synthetic_tree_sha
        self.assertTrue(test_tree(new_tree))
        self.assertTrue(push(report(rebased_plan, advancing, new_tree, "PASS")).ok)
        self.assertEqual(_git(ws.repo, "rev-parse", f"{ws.origin_main()}^{{tree}}"), new_tree)
