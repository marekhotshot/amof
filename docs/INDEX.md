# Public documentation

AMOF Runtime Authority · **v4.0.0** and subsequent changes on `main`.

Status: current  
Canonical product truth: public `origin/main`, CLI, contracts, tests, and
accepted Runtime Authority missions.

This map is the public docs path. Dated plans and superseded positioning live
under [historical/](historical/INDEX.md).

## START HERE

- [README](../README.md)
- Curated public projection: [docs/public/](public/index.md) → [docs.amof.dev](https://docs.amof.dev)

## UNDERSTAND

- [Runtime Authority](runtime-authority.md)
- [Capability Authority](capability-authority.md)
- [Write-Scope Authority](write-scope-authority.md)
- [Public / private boundary](architecture/public-private-boundary.md)

## TRY IT

Try a bounded edit in a disposable Git repository from the current source.

```bash
git clone --branch main https://github.com/marekhotshot/amof.git
cd amof
python3 scripts/amof.py demo git --non-interactive
```

The published `v4.0.0` Git demo can report `PASS` without executing
`git diff --check`. For that release use the local migration simulation
with `amof demo migration --non-interactive`.

- [Inspect the demo receipt and check result](public/in-practice.md)
- [Install the CLI](runbooks/install.md)
- [Adopt a repository and prepare an agent plan](runbooks/happy-path-agent-workflow.md)

## VERIFY

Read the fresh receipt and evidence at the paths printed by the demo.
The commands below show historical promotion records.

```bash
python3 scripts/amof.py proof list
python3 scripts/amof.py proof show AMOF-15MIN-RUNTIME-AUTHORITY-DEMO-001
```

- [Public promotion proofs](proofs/INDEX.md)
- Write-Scope / Kubernetes / reference receipts: contracts in
  [contracts/INDEX.md](../contracts/INDEX.md)
- Trust verify/export is local (`amof trust`). The Trust Model markdown is
  **not** a published security claim; see historical.

### Verify a known exporter and checkpoint signer

On a checkout that exposes both flags in `amof trust verify-export --help`,
obtain each key ID independently from its trusted owner. The first identifies
the publisher of the evidence. The second identifies the signer of the
transparency log checkpoint. Both IDs are SHA-256 hex strings.

```sh
amof trust verify-export "$PACKAGE" --offline-only --json \
  --expect-key-id "$PUBLISHER_ID" --expect-log-key-id "$LOG_ID"
```

A log pin requires an external anchor, even with
`--allow-missing-external-anchor`. Check the external anchor result for
`expect_log_key_id_enforced`. An unpinned verification only checks the
included log key. Offline checks cannot establish freshness or current trust.

## OPERATE

Current public runbooks only:

- [Install](runbooks/install.md)
- [Happy-path agent workflow](runbooks/happy-path-agent-workflow.md)
- [Source-checkout bootstrap](operations/source-checkout-bootstrap.md)
- [Read-only chat planning](operations/read-only-chat-planning.md)
- [Public surface taxonomy](operations/public-surface-taxonomy.md)
- [Public smoke matrix](operations/public-smoke-matrix.md)
- [Ticket delivery protocol](operations/ticket-delivery-protocol.md)

## REFERENCE

- [CLI first-run](../README.md#try-runtime-authority-in-15-minutes) — `amof demo`, `amof proof`, `amof scope`
- [contracts/INDEX.md](../contracts/INDEX.md)
- [Capability contracts](capability-authority.md)
- [Write-scope contracts](write-scope-authority.md)
- [Canonical execution chain](canonical-execution-chain.md)
- [Authority ledger](operations/authority-ledger.md)
- [Runtime logs contract](operations/runtime-logs-contract.md)
- [Claim-validation process](engineering/ADVERSARIAL-CLAIM-VALIDATION.md)
- [ADRs](adr/)

## HISTORICAL

- [historical/INDEX.md](historical/INDEX.md)
- Dated [releases/](releases/) notes (snapshots of what shipped then)

## Non-claims

- Not Predator, Workforce, or an operator console in OSS
- Not a Kubernetes platform or RBAC replacement
- Not a bank / hospital / insurer / IAM / migration product
- Not a published Trust Model until that gate completes
- Not autonomous approval or auto-promotion
