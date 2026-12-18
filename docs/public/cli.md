# Public CLI

For a real Git change, follow the [current source example](in-practice.md). The tagged Git demo can report `PASS` without running the check.

Install AMOF 4.0.0 and run the local migration simulation from any directory.

```bash
pipx install "git+https://github.com/marekhotshot/amof.git@v4.0.0"
amof --version
amof demo migration --non-interactive
amof proof list
amof proof show AMOF-15MIN-RUNTIME-AUTHORITY-DEMO-001
```

The demo prints paths to fresh records. The `proof` commands read historical evidence bundled with the release.

## Runtime Authority first-run

| Command | Role |
|---|---|
| `amof demo [scenario]` | Run a scenario and write a fresh receipt |
| `amof proof list` | Published public proofs |
| `amof proof show <ticket-or-sha>` | Read a historical promotion record |
| `amof scope …` | Write-Scope and Kubernetes capability authority |
| `amof check` | Public prerequisites |
| `amof doctor` | Bootstrap readiness |
| `amof init --adopt .` | Adopt a Git repo without polluting it |
| `amof setup provider --list` | Provider profile references, not raw keys |

## Flags on `amof demo`

- `--non-interactive` — no prompts; default scenario is migration
- `--live` — Kubernetes only; disposable local cluster
- `--show-receipt` — run the demo and print the new receipt as JSON
- `--json` — machine-readable result

## Not on this page

Hidden or maintainer commands such as `promote-main` are not public
publishing commands. Full taxonomy lives in the repository:
[docs/operations/public-surface-taxonomy.md](../operations/public-surface-taxonomy.md).
