# Changelog

All notable public changes to AMOF are documented in this file.

AMOF uses a clean public lineage starting with `v2.0.1`. Earlier prototype, private workspace, runtime/operator, and pre-public development history is preserved outside the public release lineage and is intentionally not represented as public release history.

## [Unreleased]

## [4.0.0] - 2026-12-17

- Bundle the public proof records with the CLI so `amof proof list` and
  `amof proof show` work without the source checkout.
- Exercise a pinned public proof in the standalone artifact smoke test.
- See the [release notes](docs/releases/amof-4.0.0.md) for the delivery scope.

## [3.5.0] - 2026-09-17

Runtime Authority becomes executable and independently verifiable.

- Date: 2026-09-17.
- Minor release after `v3.4.0`.
- Packages the governed public `main` delta since the `v3.4.0` tag: Kubernetes
  Capability Authority (including one live disposable-cluster lane),
  `amof demo`, public promotion proofs, and current-truth documentation.

### Added

- `amof demo` runs one Runtime Authority scenario to a verified receipt
  without copying IDs. Migration is the recommended first scenario and is a
  **LOCAL REFERENCE SYSTEM**, not a migration product.
- `reference.action` is the local reference-system capability sibling used by
  demo verticals (migration, IAM, insurance, banking, healthcare).
- Kubernetes Capability Authority v0: `kubernetes.read` / `kubernetes.mutate`
  with fixture executor and one optional disposable live Deployment
  get/annotation-patch lane. Not a Kubernetes platform or RBAC replacement.
- `amof proof list|show` binds a promoted SHA to public-safe acceptance and
  verification. No app-data. `GitOps-SHA` remains optional env-commit identity
  and is none for these code-only promotions.
- Public docs map at `docs/INDEX.md`. Superseded roadmap and cognition/IAL
  positioning moved to `docs/historical/`.

### Changed

- README first-run path is `python3 scripts/amof.py demo`, then proof, then
  Write-Scope learning walkthrough.
- Public help and taxonomy include `demo` and `proof`.

### Non-claims

- Not Predator / Workforce / an operator console in OSS.
- Not a bank, hospital, insurer, IAM, or migration product.
- Not autonomous approval or auto-promotion.

## [3.4.0] - 2026-09-02

Native runtime, Trust Layer, acceptance honesty, and a usable public Write-Scope lifecycle.

- Date: 2026-09-02.
- Minor release after `v3.3.0`.
- Packages the governed public `main` delta since the `v3.3.0` tag, plus the
  public DX slice that makes the Write-Scope lifecycle usable without a
  private execution backend.

### Added

- You can dispatch a first-party Native agent loop and a Cursor SDK backend
  under the same write-scope and result envelope as Hermes.
- `amof preview check-url --browser-backend local-playwright` captures a
  bounded screenshot and attaches it as preview evidence. The flag is
  additive; when unset, the check stays HTTP-only.
- You can generate a local Ed25519 trust key and fail-closed verify a
  finalized run evidence bundle (`amof trust keygen|verify`,
  `amof bootstrap verify`).
- You can export a portable trust package and verify it offline, including a
  local append-only transparency log (`amof trust export|verify-export|tlog-init`).
- Run results may carry inspectable `warnings[]` and `usage` fields. A UI may
  say “with warnings” only when warnings exist, and must not invent cost.
- Native and Cursor runs report provider or SDK token usage when the
  substrate provides it, and distinguish missing from zero.
- Native stops or extends its loop from machine-observable progress instead
  of a blind turn cap.
- Execution, validation, and acceptance are separate: a completed run whose
  required checks were not run is `UNVERIFIED` and cannot be closed as
  passed.
- Every Native model call writes a hashed context-assembly receipt you can
  audit, without storing prompt bodies.
- Native Remote-IAL calls honor an explicit per-call time and output-token
  budget (default wait 180s, default max tokens 4096).
- You can import a worker result file to create write-scope proposals
  (`amof scope import-result <agent-run-result.json> --run-id <id>`) without
  running an execution backend. An empty `amof scope list` points at this
  path. `amof scope import-result --example src-only` imports a packaged
  worker-shaped fixture for learning (not evidence).
- `amof help capabilities` lists the same capability names the parser accepts.

### Changed

- Intake draft classification ignores project-memory charter wording, so a
  verification mission is no longer silently marked blocked or deferred.
- Native waits longer for a still-running provider call (default 90s → 180s)
  and does not treat a late body from an abandoned attempt as authority.
- A persisted Native success stays a success when the Job wrapper later
  fails trust finalize.
- A read-only Native investigation that keeps producing new observations is
  no longer stopped as “no progress.”
- Native write-grant handling after the initial backend landing continues to
  require repo-relative paths.
- Generated `amof context` files land under AMOF app-data
  (`$AMOF_HOME/share/context/<name>/`), not in the adopted repo.
- `amof help` / `amof help update` pipx examples use the installed package
  version instead of a stale hardcoded tag.
- `amof update --check` prints `git describe` when the source checkout is
  ahead of the tagged release, so version drift is visible.
- Docs and help state that governed mutation runs through
  `amof handoff execute-agent --write-scope-approval --approve-capabilities bounded_write`
  or `amof agent --plan-execute --write-scope-approval --approve-capabilities bounded_write`.
  Without an approval the builtin path prints an ungoverned-local-mode banner
  and is restricted only by guardrails and the adopted repo root.
- `amof agent --provider local` is accepted when a local profile type is
  configured (for example `setup provider local-qwen`).
- First-run prepare examples use `--target amof-agent`. Governed execute
  docs name `--approve-capabilities bounded_write` and
  `amof trust keygen --preferred` as the one-time signing step.

### Fixed

- Hermes relative tool roots resolve inside the workspace, so Cursor-secondary
  dogfood writes no longer miss the repo.
- `amof scope list` fail-closes when a proposal record is corrupt instead of
  treating it as listable authority.
- `amof doctor` treats a detached CLI checkout as a Note (not a Warning) in
  `installed_cli` layout, so the verdict is PASS when nothing else is wrong.
  Doctoring the AMOF source checkout itself still fails on detached/stale
  canonical state. Exit 0 means usable; exit 1 means blocked.
- `--approve-capabilities bounded_write` is accepted by the builtin
  capability parser (same tool grant as `write`) so a governed bind can
  start. A Binding created before a later bind or capability parse failure
  is marked failed so `amof scope audit` does not show a dangling `active`
  binding.
- A fresh install can plan with the default Anthropic provider even when
  the SDK depends on `httpx2` instead of `httpx`. A custom CA bundle is
  applied when an HTTP client is available; otherwise the default client
  is used and the bundle is ignored with one warning.
- Planning with a current Anthropic SDK (1.3+) no longer fails with
  `Messages.create() got an unexpected keyword argument 'temperature'`.
  Sampling knobs the installed SDK does not accept are omitted with one
  warning; provider defaults apply.
- Wrong `--approve-capabilities`, mixed `--approve-writable-root`, a
  missing/expired/revoked `--write-scope-approval`, or an unknown
  capability name now fail before any planner or provider call. No
  Binding is created. The later bind gate still runs as defense in depth.
- `amof promote-main` prints a prefixed error and exits 1 when the repo
  cannot be resolved, instead of a traceback.

### Security

- An empty tool or grant path is not repository-root write authority. The
  Native loop reports the path error and continues instead of aborting or
  silently widening scope.
- When a WriteScopeBinding exists, the builtin executor writable roots are
  replaced by the Binding allowed roots (deny-wins). An out-of-scope write
  is blocked as `scope_exceeded`, recorded in run events, and shown by
  `amof runs show`. `--approve-writable-root` cannot widen a bound run.
- Forged or swapped signing keys, overclaimed proof strings, and post-scan
  symlink swaps fail closed on trust verify and export verify.

### Deprecated

- None new. `--approve-writable-root` remains the previous-release
  compatibility shim and still does not mint historical Approvals or
  Bindings.

### Docs

- Public README and CHANGELOG were reconciled to the Write-Scope Authority
  tag after that tag shipped (no version bump at the time).
- Public docs no longer advertise a private Operator Console / cloud-dev
  Predator call to action.
- The existing execution chain (intent → packet → backend → result) is named
  so maintainers do not invent a parallel layer. Public backends in this
  line are Native, Cursor, Hermes, and Claude.
- Adversarial claim-validation process is published: implementation-correct
  is not enough to state a security guarantee.
- Trust Model v1 markdown landed on public `main` as a draft claim surface;
  it is not a published guarantee in this release.
- README, write-scope-authority, happy-path, and `amof help {scope,handoff,execute,capabilities}`
  name both governed execute paths and the ungoverned builtin demo.
- The learning walkthrough is titled as a fixture, not a no-LLM execute
  path. import/list/approve/audit need no model; `--plan-execute` needs a
  configured provider. A missing provider stops before planning and
  creates no Binding.

### Disclosures (fail-closed tightenings; not MAJOR)

- Empty-path grant is no longer treated as repo-root write.
- Bound builtin writes are restricted to Binding roots (replace, not append).
- `completed` + validation `not_run` is `UNVERIFIED`, never `PASS`.
- Native IAL wait default changed from 90s to 180s (env-overridable).
- `--browser-backend` was added; unset still means HTTP.

### Explicit non-claims

- No Predator, Workforce, or operator console in OSS.
- Not multi-tenant.
- Not a production-readiness claim.
- No Kubernetes in OSS.
- Builtin `amof agent --plan-execute` without `--write-scope-approval` is
  not governed by Write-Scope Authority.
- Not a PyPI publication.
- Not a public AMOF container image.
- Not Sigstore / TSA / PQC trust.
- Not transactional filesystem rollback.
- Trust Model v1 is not canonically published by cutting this version.

### Internal

- Tests-only write-scope audit assertion tweak after the previous public
  tag; no user-visible change.

## v3.3.0 - Write-Scope Authority

- Date: 2026-07-28.
- Minor release after `v3.2.0`.
- Completes the public Write-Scope Authority loop for OSS runtimes:
  workers propose, operators approve, Runtime binds and enforces, receipts
  prove compliance.

### Added

- Public Write-Scope Authority loop: durable Proposal → operator Approval
  (TTL + revoke) → Runtime Binding → path enforcement → MutationReceipt →
  `amof scope audit|recover`.
- Public contracts: `write-scope-proposal`, `write-scope-approval`,
  `write-scope-binding`, `write-scope-revocation`, `mutation-receipt`, plus
  additive AgentRunResult fields (`write_scope_proposals[]`,
  `write_scope_approval_id`, `write_scope_binding_id`, `mutation_receipt`).
- CLI: `amof scope list|show|approve|revoke|audit|recover` and execute binding
  via `--write-scope-approval`.
- Crash recovery that never fabricates successful completion and never
  continues mutation authority automatically.
- Docs: `docs/write-scope-authority.md`, `docs/releases/amof-3.3.0.md`.

### Changed

- `--approve-writable-root` remains available as a deprecated compatibility
  shim with an explicit warning. It never mints historical Approvals/Bindings.

### Security

- Deny-wins path enforcement for bound write scopes; out-of-scope mutations
  fail closed and surface on MutationReceipt.
- Unknown or corrupt write-scope records fail closed (no silent grant/retain).
- Revocation and TTL end mutation authority; recovery never fabricates success
  and never continues mutation authority automatically.

### Explicit non-claims

- Not perfect sandboxing or general OS containment.
- Not transactional filesystem rollback.
- Not autonomous approval.
- Not Workforce / Predator OSS features.
- Not long-running checkpoint mutation authority (deferred to a future line).

### Migration notes

- Nested `write_scope_proposal` / `write_scope_proposals[]` on AgentRunResult
  remain backwards-readable; Runtime may persist them into durable Proposal
  records without rewriting the result envelope.
- Legacy naked writable-root flags / `cli_flag` elevation events are **not**
  converted into WriteScopeApproval history.
- Unknown or corrupt write-scope records fail closed.

## v3.2.0 - Governed Handoff Truthfulness

- Minor release after `v3.1.1`.
- Packages the 43-commit public `main` delta since `v3.1.1` as a governed
  handoff truthfulness release: additive contracts and runtime hardening only
  (contracts `+489/−0` at the public contract root; no CLI file removals).

### Added

- Public `canonical-mission-packet` contract and handoff prepare/accept path for
  bounded mission transport without command, secret, or self-approval authority.
- Structured `write_scope_proposal` emission on agent-run results and optional
  `structured_write_scope_proposal` on canonical mission packets.
- Claude Code execution backend as a second governed runner, with multi-target
  dispatch coverage alongside Hermes.
- Risk-gated Critic pass producing PlanBundle `dissent` / interpretation
  signals, plus `amof chat plan --risk-signals-json` for dogfood.
- Optional PlanBundle cognition receipt fields (`interpretations`, `confidence`,
  `dissent`, `suggested_next_actions`).
- Hermes Remote IAL usage and cost accounting on terminal result envelopes.
- Canonical-repo write guard and doctor hygiene for forbidding source edits in
  canonical checkouts.
- Native plan-execute provider/model/transport provenance on result telemetry
  (public BL-047).

### Changed

- Hermes read-only mutation policy preservation remains fail-closed at the
  workspace boundary; unclean read-only blocker copy now states modified and/or
  untracked paths truthfully (public BL-087 follow-up; message-only).
- Plan/execute and handoff hardening bundles: workspace path aliasing for
  `/workspace` tool roots, ToolProposal `allowed_paths` normalization, InsertAfter
  read-evidence path parity, git-status changed-path preservation, bounded-auto
  capability clamp, planning failure class and builtin discovery proposal fixes
  (BL-027/037/045/046/065/070–073).
- Builtin/read-only tool-failure semantics, write-advisory nonfatal recovery,
  fence-tolerant Remote IAL planner parse, new-file diff verification, and
  promote-main candidate-delta safety remain part of the accumulated public
  hardening line.
- Contract-conformance repairs for release truth: `AgentRunResult.to_dict()` now
  always serializes schema-declared `proposal_missing_reason` (including `null`)
  so examples round-trip; remote-ial provider-profile example template restored;
  runner-authority match golden updated for intended `backend` /
  `dispatch_available` candidate fields.

### Notes

- This release does not claim sandbox/substrate containment, hard duration or
  loop-budget authority, or EU AI Act compliance/certification.
- Private Predator / operator-console surfaces (for example operative-mission
  carrier truncation and WAITING_ON_OPERATOR UX) remain outside the public
  artifact.

### Validation

- `PYTHONPATH=scripts python3 -m amof --version` reports `AMOF v3.2.0`.
- `PYTHONPATH=scripts python3 -m unittest discover -s tests` recorded green
  after contract-conformance repairs (skips allowed).

## v3.1.1 - Async Handoff Closeout and Canonical Terminal Results

- Patch release after `v3.1.0`.
- Keeps the public runtime authority surface governed while closing the operator/runtime gap for long-running Hermes handoffs.

### Added

- `amof handoff accept-agent` for idempotent asynchronous acceptance of prepared AMOF-agent packets.
- `amof handoff status` for canonical lifecycle projection across accepted, planning, waiting, executing, completed, blocked, cancelled, timed-out, and result-missing states.
- Richer `AgentRunResult` provenance for provider, model, transport, fallback, timestamps, result paths, and failure classification.

### Changed

- Hermes terminal results now materialize authoritative runtime envelopes even on blocked, failed, cancelled, timed-out, and missing-result boundaries.
- Runtime summaries and task findings are separated so operator surfaces can show truthful repository observations without overwriting AMOF-owned execution metadata.
- Public install/update/docs truth now points to `v3.1.1` as the current release.

### Validation

- `PYTHONPATH=scripts python3 -m unittest tests.test_handoff_agent_dispatch tests.test_plan_bundle_agent_run_contracts` passed.
- Live smoke passed for ChatGPT -> AMOF handoff accept/poll -> Hermes -> Remote IAL -> canonical result materialization with matching Operator Console and Studio truth.

## v3.1.0 - Governed Execution Contracts and Studio Correlation

- Release after `v3.0.3`.
- Broadens the public install truth to governed handoff execution, canonical
  execution contracts, truthful planner recovery, and optional Studio
  correlation.

### Highlights

- Canonical planning and execution contracts.
- Governed handoff-to-agent execution.
- Truthful planner recovery and clarification handling.

### Experimental

- Experimental Studio Session ledger for correlating governed runs,
  checkpoints, and evidence.
- Agent and handoff correlation through `studio_session_id`.
- Versioned Studio schemas and lifecycle artifacts.

### Reliability

- bounded semantic planner retries
- truthful unknown-cost handling
- stale-base promotion protection
- deterministic execution and handoff evidence

### Compatibility

- legacy handoffs without `studio_session_id` remain valid
- Studio is optional
- no automatic Studio Session creation
- no browser/userscript integration included in this release

### Known limitations

- detached checkouts require adoption knowledge
- raw Studio `runs.json` is attachment-time ledger truth
- browser UX for Studio correlation remains private/operator-side
- no transcript synchronization or active-session discovery

## v3.0.3 - Runner Template Release Packaging

- Packaging-only release after `v3.0.2`.
- Keeps runtime execution semantics unchanged.
- Keeps dispatch and mutation behavior unchanged.

### Added

- `amof runner template --kind local-planning` is now part of the released
  public CLI install truth.
- The released CLI now includes the local planning runner registration/readiness
  path: `amof runner register`, `amof runner list`, `amof runner doctor`, and
  `amof runner match`.
- The released CLI now includes the execution readiness scan path for
  `NO_EXECUTION_PERFORMED` local-planning outcomes.

### Fixed

- The standalone smoke script now checks the current release version text for
  the packaged artifact.

### Notes

- `v3.0.3` packages the post-`v3.0.2` dogfood improvements already promoted on
  public `main`.
- This release is local planning/readiness only.
- No runtime execution semantics changed.
- No execution dispatch or mutation behavior was introduced.

### Validation

- `git diff --check` passed.
- `PYTHONPATH=scripts python3 -m unittest tests.test_runner_registration tests.test_remote_execution_scan_report tests.test_cli_intake tests.test_repo_adoption tests.test_update_uninstall` passed.
- `PYTHONPATH=scripts python3 -m amof --version` reported `AMOF v3.0.3`.
- `PYTHONPATH=scripts python3 -m amof update --check --version v3.0.3` reported current and target `v3.0.3`.
- Source smoke passed for local planning runner template generation, local runner
  registration/match, and execution scan readiness with
  `NO_EXECUTION_PERFORMED`.

## v3.0.2 - Dogfood UX Fixes

- Dogfood follow-up release after `v3.0.1`.
- Keeps runtime execution semantics unchanged.

### Fixed

- Adopted external repos can now resolve through the documented `amof context`
  path using the adopted ecosystem alias.
- Single-repo adopted context generation also accepts the adopted repo name,
  including dotted names such as `hotshot.sk`.
- Re-adopting the same repo path now cleans up stale prior adopted ecosystem
  aliases instead of leaving confusing duplicate app-data state.
- `amof intake validate` now reports all missing required top-level fields
  together.

### Added

- `amof intake template --kind bounded_intake_task`

### Validation

- `git diff --check` passed.
- `PYTHONPATH=scripts python3 -m unittest tests.test_repo_adoption tests.test_cli_intake tests.test_update_uninstall` passed.
- `PYTHONPATH=scripts python3 -m amof --version` reported `AMOF v3.0.2`.
- `PYTHONPATH=scripts python3 -m amof update --check --version v3.0.2` reported current and target `v3.0.2`.

## v3.0.0 - Runtime Authority

Marker: `AMOF_300_RELEASE_PUBLIC_DOCS_BACKFILL`

This changelog entry was committed after the `v3.0.0` tag as public docs recovery and is not part of the original tagged source tree.

- tagged commit SHA: `bd2314c0229c6a802cc71e14c7463cbbf51df245`
- tag object SHA: `b6ecabb78dbbb73a2f4624767f47d8cd48982830`
- release decision: `TAG_V3_0_0_APPROVED`
- closeout docs: `docs/releases/amof-3.0-closeout.md`
- tag-result docs: `docs/releases/amof-3.0.0-tag.md`

### Added Surfaces

- `amof context`
- `amof intake`
- `amof runner`
- `amof execution` scan/report with `NO_EXECUTION_PERFORMED`
- `amof loop` bounded loops with `NO_MUTATION_PERFORMED`
- `NO_REMOTE_EXECUTION_DISPATCHED`
- `amof runs`

### Validation Summary

- local closeout smoke passed
- remote IAL smoke explicit pass: `REMOTE_IAL_SMOKE_STATUS_EXPLICIT=PASS`
- request id: `461a726e-8877-49ae-947a-b1d83a616692`
- cost status: `observed`
- estimated cost: `0.000354`
- sanitization: `sanitized_hash_only`
- raw `provider_generation_id` not present in public output/events

### Limitations / Follow-ups

- scan/report only
- bounded loops only
- no mutation execution
- no remote execution dispatch
- console runtime logs viewer follow-up remains open
- console polling/receipt count semantics follow-up remains open

### Future Release Rule

Release docs means README, CHANGELOG, and release notes/closeout docs. README and CHANGELOG must be committed and fresh-clone verified before future version tags. Only tag object SHA and remote push verification may be documented after tag creation.

## [2.8.1] - 2026-05-27

### Fixed

- Added a generic `RemoteIALClient.chat_structured()` fallback through the existing remote IAL chat contract.
- Structured remote IAL calls now request strict JSON, parse with the requested Pydantic model, and fail closed with `ProviderError` when output is empty, invalid JSON, or schema-invalid.
- Existing remote IAL provider error classification remains stable for auth, network, and upstream provider failures.

### Changed

- Installed `amof chat plan` can now complete structured planning through a configured remote IAL gateway when the gateway and upstream provider are healthy.
- Public remote IAL docs now describe the verified client contract without publishing private routing policy, model ladder behavior, gateway internals, or deployment topology.

### Validation

- `python3 -m py_compile scripts/amof/orchestrator/llm/remote_ial.py scripts/amof/__init__.py scripts/amof/orchestrator/__init__.py` passed.
- `PYTHONPATH=scripts python -m unittest tests.test_remote_ial tests.test_ial_evidence tests.test_batch_contract_public_facade tests.test_generated_build_public_contract tests.test_public_lifecycle_surface -v` passed: 36 run, 35 passed, 1 skipped because `fastapi` was not installed in the validation venv.
- `git diff --check` passed.
- `scripts/doctor-workspace.sh` and `scripts/dogfood-v280-flow.sh` passed in the operator workspace.
- Installed `AMOF v2.8.1` completed `amof chat plan` against the cloud-dev remote IAL gateway after the gateway provider secret was refreshed from operator `.env`.

## [2.8.0] - 2026-05-25

### Added

- Added canonical indexed planning context for `amof chat` with Merkle-backed freshness evidence and planning-context receipts stored in AMOF app-data.
- Added bounded intake sessions through `amof chat start`, `amof chat ask`, `amof chat status`, and `amof chat finalize` for proposal-only plan shaping.
- Added explicit approval and handoff commands through `amof chat approve` and `amof chat handoff`.
- Added explicit approved-plan artifacts and approved handoff evidence that reuse the existing Director intake execution contract.
- Added focused public tests for bounded intake sessions, approved PlanPacket handoff rejection, and approved handoff envelope generation.

### Changed

- Public planning now follows a three-stage pipeline: canonical indexed context, bounded intake session shaping, and explicit approved handoff to the existing workspace-materialization boundary.
- `amof chat` remains proposal/handoff only: it does not create workspaces automatically, invoke agent execution, checkpoint tickets, or promote main.
- Approved handoff output now requires an explicit workspace materialization command instead of implying queued execution.

### Notes

- The approved handoff bridge writes evidence and Director intake envelopes only; workspace materialization remains owned by the existing workspace command/path.
- This release does not add private gateway code, runtime deployment behavior, or agent auto-execution from chat.

### Validation

- `PYTHONPATH=scripts python3 scripts/amof.py --help` passed from a fresh clone at the promoted release SHA.
- `PYTHONPATH=scripts python3 scripts/amof.py chat --help` passed from a fresh clone at the promoted release SHA.
- `PYTHONPATH=scripts python3 scripts/amof.py chat approve --help` passed from a fresh clone at the promoted release SHA.
- `PYTHONPATH=scripts python3 scripts/amof.py chat handoff --help` passed from a fresh clone at the promoted release SHA.
- `PYTHONPATH=scripts python3 scripts/amof.py check` passed from a fresh clone at the promoted release SHA.
- `PYTHONPATH=scripts python3 -m unittest tests.test_chat_approved_handoff tests.test_chat_intake_sessions tests.test_chat_planning tests.test_chat_planning_context tests.test_lazy_command_loading tests.test_check` passed from a fresh clone at the promoted release SHA.
- `PYTHONPATH=scripts /tmp/amof-283-verify.HwCIx6/venv/bin/python -m unittest tests.test_remote_ial` passed in a fresh-clone virtualenv with `fastapi`, `httpx`, and `pytest` installed.
- `git diff --check` passed.

## [2.7.0] - 2026-05-24

### Added

- Added `amof chat plan` as a bounded, read-only chat planning surface routed through remote IAL.
- Added a non-executable `PlanPacket` proposal output for Director with mandatory user approval and `execution_allowed: false`.
- Added focused public tests for chat planning boundaries, IAL attribution preservation, and evidence-mode handling.

### Changed

- Public docs and CLI help now describe read-only code/workspace planning through remote IAL as part of the released public surface.
- Chat planning evidence writes only to AMOF app-data under `runs/chat-plans/...` instead of the target repository.

### Notes

- `amof chat plan` does not execute shell commands, does not mutate the target repository, and does not perform Director handoff.
- The public release includes only the remote-IAL client surface; private gateway endpoints and `services/ial-gateway` remain out of tree.

### Validation

- `PYTHONPATH="scripts" /tmp/amof-ial-venv/bin/python scripts/amof.py --help` passed.
- `PYTHONPATH="scripts" /tmp/amof-ial-venv/bin/python scripts/amof.py chat --help` passed.
- `PYTHONPATH="scripts" /tmp/amof-ial-venv/bin/python scripts/amof.py check` passed.
- `/tmp/amof-ial-venv/bin/python -m unittest tests.test_chat_planning tests.test_ial_evidence tests.test_lazy_command_loading` passed.
- `/tmp/amof-ial-venv/bin/python -m unittest tests.test_remote_ial` passed.
- `git diff --check` passed.

## [2.6.4] - 2026-05-22

### Fixed

- plan-execute now stops immediately on fatal subtask failures such as `cost_exceeded`, trust-boundary denial, missing required tools, writable-root denial, and invalid execution preconditions.
- remaining subtasks are skipped instead of attempted after fatal failure.
- execution-readiness preflight detects missing tools/capabilities before expensive execution.
- plan-scoped capability elevation supports explicit `secret` approval without weakening global guardrails.
- approved ops tool packs enable controlled shell-limited execution for Jenkins, K8s, and Helm workflows.
- writable report roots can be approved per plan/session without globally allowing arbitrary writes.
- fatal stop reasons are preserved and checkpoints are saved for resume/manual approval.

### Validation

- `python3 -m unittest tests.test_agent_runtime_profile.PlanExecuteFatalStopTests` passed (9 tests).
- `python3 -m unittest tests.test_agent_runtime_profile.PlanExecuteToolPackReadinessTests` passed (30 tests).
- `python3 -m unittest tests.test_agent_runtime_profile` passed (133 tests).
- `python3 -m unittest` passed (209 tests, 1 skipped).
- `python3 -m compileall scripts/amof -q` passed.
- `git diff --check` passed.

## [2.6.3] - 2026-05-21

### Fixed

- plan-execute readiness now understands tool packs for Jenkins, K8s, Helm render/deploy, reports, and code-edit workflows.
- readiness accounts for delegated runner Shell availability instead of checking only parent tools.
- helper scripts are classified as read/executable inputs, not writable report paths.
- scoped writable-root approval supports report output directories without globally authorizing `/tmp`.
- plan-scoped tool-pack and secret approvals remain explicit and non-global.
- budget aliases are handled consistently across `--budget`, `--max-cost`, and `--cost-limit`.

## [2.6.2] - 2026-05-21

### Fixed

- plan-execute now stops immediately on fatal subtask failures such as `cost_exceeded`, trust-boundary denial, missing required tools, writable-root denial, and invalid execution preconditions.
- remaining subtasks are skipped instead of attempted after fatal failure.
- execution-readiness preflight detects missing tools/capabilities before expensive execution.
- plan-scoped capability elevation allows explicit approval of required capabilities such as `secret` without weakening global guardrails.
- resume supports optional operator follow-up via inline text or file.
- budget controls are explicit via `--budget`, `--cost-limit`, `--subtask-budget`, `--add-budget`, `--require-budget-approval`, `--budget-strict`, and `--budget-status`.
- fatal stop reasons, budget approvals, follow-up metadata, and capability elevation metadata are recorded without storing raw secrets.

### Notes

- Checkpoint-guided resume restores completed subtasks and retries the failed subtask; full automatic resume without a checkpoint is not claimed.

### Validation

- `python3 -m unittest tests.test_agent_runtime_profile.PlanExecuteFatalStopTests` passed (9 tests).
- `python3 -m unittest tests.test_agent_runtime_profile.ResumeFollowupAndBudgetTests` passed (10 tests).
- `python3 -m unittest tests.test_agent_runtime_profile` passed (96 tests).
- `python3 -m unittest` passed (172 tests, 2 skipped).
- `python3 -m compileall scripts/amof -q` passed.
- `git diff --check` passed.

## [2.6.1] - 2026-05-20

### Fixed

- Added first-class `runpod` provider handling for AMOF agent profiles.
- Normalized RunPod OpenAI-compatible base URLs to exactly one `/v1` suffix.
- Added non-secret RunPod endpoint diagnostics for provider/path failures.
- Sent proxy-safe non-secret headers for RunPod OpenAI-compatible SDK calls.

### Changed

- Added a `test` optional dependency extra so focused operator tests can install `pytest` deterministically without adding it to runtime installs.
- Documented the source checkout test install path for AMOF development and operator validation.

### Validation

- `python -m pip install -e ".[test]"` passed.
- Focused provider/runtime tests passed.
- Full pytest passed in AMOF-272G validation.
- Runtime-only install was verified not to require `pytest`.
- AMOF-272F was promoted and remote-verified at `cde6ae34721d957af34bba51f78b64f4192eb42e`.

## [2.6.0] - 2026-05-19

### Added

- Added `./scripts/build-standalone-amof.sh` to build a single-file public `PEX` artifact at `./dist/amof`.
- Added `./scripts/smoke-standalone-amof.sh` to validate the standalone artifact against the public no-key smoke surface.

### Changed

- Public install docs now describe three install paths: a standalone artifact build, the checkout-local `./scripts/install-amof.sh` fallback, and the optional pipx path.
- The public smoke matrix now includes a standalone artifact gate for version, bounded `check`, `doctor`, provider setup, and clean `init --adopt .` adoption.

### Notes

- The standalone artifact is a Python-based executable built locally with `PEX`; it is not claimed as a native binary.
- The standalone artifact still requires a compatible `python3` runtime on the host unless proven otherwise for a specific environment.

### Validation

- `git diff --check` passed.
- `python3 -m unittest tests.test_check` passed.
- Full unit test suite passed.
- `./scripts/smoke-no-pipx-install.sh` passed.
- `./scripts/build-standalone-amof.sh` passed.
- `./scripts/smoke-standalone-amof.sh` passed, including:
  - executable artifact creation at `dist/amof`
  - `amof --version`
  - bounded `amof check` with a fake hanging `cursor`
  - `amof doctor`
  - `amof setup provider --list`
  - `amof setup provider bedrock --print-template`
  - clean adopted target repo with no source pollution

## [2.5.2] - 2026-05-19

### Fixed

- `amof check` version probes now time out instead of hanging indefinitely on optional tools such as `cursor` in WSL/corporate environments.

### Changed

- Public first-touch docs now explain what AMOF is, why it is evidence-first, and what happens after install in a short platform-engineer-focused quickstart.
- Public install guidance now treats the source-checkout no-pipx path as a primary install option, with pipx kept as an optional isolated path.

### Notes

- The primary no-pipx path is a checkout-local virtualenv install that produces an executable `amof` shim at `.venv/bin/amof`.
- This release does not claim a standalone `pyz` or single-file executable artifact yet.

### Validation

- `git diff --check` passed.
- `python3 -m unittest tests.test_check` passed.
- Full unit test suite passed.
- `./scripts/smoke-no-pipx-install.sh` passed, including:
  - no-pipx install
  - `amof --version`
  - bounded `amof check` with a fake hanging `cursor`
  - `amof doctor`
  - `amof setup provider --list`
  - `amof setup provider bedrock --print-template`
  - clean adopted target repo with no source pollution

## [2.5.1] - 2026-05-18

### Fixed

- Installed CLI package metadata now includes `requests`, so Bedrock/provider startup no longer requires `pipx inject amof requests`.
- `amof setup provider` now includes a first-class `bedrock` template/example that stores secret references only and does not call AWS during setup.
- Bedrock startup now keeps RunPod/profile-catalog loading lazy enough to avoid unrelated provider credential failures on the selected Bedrock path.
- Bedrock CA handling now honors `SSL_CERT_FILE`, `REQUESTS_CA_BUNDLE`, and `AWS_CA_BUNDLE`.
- First-run ecosystem resolution guidance now shows the exact adopt command plus the next agent command.

### Notes

- In enterprise TLS-intercepted environments, Bedrock is not expected to work out of the box without an explicit combined CA bundle that includes the system trust roots plus the corporate interception CA (for example, Zscaler).
- Release evidence for this version includes:
  - AMOF-268 smoke ref: `amof-268-bedrock-oob-smoke-20260518-212251`
  - AMOF-269 operator-supplied corp-laptop classification: `PASS_BEDROCK_INSTALLED_CLI_LIVE_PLAN`

### Validation

- Full unit test suite passed.
- `amof setup provider --list` includes `bedrock`.
- `amof setup provider bedrock --print-template` works.
- No-key/no-cloud app-data write/activate smoke passed.
- Installed-candidate metadata check confirmed `Requires-Dist: requests`.
- Installed-candidate Bedrock startup reached `AWS_REGION not set for Bedrock` instead of missing dependency or unrelated provider credential failures.

## [2.5.0] - 2026-05-17

### Changed

- Narrowed first-run CLI help to the clean public surface while preserving advanced, workspace, maintainer, and optional integration commands as callable documented topics.
- Replaced stale and corporate-facing public docs with v2.5.0-safe happy-path, source-checkout, public surface taxonomy, and smoke matrix documentation.
- Clarified public boundaries for pipx installs, no-key adoption, provider profile references, bounded worker diffs, and mandatory human review/test/commit.

### Validation

- Full unit test suite passed.
- CLI help matrix passed for all known top-level commands.
- Default help no longer presents maintainer mutation commands as first-run quickstart commands.
- Docs/stale grep and secret grep gates passed with allowlisted references only.
- No-key adoption/provider-validation smoke passed without target repo source pollution.

## [2.3.0] - 2026-05-17

### Added

- Public bounded worker execution path for adopted repositories.
- Default public `code` runner for `amof agent --plan-execute`.
- Truth gates for worker execution summaries, including failed tool-call accounting and mutation-intent verification.
- Bounded diff guardrails that detect destructive rewrites, unrelated file changes, and no-diff mutation failures.
- Dogfood proof that AMOF can operate on a disposable AMOF clone and produce a bounded documentation diff.

### Changed

- `amof agent --plan-execute` now produces more truthful execution summaries with completed, failed, and skipped subtask counts.
- Public runner defaults preserve source hygiene by writing AMOF runtime artifacts to app-data instead of target repositories.
- Planner and runner defaults are safer for public demos and bounded edits.
- Interactive agent shell now treats `exit`, `quit`, and `q` as exit commands instead of LLM tasks.

### Fixed

- Failed worker tool calls no longer count as successful subtasks.
- Mutation-intent tasks with no resulting diff are no longer reported as successful.
- Trust-boundary write intent detection now recognizes add, append, and change requests.
- Destructive full-file rewrites are blocked or reported instead of being accepted as successful bounded edits.
- Noninteractive `plan-execute` flows no longer hang on planner clarification prompts.

### Validation

- Full unit test suite passed.
- AMOF-238 tiny worker smoke produced a bounded `farewell()` diff in a disposable repo.
- AMOF-239 dogfood smoke modified only `docs/runbooks/happy-path-agent-workflow.md` in a disposable AMOF clone.
- Source pollution checks passed.
- Secret scans passed.

## [2.2.1] - 2026-05-16

### Fixed

- Installed CLI agent runtime now includes the provider/runtime dependencies needed for public agent planning.
- Active provider profile is used as the default agent provider when no `--provider` is passed.
- Adopted repo agent runs keep journals and plan outputs in AMOF app-data by default.
- Public adopted repo planning loads packaged default guardrails instead of warning about no protections.
- Optional vector memory no longer prints noisy `chromadb` warnings in default plan mode.
- Agent install guidance now distinguishes AMOF runtime dependencies from target project dependencies.

### Validation

- Verified unit tests.
- Verified Docker pipx candidate smoke.
- Verified adopted repo stayed clean.
- Verified activated OpenRouter profile selected by default.
- Verified missing key reported `OPENROUTER_API_KEY`.
- Verified no `--ecosystem/-e is required` failure.
- Verified no missing Python module errors.
- Verified no `NO protections` warning.
- Verified no default `chromadb` noise.

## [2.2.0] - 2026-05-16

### Added

- Added `amof setup provider` for guided public provider profile setup.
- Added provider profile templates for OpenRouter, local Qwen/Ollama-compatible endpoints, OpenAI, Anthropic, xAI, and Runpod.
- Added app-data provider profile writes under the AMOF provider profiles config directory.
- Added provider profile activation into the current context `provider_profile_refs`.
- Added a no-secret provider setup model that records environment variable names and redacted metadata instead of raw API keys.

### Changed

- Updated happy-path documentation to include provider setup before live agent planning.
- Doctor and bootstrap evidence can surface activated provider profile refs without performing live provider checks.

### Validation

- Verified setup provider list/template/dry-run/write/activate flows.
- Verified doctor/bootstrap visibility for an activated profile.
- Verified setup performs no live provider call.
- Verified unit tests.

## [2.1.1] - 2026-05-16

### Added

- Added `amof update` for clean public CLI updates.
- Added `amof update --check` to report the current version and latest stable public tag without modifying the install.
- Added a pipx-aware update path that runs `pipx install --force` for pipx-managed AMOF installs.

### Fixed

- Fixed `amof uninstall` for pipx-managed installs so it uses `pipx uninstall amof` instead of half-uninstalling the package from inside the pipx venv.
- Source checkout updates now refuse self-update and point users to `git fetch`/checkout or `./scripts/install-amof.sh`.

## [2.1.0] - 2026-05-16

### Added

- Added `amof init --adopt .` for adopting an existing Git repository into AMOF app-data.
- Added app-data repo adoption bindings and minimal app-data manifests for single-repo public onboarding.
- Added no-`-e` agent planning resolution from an adopted repo, so `amof agent --plan "Inspect this repo"` can resolve the ecosystem without manual `--ecosystem` input.

### Changed

- Improved arbitrary-repo failure guidance to show the detected Git root and suggest `amof init --adopt .`.
- Kept default adoption non-invasive: app-data is updated, and the target repository is not written to unless a future explicit local-write flow is implemented.
- Agent runs from adopted repos now reach provider validation instead of failing first on ecosystem resolution.

### Notes

- `2.0.1` remains the clean public baseline and install release.
- This release does not add full guided provider setup or guarantee live LLM planning/execution without provider configuration.

## [2.0.1] - 2026-05-16

### Added

- First clean public release of AMOF as the **Agentic Operations Fabric**.
- Public installable CLI surface for `amof --help`, `amof check`, `amof doctor`, `amof bootstrap contract`, and `amof bootstrap bundle`.
- Clean public `v2.0.1` Git lineage rooted at the validated public tree.
- Fresh-clone install path via `./scripts/install-amof.sh`.
- Apache-2.0 licensing for public use, modification, and distribution.

### Changed

- Repositioned AMOF as a public installable product repo rather than a private runtime/operator workspace.
- Aligned package metadata, README wording, CLI help, version output, and changelog to `AMOF v2.0.1`.
- Reduced the public repository scope to install, check, doctor, bootstrap contracts, bootstrap bundle generation, and public-safe extension surfaces.

### Removed

- Established public refs that no longer expose the pre-`v2.0.1` runtime/operator/deploy lineage.
- Removed the old `v2.0.0` tag anchor before public visibility.
- Removed retired demo-only and runtime/operator entrypoints from the current public tree where they were not required for install/help/check/doctor/bootstrap validation.
- Verified that the checked retired runtime/operator paths are not reachable from current public refs.

### Validation

The `v2.0.1` public tree was verified from a fresh clone:

- `./scripts/install-amof.sh`
- `amof --version`
- `amof --help`
- `python -m amof --help`
- `amof check`
- `amof doctor --json`
- `amof bootstrap contract --json`
- `amof bootstrap bundle --json`
- `python3 -m unittest discover -s tests`

Fresh clone verification confirmed:

- `main` points to the clean public root.
- `v2.0.1` points to the same clean public root.
- `v2.0.0` is absent.
- The checked retired runtime/operator paths are not reachable from public refs.
