# In practice

## Git on main · a real local change

From the root of a current `main` checkout, run this command with Git and Python 3.11 or newer. No cluster or provider key is needed.

```bash
python3 scripts/amof.py demo git --non-interactive
```

The demo creates a disposable Git repository. The grant allows the update to `docs/note.md` and blocks the attempted write to `src/app.py` before it reaches the file. The report shows where to find two fresh records.

1. Open **Receipt**. Check `in_scope_paths`, `out_of_scope_paths` and `compliance`. Use the recorded `workspace_root` to open the demo repository and run `git diff -- docs/note.md` there.
2. Open **Evidence**. Match the embedded `receipt_id` to the first file. The `check` object records the command, file hash, exit code and status. `git diff --check` checks the diff for whitespace errors and conflict markers. It cannot establish whether the new text is correct.
3. Read `acceptance_state`. With the scope and refusal checks satisfied, a successful Git check gives `PASS`, a failed check gives `FAIL`, and a check that could not start gives `UNVERIFIED`.

Each invocation creates a new example. To review an earlier attempt, open its files directly. The `--show-receipt` flag runs a new demo.

## Migration on v4.0.0 · local simulation

The Git demo in the published tag can print `PASS` without executing `git diff --check`. Use the source example above for Git. To try the [installed release](install.md), run the local migration scenario.

```bash
amof demo migration --non-interactive
```

The **LOCAL REFERENCE SYSTEM** performs one allowed operation and refuses three changes to the object, conditions or action. All data is simulated.

## Kubernetes

The default scenario uses a local fixture. The optional `--live` flag requires a disposable local cluster.

```bash
amof demo kubernetes --non-interactive
```

## Other reference fixtures

Insurance, banking, healthcare, and IAM use the same `reference.action`
primitive. They are not product integrations.

```bash
python3 scripts/amof.py demo
```

## Read historical proofs

These commands read bundled evidence for a past promotion. To inspect your own result, use the paths printed by the demo.

```bash
python3 scripts/amof.py proof list
python3 scripts/amof.py proof show AMOF-15MIN-RUNTIME-AUTHORITY-DEMO-001
```

Canonical detail: [Runtime Authority](runtime-authority.md) ·
[Evidence](evidence.md) ·
[docs/INDEX.md](https://github.com/marekhotshot/amof/blob/main/docs/INDEX.md)
