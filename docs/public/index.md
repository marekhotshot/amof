# AMOF Runtime Authority 4.0

This site is a curated projection of public AMOF on GitHub. It is not a
mirror of the whole `docs/` tree. Git remains source of truth.

Current release: **v4.0.0**.

## Start with a Git change on main

Use Git and Python 3.11 or newer. No provider key or cluster is required.

```bash
git clone --branch main https://github.com/marekhotshot/amof.git
cd amof
python3 scripts/amof.py demo git --non-interactive
```

AMOF creates a disposable repository, updates `docs/note.md`, blocks a write to `src/app.py` and runs `git diff --check`. The output gives you paths to a fresh scope receipt and the evidence for that check. [Inspect both files](in-practice.md).

## Already installed v4.0.0?

Use `amof demo migration --non-interactive` for a local simulation. The published Git demo can report `PASS` from scope compliance alone. The source example above includes the correction.

1. [Install](install.md)
2. [Try it in practice](in-practice.md)
3. [Understand Runtime Authority](runtime-authority.md)
4. [Read historical promotion proofs](evidence.md)

## Contents

| Page | What it is |
|---|---|
| [Runtime Authority](runtime-authority.md) | Current product lifecycle and capability kinds |
| [Architecture](architecture.md) | Public/private boundary |
| [In practice](in-practice.md) | Executable scenarios |
| [Evidence](evidence.md) | Public promotion proofs |
| [CLI](cli.md) | Public first-run commands |
| [Install](install.md) | Supported install paths |
| [Releases](releases.md) | v4.0.0 notes |

Engineering process, ADRs, historical roadmaps, Remote IAL narratives, and
the unpublished Trust Model draft are **not** on this site. The full
repository map is [`docs/INDEX.md`](https://github.com/marekhotshot/amof/blob/main/docs/INDEX.md).

## Non-claims

- Not Predator, Workforce, or an operator console in OSS
- Not a Kubernetes platform or RBAC replacement
- Not a bank / hospital / insurer / IAM / migration product
- Not a published Trust Model
- Not autonomous approval or auto-promotion
- Not “AI does more” — AI gets explicit bounded authority and must prove what happened
