<p align="center">
  <img src="docs/assets/amof-logo.svg" alt="AMOF Runtime Authority logo" width="140" />
</p>

<h1 align="center">AMOF Runtime Authority 4.0</h1>

<p align="center"><strong>Governed execution for AI workers.</strong></p>

<p align="center">
  Workers propose bounded repository mutations.<br />
  Operators approve finite write grants.<br />
  Runtime Authority binds and enforces those grants.<br />
  Mutation receipts prove whether execution remained inside scope.
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-Apache%202.0-blue.svg" alt="Apache-2.0 license" /></a>
  <img src="https://img.shields.io/badge/source-v4.0.0-0A7FFF.svg" alt="source version 4.0.0" />
  <img src="https://img.shields.io/badge/python-3.11%2B-3776AB.svg" alt="Python 3.11+" />
</p>

AI agents are cheap. Runtime truth is not.

**AMOF** is the project shorthand and the installable local-first CLI (`amof`).
**Runtime Authority** is the product: it owns proposal, approval, binding,
enforcement, execution, verification, and receipts. Current public capability
kinds are `git.write` (Write-Scope), `kubernetes.read` / `kubernetes.mutate`,
and `reference.action` (local reference fixtures used by `amof demo`).

[AMOF 4.0.0](https://github.com/marekhotshot/amof/releases/tag/v4.0.0)
is the published release. The current `main` branch adds a correction to the
Git demo. Both versions bundle historical public proof records.

Public docs: [docs.amof.dev](https://docs.amof.dev) (curated). Repository map:
[`docs/INDEX.md`](docs/INDEX.md).

## Try Runtime Authority in <15 minutes

### From main · a real change in a disposable Git repository

With Git and Python 3.11 or newer, run the demo without a provider key or cluster.

```bash
git clone --branch main https://github.com/marekhotshot/amof.git
cd amof
python3 scripts/amof.py demo git --non-interactive
```

AMOF updates `docs/note.md` in a separate repository and blocks the write to
`src/app.py`. Open the two files named in the output.

- **Receipt** records which paths changed and whether the grant covered them.
- **Evidence** records the result of `git diff --check`, its exit code and the
  updated file's SHA-256. A successful check gives `PASS`, a failed check
  gives `FAIL`, and a check that could not start gives `UNVERIFIED`.

[Inspect the change and its evidence](docs/public/in-practice.md).

### Installed v4.0.0 · a local migration simulation

```bash
amof demo migration --non-interactive
```

The simulation allows one operation and refuses three requests that change
the object, conditions or action. The Git demo in the published tag can print
`PASS` from scope compliance alone. Use the source command above to exercise
the Git check.

### Where the examples run

| Scenario | Mode |
|---|---|
| Migration, Security / IAM, Insurance, Banking, Healthcare | LOCAL REFERENCE SYSTEM |
| Kubernetes | LOCAL REFERENCE SYSTEM (fixture) or REAL (opt-in disposable cluster) |
| Software / Git | REAL (disposable local repository) |

The reference scenarios simulate operations using local data.

### Inspect historical proofs

Each demo creates fresh records. These commands read bundled evidence for a
specific past promotion. They do not inspect or repeat your demo.

```bash
python3 scripts/amof.py proof list
python3 scripts/amof.py proof show AMOF-15MIN-RUNTIME-AUTHORITY-DEMO-001
```

Proofs live in `docs/proofs/` and project governed `promote-main` identity.
`GitOps-SHA` is optional environment-commit identity and is `none` for these
code-only promotions.

## Use an agent proposal

```text
import-result → inspect → approve → bind → enforce → audit
```

For an existing agent result, substitute your own paths and IDs.

```bash
amof scope import-result <agent-run-result.json> --run-id <run-id>
amof scope list --from-run <run-id>
amof scope show <proposal-id>
amof scope approve <proposal-id> --ttl 2h --approved-by <operator>
amof handoff execute-agent --handoff-id <id> --write-scope-approval <approval-id> --approve-capabilities bounded_write ...
amof agent --plan-execute "…" --write-scope-approval <approval-id> --approve-capabilities bounded_write --no-follow-up
amof scope audit <approval-id>
amof scope revoke <approval-id> --reason "..." --revoked-by <operator>
amof scope recover <binding-id> --decision restore|accept-partial|mark-failed
```

### Learning walkthrough with example data

import/list/approve/audit run without any model; the `amof agent --plan-execute` step needs a configured provider (`amof setup provider …` or `ANTHROPIC_API_KEY`). With a missing provider the run stops before planning and no Binding is created.

```bash
amof scope import-result --example src-only --run-id learn-001
amof scope list
amof scope approve <wsp-...> --ttl 2h --approved-by operator:you
amof agent --plan-execute "Write src/ok.py only" --write-scope-approval <wsa-...> --approve-capabilities bounded_write --no-follow-up
amof scope audit <wsa-...>
```

LLM calls are workers inside that runtime, not the authority for source truth,
runtime truth, or mutation policy. Studio remains an optional experimental
session ledger. Older “governed cognition runtime” copy is archived under
[`docs/historical/`](docs/historical/INDEX.md).

## What AMOF Is

AMOF is a governed Runtime Authority CLI:

- `amof check` and `amof doctor` verify the workstation and app-data layout.
- `amof init --adopt .` binds an existing Git repo into AMOF app-data.
- `amof setup provider ...` stores provider references, not raw secrets.
- `amof demo` runs a scenario and writes a new receipt.
- `amof proof list|show` binds a promoted SHA to public-safe verification.
- `amof scope list|show|approve|revoke|audit|recover` completes Write-Scope
  Authority for bounded repository mutation. `amof scope propose|execute`
  adds the v0 Kubernetes capability sibling. Import worker evidence with
  `amof scope import-result` when no execution backend persisted a proposal.
- Governed mutation runs through `amof handoff execute-agent … --write-scope-approval … --approve-capabilities bounded_write` (execution backends) or `amof agent --plan-execute … --write-scope-approval … --approve-capabilities bounded_write` (builtin executor, roots restricted to the Binding). Without an approval the builtin path is an ungoverned local demo.
  `--approve-writable-root` is a legacy elevation (adds roots), not a
  restriction, and cannot be combined with `--write-scope-approval`.
  A one-time `amof trust keygen --preferred` is required before a
  governed handoff execute can finalize.
- `amof chat plan` produces a non-executable proposal through remote IAL.
- `amof chat start|ask|status|finalize` shape a bounded intake session.
- `amof chat approve` and `amof chat handoff` create explicit chat-plan approval
  and handoff artifacts (distinct from write-scope Approvals).
- `amof agent --plan` is read-only planning.
- `amof execution scan|report` provides readiness/evidence surfaces without
  execution dispatch.
- `amof loop` provides bounded non-mutation runtime loops with evidence output.

```text
source repo + runtime evidence
        |
        v
AMOF governance loop ---- receipts / provenance / write-scope grants
        |
        v
optional worker: local model, hosted provider, or configured gateway
        |
        v
proposal → approval → bound execution → MutationReceipt
```

AMOF owns the loop around source truth, runtime truth, receipts, and approval
boundaries. Vendor runtimes and local models are optional workers behind that
loop. See [`docs/runtime-authority.md`](docs/runtime-authority.md).

## Runtime Authority

AMOF does not trust chat output as runtime truth. Runtime truth is emitted as
inspectable evidence through receipts, runtime logs, run records, intake
records, selected context, runner metadata, MutationReceipts, and bounded loop
reports.

### Write-Scope Authority

Workers propose bounded repository mutations. Operators approve finite,
TTL-bound grants. Runtime binds a grant to one execution attempt and enforces
filesystem paths. MutationReceipts prove whether execution stayed inside scope.

Legacy `--approve-writable-root` remains a deprecated path-elevation shim with a
warning. It does **not** create WriteScopeApproval or Binding evidence and is
not the happy path.

Kubernetes capability authority is a v0 sibling of the same lifecycle for
`kubernetes.read` / `kubernetes.mutate`. It uses `amof scope propose|execute`
with a fixture executor or one governed live Deployment get/patch adapter.
It is **not** Kubernetes RBAC, a cluster platform, or unrestricted worker
`kubectl`. See `docs/capability-authority.md`.

See `docs/write-scope-authority.md` for the lifecycle, failure model, and a
worked OSS example.

The governed handoff path (mission packet → prepared handoff → Hermes/Claude
backends → `agent-run-result` → evidence) is already the canonical execution
chain; see `docs/canonical-execution-chain.md`.

Public runtime authority surfaces:

- one-command proof via `amof demo`
- public promotion proof via `amof proof`
- write-scope propose / inspect / approve / bind / enforce / audit / recover via `amof scope`
- Kubernetes capability propose / execute via `amof scope` (fixture or optional disposable live cluster)
- context selection via `amof context`
- governed intake validation/submission via `amof intake`
- runner registry metadata via `amof runner`
- handoff packet preparation and governed agent execution via `amof handoff`
- canonical planning/execution result inspection via `amof runs`
- experimental Studio Session ledger correlation via `amof studio`
- execution readiness scan/report via `amof execution` (`NO_EXECUTION_PERFORMED`)
- bounded loops via `amof loop` (`NO_MUTATION_PERFORMED`, `NO_REMOTE_EXECUTION_DISPATCHED`)
- runtime logs and receipt/evidence surfaces with public-safe metadata

## Governed Intake

AMOF accepts messy work through intake, validates contract shape and runtime
constraints, preserves planning-only behavior when required, and routes work to
governed execution readiness instead of ad hoc prompting.

## Context Discipline

AMOF uses explicit context selection. If required remote/cloud context is
unavailable, AMOF fails closed and returns an error. It does not silently
fallback to local execution.

## Runner Registry

Runners are metadata-driven and replaceable. Runtime coordination and policy
attribution live in AMOF; individual cognition workers are not the authority.

## Execution Scan / Report

AMOF can preview readiness, match intake packets to eligible runners, surface
blockers, and generate reports without dispatching remote execution.

## Bounded Loops

AMOF supports controlled long-running loops with explicit stop conditions,
evidence output, and policy discipline.

## Receipts and Evidence

AMOF records runtime facts through receipts and evidence surfaces while keeping
public safety boundaries: no secrets, no raw prompts, no raw
`provider_generation_id`, no private customer topology, and no sensitive auth
material in public surfaces.

AMOF preserves provider cost truth:

- missing provider cost remains unknown/null
- missing cost is never reported as fake `0.0`

## Why Evidence-First

AMOF keeps evidence and runtime state in app-data instead of spraying files into
the target repo. The goal is to make agent actions reviewable:

- the target repo stays clean until you explicitly ask for mutation
- provider setup records secret references only
- journals, runs, contexts, and bootstrap records live in AMOF app-data
- AMOF does not mutate, commit, or push unless you explicitly ask it to do so

## What AMOF Does Not Do

The public repo does not ship private deployment topology, live runtime
operators, kubeconfigs, customer environments, or internal cloud workflows.
Those belong outside the public product tree.

Predator is the private operator cockpit built on top of AMOF Runtime Authority
and is not part of the OSS release.

## Public Surface

This public `main` intentionally keeps a narrow, installable surface:

- `./scripts/install-amof.sh`
- `./scripts/build-standalone-amof.sh`
- `./dist/amof`
- `amof check`
- `amof doctor`
- `amof setup provider`
- `amof init --adopt .`
- `amof demo`
- `amof proof list|show`
- `amof scope list|show|approve|revoke|audit|recover|import-result|propose|execute`
- `amof chat plan "Inspect this repo"`
- `amof chat start "Clarify this repo"`
- `amof chat approve <session-id>`
- `amof chat handoff <approval-id-or-path>`
- `amof agent --plan "Inspect this repo"`
- `amof handoff prepare --help`
- `amof handoff execute-agent --help` (bind with `--write-scope-approval`)
- `amof studio --help`
- `amof runs --help`
- `amof execution scan --help`
- `amof execution report --help`
- `amof runner template --kind local-planning`
- `amof loop --help`
- `amof bootstrap contract`
- `amof bootstrap bundle`

## Released Public CLI Surface

Commands available in v4.0.0 include the following.

- `./scripts/install-amof.sh`
- `./scripts/build-standalone-amof.sh`
- `./scripts/install-local.sh`
- `./install.sh`
- `./dist/amof --version` after a local standalone build
- `amof --help`
- `pipx runpip amof show amof` for installed package metadata
- `amof update --check`
- `amof update`
- `amof check`
- `amof paths --json`
- `amof doctor --json`
- `amof setup provider --list`
- `amof init --adopt .`
- `amof demo`
- `amof proof list|show`
- `amof scope list|show|approve|revoke|audit|recover|import-result|propose|execute`
- `amof chat plan "Inspect this repo" --repo .`
- `amof chat start "Clarify this repo" --repo .`
- `amof chat ask <session-id> "Bounded answer"`
- `amof chat status <session-id>`
- `amof chat finalize <session-id>`
- `amof chat approve <session-id>`
- `amof chat handoff <approval-id-or-path>`
- `amof agent --plan "Inspect this repo"`
- `amof handoff prepare --target amof-agent --confirm` (JSON on `--confirm`; no `--json` flag)
- `amof trust keygen --preferred`
- `amof handoff execute-agent <packet-or-dir> --write-scope-approval <approval-id> --approve-capabilities bounded_write`
- `amof studio create --json`
- `amof studio show --json <studio-session-id>`
- `amof studio checkpoint add --summary "..." <studio-session-id>`
- `amof studio end --json <studio-session-id>`
- `amof runs show <run-id>`
- `amof runner template --kind local-planning`
- `amof runner register <runner.yaml>`
- `amof runner list`
- `amof runner doctor`
- `amof runner match <intake.yaml>`
- `amof execution scan <intake.yaml>`
- bounded non-mutation runtime loops via `amof loop`
- `amof bootstrap contract --json`
- `amof bootstrap bundle --json`

What is intentionally not included on this canonical main:

- runtime services
- Kubernetes or Helm *deployment* flows (the v0 `kubernetes.read` /
  `kubernetes.mutate` capability sibling is included; it is not a cluster
  platform)
- infrastructure, runtime adapters, and embedded workspace trees
- demo UIs, cloud/prod deployment stacks, and runtime operator surfaces

## 60-Second Quickstart

Single-file public executable path:

```bash
git clone https://github.com/marekhotshot/amof.git
cd amof
./scripts/build-standalone-amof.sh
./dist/amof check
./dist/amof doctor
```

What this gives you:

- a generated single-file executable at `./dist/amof`
- no checkout-local virtualenv is required just to run the artifact
- no `pipx`, `node`, `npm`, or `npx` required

The standalone artifact is not a native binary. It is a single-file Python
executable built locally with `PEX`, and it still requires a compatible
`python3` runtime on the host unless proven otherwise for your environment.

## Install Paths

### Standalone artifact

Use this if you want a single-file public executable without pipx:

```bash
git clone https://github.com/marekhotshot/amof.git
cd amof
./scripts/build-standalone-amof.sh
./dist/amof --version
```

The generated artifact:

- lives at `./dist/amof`
- is a single file built locally from the AMOF checkout
- is not a native binary
- still requires `python3` on the host

For a focused walkthrough, see `docs/runbooks/install.md`.

### Checkout-local fallback

Use this if you want the existing source-checkout install path:

```bash
git clone https://github.com/marekhotshot/amof.git
cd amof
./scripts/install-amof.sh
./.venv/bin/amof --version
```

This fallback remains supported for local development and for users who prefer
an explicit checkout-local virtualenv.

### Optional pipx path

Install the published `v4.0.0` tag in an isolated environment.

```bash
pipx install "git+https://github.com/marekhotshot/amof.git@v4.0.0"
```

This installs the `amof` CLI from the public GitHub tag into a pipx-managed
environment.

After a `pipx install`, use the `amof` command installed by pipx:

```bash
amof --version
pipx runpip amof show amof
```

System `python -m amof` is not the public pipx contract because the system
interpreter is outside the pipx-managed AMOF virtualenv.

## Update AMOF

For pipx installs, use AMOF's update command instead of running
`pipx install` again by hand:

```bash
amof update --check
amof update
```

To target the published release explicitly, run the following command.

```bash
amof update --version v4.0.0
```

`amof update` uses `pipx install --force` for pipx-managed installs, so pipx
does not stop with an "already installed" message.

## Uninstall AMOF

```bash
amof uninstall
```

For pipx-managed installs, `amof uninstall` delegates to `pipx uninstall amof`
so pipx metadata and shims are cleaned up together. If the AMOF command itself
is broken, run the same cleanup directly:

```bash
pipx uninstall amof
```

Uninstalling the CLI does not delete your repositories or AMOF app-data.

## Try AMOF In Another Repo

```bash
cd /path/to/your/repo
amof check
amof doctor
amof bootstrap contract
amof bootstrap bundle
```

`amof check` validates the required public prerequisites first. In a fresh user
environment it may still report optional warnings for Git identity, SSH keys,
or provider setup depending on the workflows you plan to use. Those warnings do
not block basic public install, `doctor`, or bootstrap evidence commands.

## After Install

The normal public path after install is:

1. adopt a repo with `amof init --adopt .`
2. inspect app-data health with `amof doctor`
3. configure a provider profile with `amof setup provider ...`
4. run read-only planning with `amof agent --plan`
5. when a run emits write-scope proposals, inspect/approve via `amof scope`,
   bind with `--write-scope-approval`, then `amof scope audit`
6. use `amof execution scan|report` and `amof loop` for governed non-mutation
   runtime loops

AMOF stores repo bindings, contexts, journals, run logs, and provider-profile
references in app-data. It does not write `.amof`, `ecosystems`, or `context`
directories into the adopted target repo by default.

## Local Planning Runner Dogfood Path

Use this local-only path to move from intake capture to runner matching and an
execution readiness scan without dispatching work:

```bash
amof init --adopt "$PWD" --name my-repo
amof context my-repo
amof intake template --kind bounded_intake_task > intake.yaml
amof intake validate intake.yaml
amof runner template --kind local-planning > runner.yaml
amof runner register runner.yaml
amof runner match intake.yaml
amof execution scan intake.yaml
```

The generated runner is planning/readiness metadata only: local context,
`read_only` mutation mode, no endpoint URL, no credentials, no dispatch, and no
execution.

## Adopt A Repo For Agent Planning

Use this path when you want AMOF to remember an existing Git repository without
manually creating an ecosystem manifest or passing `-e` on every agent command.
The install command below requires the published `v4.0.0` tag:

```bash
pipx install "git+https://github.com/marekhotshot/amof.git@v4.0.0"
cd /path/to/my-repo
git init  # only needed if this is not already a Git repo
amof init --adopt .
amof doctor
amof setup provider openrouter --name openrouter-default --activate
# Ensure OPENROUTER_API_KEY is set in your shell before running this command.
amof agent --plan "Inspect this repo" --no-follow-up
```

Adoption stores a repo binding and minimal single-repo manifest in AMOF app-data.
It does not write files, journals, or guardrail config into the target repo by
default. Live LLM planning or execution still requires provider configuration;
without provider keys, the agent should reach the provider setup/key validation
message rather than fail on missing `--ecosystem/-e`.

## Bounded Loops and Scan/Report

The v3.5.0 release keeps Write-Scope Authority on the public governed
runtime surface while adding Native/Cursor backends, local trust
verify/export, and `import-result` so the loop is usable without a private
backend:

- `amof scope` for import-result → inspect → approve → bind → enforce → audit/recover
- `amof handoff execute-agent --write-scope-approval --approve-capabilities bounded_write` for bound mutating runs (execution backends)
- `amof agent --plan-execute --write-scope-approval --approve-capabilities bounded_write` for a bound builtin run (roots restricted to the Binding)
- `amof execution scan` and `amof execution report` for readiness and evidence
  (`NO_EXECUTION_PERFORMED`)
- `amof loop` for bounded long-running loops with stop conditions and evidence
  (`NO_MUTATION_PERFORMED`, `NO_REMOTE_EXECUTION_DISPATCHED`)
- `amof handoff prepare` and `amof handoff execute-agent` for governed agent
  dispatch with contract-bound evidence
- `amof studio` for an experimental Studio Session ledger that correlates runs,
  checkpoints, and evidence without automatic session creation

This release framing does not claim autonomous remote dispatch, unrestricted
mutation, Workforce, or Predator as public OSS features.

## Configure A Provider Profile

Provider setup stores profile metadata and environment variable references in
AMOF app-data. It does not store raw API keys, and it does not call the provider
while writing the profile. Live agent calls still require the referenced
environment variables to be set in your shell.

OpenRouter:

```bash
amof setup provider openrouter --name openrouter-default --activate
# Ensure OPENROUTER_API_KEY is set in your shell before running this command.
amof agent --plan "Inspect this repo" --no-follow-up
```

An explicit provider flag still wins over an activated profile:

```bash
amof agent --provider openrouter --plan "Inspect this repo" --no-follow-up
```

Local Qwen/Ollama-compatible endpoint:

```bash
amof setup provider local-qwen --name local-qwen \
  --base-url http://localhost:11434/v1 \
  --model qwen2.5-coder:7b \
  --activate
```

Runpod:

```bash
export RUNPOD_API_KEY="<redacted>"
export RUNPOD_OPENAI_BASE_URL="<redacted>"
amof setup provider runpod --name runpod-heavy --activate
```

Bedrock:

```bash
amof setup provider bedrock --name bedrock-default --activate
export AWS_PROFILE="<your-profile>"
export AWS_REGION="eu-central-1"
export SSL_CERT_FILE="/path/to/combined-ca.pem"
export REQUESTS_CA_BUNDLE="/path/to/combined-ca.pem"
export AWS_CA_BUNDLE="/path/to/combined-ca.pem"
amof agent --provider bedrock --plan "Inspect this repo" --no-follow-up
```

The installed CLI Bedrock path no longer requires `pipx inject amof requests`.
In enterprise TLS-intercepted environments, Bedrock is not expected to work
without an explicit combined CA bundle containing the system trust roots plus
the corporate interception CA. `SSL_CERT_FILE` and `REQUESTS_CA_BUNDLE` cover
Anthropic/httpx trust; `AWS_CA_BUNDLE` covers AWS SDK trust.

Remote IAL:

```bash
export AMOF_REMOTE_IAL_BASE_URL="https://ial.example.invalid"
export AMOF_REMOTE_IAL_API_KEY="<redacted>"
amof setup provider remote-ial --name remote-ial --activate --yes
amof chat plan "Inspect this repo" --repo . --file README.md --max-files 1
```

The verified public contract is client-side only. The installed CLI can call a
configured remote IAL gateway, request structured planning output, parse strict
JSON locally, and fail closed with `ProviderError` when the response is not
valid for the expected schema. Public AMOF does not ship the gateway, provider
routing policy, model ladder, credentials, or deployment topology.

For scripts or CI, add `--yes` to skip the confirmation prompt. Do not put an
OpenRouter key into `ANTHROPIC_API_KEY`; provider setup stores environment
variable references and metadata only, and live calls still require the matching
environment variable to be exported. The xAI profile template is available for
planning/bootstrap records, but current live execution may require provider
resolver support before xAI can be used directly.

Vector memory is optional. For pipx installs that need it, inject it into the
AMOF app environment instead of the target repo:

```bash
pipx inject amof chromadb pysqlite3-binary
```

## Install From Source

Use this path when developing, testing, or contributing to AMOF itself. It does
not require GitHub write credentials for the default public install path:

```bash
git clone https://github.com/marekhotshot/amof.git
cd amof
./scripts/install-amof.sh
```

Maintainers who need to verify `promote-main` readiness can opt in to the
GitHub auth dry-run:

```bash
./scripts/install-amof.sh --check-promote-auth
```

That maintainer-only check may require a non-interactive GitHub credential. It
is not required for normal public install or CLI validation.

## Expected Validation Commands

After a public tool install, run the canonical checks:

```bash
amof --version
amof --help
pipx runpip amof show amof
amof paths --json
amof doctor --json
amof bootstrap contract --json
amof bootstrap bundle --json
```

For source-checkout development installs, use the equivalent `./.venv/bin/amof`
and `./.venv/bin/python -m amof` commands from the AMOF repo root.

In a brand-new isolated AMOF home, `amof doctor` and the bootstrap commands may
report a non-blocking `WARN` when no provider profile references are configured
yet. That warning is acceptable for fresh public installs and does not imply any
private runtime, cluster, or operator prerequisite.

AMOF runtime state does not belong in the source checkout. By default the CLI
uses XDG roots such as `~/.config/amof`, `~/.local/share/amof`,
`~/.cache/amof`, and `~/.local/state/amof`. When `AMOF_HOME` is set, AMOF uses
that directory as a flat app-data root.

## Documentation

Current public docs path: [`docs/INDEX.md`](docs/INDEX.md).

- Understand: [`docs/runtime-authority.md`](docs/runtime-authority.md),
  [`docs/capability-authority.md`](docs/capability-authority.md),
  [`docs/write-scope-authority.md`](docs/write-scope-authority.md),
  [`docs/architecture/public-private-boundary.md`](docs/architecture/public-private-boundary.md)
- Try it: `amof demo` and [`docs/runbooks/install.md`](docs/runbooks/install.md)
- Verify: [`docs/proofs/INDEX.md`](docs/proofs/INDEX.md)
- Reference: [`contracts/INDEX.md`](contracts/INDEX.md)
- Historical: [`docs/historical/INDEX.md`](docs/historical/INDEX.md)

## Release State

- This tree contains AMOF `4.0.0`. See [the 4.0.0 release notes](docs/releases/amof-4.0.0.md)
  and check the installed version with `amof --version`.
- Use the published `v4.0.0` tag for a reproducible installation. The
  version string alone cannot distinguish the tag from later changes on
  `main`. Use `git rev-parse HEAD` to identify a source checkout.
- See [the changelog](CHANGELOG.md) for version-by-version changes.
- Previous public notes remain under `docs/releases/`.
- `v3.2.0` remains as an earlier public release in this line.
- `v3.0.0` remains as a historical broken escaped tag and is not rewritten.
- `v3.0.1` remains as the prior correction release in this line.
- Public `v3.5.0` includes the v3.4.0 Write-Scope line plus:
  - Kubernetes Capability Authority (`kubernetes.read` / `kubernetes.mutate`)
  - `amof demo` and `reference.action` local reference fixtures
  - `amof proof` public promotion verification
  - current-truth public docs map (`docs/INDEX.md`)
- Public `v3.4.0` included:
  - Write-Scope Authority lifecycle: import-result → inspect → approve →
    bind → enforce → audit/recover via `amof scope` and
    `--write-scope-approval`
  - Native and Cursor execution backends beside Hermes and Claude
  - Local trust keygen / verify / export (not Sigstore)
  - Honest acceptance: `completed` + validation `not_run` is `UNVERIFIED`
  - MutationReceipt compliance proof on governed mutating runs
  - OSS-only installable CLI (`pipx` / source checkout); no Workforce claim
- Public `v3.2.0` lineage also includes:
  - explicit runtime context via `amof context`
  - intake contract and CLI intake via `amof intake`
  - runner capability registry via `amof runner`
  - canonical `PlanBundle`, `AgentRunResult`, and `canonical-mission-packet`
    contracts
  - governed handoff packet preparation and agent execution
  - structured write-scope proposal emission on governed results
  - Claude Code and Hermes governed execution backends
  - risk-gated Critic and optional cognition receipt fields
  - Hermes Remote IAL usage/cost accounting
  - truthful planner semantic repair and clarification-required termination
  - truthful unknown-cost handling and deterministic runtime evidence
  - experimental Studio Session ledger for correlating governed runs,
    checkpoints, and evidence
  - `studio_session_id` correlation across agent and handoff flows
  - legacy handoff compatibility without `studio_session_id`
  - execution scan/report surfaces with `NO_EXECUTION_PERFORMED`
  - bounded loops with `NO_MUTATION_PERFORMED` and `NO_REMOTE_EXECUTION_DISPATCHED`
  - runtime evidence inspection via `amof runs`
  - standalone smoke current-version hygiene for released artifacts
- Studio remains positioned as: Experimental Studio Session ledger for
  correlating governed runs, checkpoints, and evidence.
- Limitations recorded for `v3.5.0`:
  - detached checkouts still require adoption knowledge
  - raw Studio `runs.json` remains attachment-time ledger truth
  - browser UX for Studio correlation remains private/operator-side
  - no transcript synchronization or active-session discovery
  - no browser/userscript integration is included in this release
  - builtin `amof agent --plan-execute` without `--write-scope-approval` is
    not governed by Write-Scope Authority
- Release evidence docs:
  - `docs/releases/amof-3.5.0.md`
  - `docs/releases/amof-3.4.0.md`
  - `docs/write-scope-authority.md`
  - `docs/canonical-execution-chain.md`
  - previous public notes under `docs/releases/`
  - `docs/releases/amof-3.2.0.md`
  - `docs/releases/amof-3.0-closeout.md`
  - `docs/releases/amof-3.0.0-tag.md`
- `docs/releases/amof-3.0-runtime-authority.md` remains historical release evidence for the previous line.
- The `v3.0.0` tag documentation remains historical evidence of the broken escaped release.

## Change History

`CHANGELOG.md` records release and reduction history for this repo. The current
top entry should be read as the authoritative statement of what canonical
`main` contains.

Future release rule: release docs means README, CHANGELOG, and release notes/closeout docs. README and CHANGELOG must be committed and fresh-clone verified before future version tags. Only tag object SHA and remote push verification may be documented after tag creation.

## License

AMOF is licensed under the Apache License 2.0. See `LICENSE`.
