# SDD Workflow

A portable distribution for specification-driven development in Codex. Start a cycle explicitly with `$sdd-workflow`. The chat that starts the cycle owns user contact, assignments, scope, approvals, recovery and evidence.

## Cycle and profiles

| Profile | Model | Effort | Responsibility |
| --- | --- | --- | --- |
| `sdd-planner` | `gpt-6.3-astra` | `high` | Prepare the specification, plan, test strategy and tasks with Spec Kit. |
| `sdd-implementer-main` | `gpt-6.1-terra` | `high` | Implement product changes and regression fixes, including their tests. |
| `sdd-implementer-simple` | `gpt-6-luna` | `high` | Execute mechanical edits with agreed verification. |
| `sdd-reviewer` | `gpt-6.3-astra` | `high` | Review risk-bearing plans and every final result in read-only mode. |

The chat checks the Spec Kit artifacts and assesses risk. A plan with identified risk needs an independent review of its current version. Every cycle needs the user's approval of the technical plan and test strategy before product or test edits. A material change requires renewed approval. Editorial changes use documented equivalence, and a required planning review still covers the exact current version.

The chat assigns dependency-ready work with exclusive write paths, including generated outputs. It uses Terra by default and Luna for mechanical changes such as text edits and internal renames. The implementer owns both code and tests. Superpowers guides test-driven development, debugging, review feedback and verification. For a behavior change the implementer records the expected failure before editing that behavior, then verifies the fix. Mechanical batches use the agreed checks.

The independent final review reconciles the plan, code, tests and observed results. It returns actionable findings with file and line, impact, a concrete case and the expected correction. The same reviewer verifies the corrections. The chat shows the diff and results at closure. Commit, push, publication and deployment require applicable authority.

Spec Kit owns the official planning artifacts and stays installed per project. The installed skill uses the project's Spec Kit skills and preserves cycle identity and the inventory of generated artifacts. User contact stays in the invoking chat, whose model and effort are selected independently of the four agent profiles.

## Local records and validation
.sdd/cycles/<cycle_id>/ holds Main-written state/events/evidence separately from frozen SpecKit artifacts. Local means the current execution workspace; it does not require Git commits or publication. Do not blanket-ignore .sdd/, auto-edit consumer config or recreate missing approvals. Atomic checkpoint commit references immutable hash-linked events; orphan candidates are not committed approvals.

validate_cycle.py preserves identity/inventory/source/path isolation. validate_state.py is read-only and checks typed state/history/evidence, risk gates, current planning/product snapshots, review/findings/coverage and ownership. Capture modes emit JSON without writing. Product capture uses a fixed snapshot-scope JSON file inside exact cycle evidence, actual dirty/untracked/dependency input coverage and exact exclusions, never the workspace/SpecKit root. Unsupported or incomplete input fails explicitly. Required inputs nested in ignored caches stay strictly covered while disjoint ignored directories and optional links are explicitly unverified omissions; targets are not followed. Declaring an omitted input makes it covered, and protected links or malformed omission paths still fail. See the shipped schema, CLI help and references/contracts.md. The validator is not a runtime interceptor. Local integrity checks complement inspection of user decisions, reviewer independence and dependency coverage. New cycles use operational state v2. Use `--state` with `--inspect` to read v1 evidence. Continue an active v1 cycle with its original workflow version.

Required file aliases use an explicit scope version 2. Declare the canonical source files or trees in `required_inputs` and each consumed symlink separately in `required_file_aliases`:

```json
{
  "schema_version": 2,
  "required_inputs": ["cache/sdk/Source"],
  "required_file_aliases": ["cache/sdk/include/header.h"],
  "excluded_outputs": []
}
```

For `include/header.h -> ../Source/header.h`, the snapshot adds a `file_aliases` binding with `path`, literal `link_target` and canonical `resolved_path`; the target's bytes, size and executable bit remain in `inventory`. The alias and its ancestors cannot be ignored or excluded as output. Only one-hop relative links to already-required regular files inside the workspace are supported. Every literal target component is checked before collapsing `..`; intermediate links, missing paths, files used as directories, workspace escape, chained links, directory targets and control overlap fail. Safe real-directory then parent traversal remains supported. Current gates recompute bindings and target bytes; verification may name the exact declared alias only after current identity validation. Semantic dependency completeness still requires independent inspection.

Scope version 1 keeps exactly `schema_version`, `required_inputs` and `excluded_outputs`, with its existing strict link rejection and snapshot identities. Version 2 requires the additional alias array; an empty array adds no `file_aliases` snapshot field. No SDK edits or generic symlink traversal are needed.

## Install and upgrade
Requires Python 3.11+; the optional official skill validator requires its existing PyYAML dependency. Configure SDD_PYTHON when needed; no global Python changes are necessary.

```sh
bash scripts/install.sh --dry-run
bash scripts/install.sh
```

The installer validates the source, backs up the managed skill and any existing managed profiles, and installs the four profiles above. It retires the exact historical Orchestrator and High implementer profiles. Other profiles are preserved. Dry-run lists actions. Choose a temporary destination with `CODEX_HOME` to exercise installation without modifying your usual setup.

For rollback, use the reported backup to restore the managed skill and backed-up agent files to the same destination. Remove a newly installed managed profile only if the previous installation lacked it. Preserve unrelated profiles and newer work. Finish active cycles using the workflow version that created them before upgrading their installation.

## Verification
```sh
PYTHONDONTWRITEBYTECODE=1 python3 scripts/validate.py
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v
SDD_PYTHON=python3 bash tests/test_install.sh
bash -n scripts/install.sh tests/test_install.sh
git diff --check
```

This portable distribution has identity, state/snapshot and temporary-destination installer regressions. Static policy guards are not a live Codex execution; independent bounded behavioral exercises and final review assess actual compliance. Local results are distinct from remote CI and release. No token/time savings are claimed.

## Remote memory (optional)
A project may explicitly configure .sdd/config.json and an authorized documentation repository/INDEX.md. Detailed remote-memory.md procedure is loaded only for configured closure archival, justified history, storage/import or tracked-artifact migration, or already authorized PR references. No intake archive search, GitHub automation or background synchronization. Missing config preserves local data and does not change task verdict.

Keep a brief referral to the installed skill in project AGENTS.md instead of copying its body. Setup does not configure a destination automatically and does not migrate or untrack existing artifacts. A PR may include one direct verified package link per represented cycle; a later session recovers only bounded receipt/index metadata unless substantive history is justified. Archive publication/cleanup remain separately authorized and verified.
