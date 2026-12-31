# Verify the combined tree before promotion

Run the standard promotion dry run to obtain the synthetic tree. A dry run may report a missing required result and still show the tree. Run the required integration check on that tree in a disposable checkout. A branch check may cover different code after main advances or after environment changes are added.

Have the trusted test runner record the result. The promotion command validates its binding. The producer of the result must be trusted by the operator.

```json
{
  "schema": "amof.combined-tree-result/v1",
  "source_sha": "<candidate commit>",
  "expected_main_sha": "<main commit used for the dry run>",
  "tree_sha": "<synthetic Git tree tested>",
  "check": "python3 -B check.py",
  "verdict": "PASS"
}
```

Pass the result path to `amof promote-main --require-combined-tree-result` alongside the ordinary promotion arguments. The planner rejects a failed check or a mismatched candidate, main commit, or tree. The push path checks the result again after it acquires the promotion lock and recreates the tree.

To make this mandatory for a private target, add `require_combined_tree_result: true` to that target in the workspace promotion policy. If main moves, generate a fresh plan and run the integration check again.
