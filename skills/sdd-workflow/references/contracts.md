# Contracts

Use these ordered recipes for every role handoff. Keep each field present, concise, and evidence-based. Use `none` when a field has no entries so the shape remains explicit.

## Cycle Identity Handoff

Create this block once from Main's values and reuse it byte for byte for each role. Values stay literal and independent of the manifest. Keep `artifact_directory` relative to `speckit_root`.

```text
manifest: <exact absolute sdd-cycle.json path, or pending before first creation>
cycle_id: <exact root-generated identity>
workspace_root: <exact absolute workspace root>
speckit_root: <exact absolute SpecKit root>
primary_source: <exact primary source identifier>
source_ids: <complete ordered list of exact literal source identifiers>
artifact_directory: <exact directory relative to speckit_root>
identity_mode: <--new-cycle | --expected-continuation-of exact-cycle-id>
cycle_validation_command: <exact command using every value above and each literal --expected-source-id>
```

The block must not be abbreviated in a retry or follow-up. Add action-specific scope and evidence after it; do not repeat the skill body or role instructions in the handoff.

## Cycle Status

```text
state: <current normative lifecycle state>
transition: <proposed next state and triggering condition>
sources: <source, access method, evidence or limitation>
routing: <native Planner, default/mechanical Implementer or independent Reviewer, bounded task and evidence>
delegation: <native agent ID and reference to its latest Delegation Record, or none>
gates: <risk assessment, conditional planning review, user plan and strategy approval, cycle/state validation and current frozen baseline>
blockers: <condition, evidence, impact, owner, and required resolution>
user_attention: <none, or reference to an unavoidable User Attention Request>
risks: <known risk, likelihood or impact, and mitigation>
next action: <single accountable action and required gate>
```

## Cycle Checkpoint

Maintain this compact operational record in the root chat, with session-scoped runtime checkpoint storage when available. It is not a governed planning artifact: do not add it to `sdd-cycle.json`, change the approved artifact set, or write it into a consumer's planning package. Keep exact references to evidence rather than duplicating full transcripts.

```text
cycle_id: <exact current cycle identity and reference to its literal Cycle Identity Handoff>
state: <current lifecycle state>
baseline: <frozen current artifact identities, repository revision/diff identity, and review evidence>
decisions: <explicit user decisions, scope limits, pauses, and documented assumptions>
assignments: <task IDs, active/completed/blocked status, owning agent IDs, exact owned paths, and result references>
dependencies: <completed and pending prerequisites, unavailable essential sources or tools>
reviews: <review owner and verdict, open findings, conditioned checks, attempt counts, and recovery evidence>
next_transition: <next allowed state, its remaining conditions, and accountable action>
```

Refresh after meaningful state changes and before compaction when possible. Recover the preserved identity and compare current baseline and agent status before resuming. Do not redispatch completed or still-active assignments merely because context was compacted. Missing state is recovered from authorized cycle evidence; it is not permission to guess a gate verdict or rediscover unrelated packages.

## Historical Read Record

Use only after a justified read under [Remote Memory](remote-memory.md); otherwise report `historical_reads: none`. Keep this record in role results and the operational checkpoint, not as a new governed artifact. Do not add historical reads to `source_ids`, `artifact_reads`, the manifest inventory, or the literal Cycle Identity Handoff.

```text
question: <concrete unresolved question and why current evidence is insufficient>
repository: <authorized documentation repository>
revision: <exact remote commit read>
paths: <exact index and document paths read at that revision>
conclusion: <relevant finding, applicability check, or unresolved limitation>
```

Reference the record in downstream briefs rather than copying documents. Separate records may identify different pinned revisions. An adopted planning change still follows the ordinary Main and review contracts. Index reads performed solely to update the catalog at closure are administrative publication reads, not historical evidence for the task. Explicit migration inventories are recorded separately as `import_inventory`.

## Archive Result

At closure or after explicit import, report the storage outcome independently of the development-cycle verdict. Do not create a new approval gate.

```text
archive_status: <stored | partial | pending | not_configured>
archive_location: <repository, exact remote commit, archive ID and index path; or none>
verification: <inventory/hash and index read-back evidence; or exact missing check>
local_cleanup: <exact deleted or retained paths and reason; never implied>
```

## User Attention Request

Use for a material decision, essential access or authority under [Lifecycle and Gates](lifecycle-and-gates.md). Ask for the plan and test strategy approval in one request. Reuse an applicable decision already supplied. Internal blockers and routine corrections follow the normal result contracts.

```text
blocker: <necessary action that cannot safely proceed>
evidence: <exact source, observed failure, or unresolved material contradiction>
attempted_recovery: <relevant source checks, safe alternatives, and internal corrections already tried>
why_user: <why existing authority/evidence cannot resolve it and why the user's input is indispensable>
required_input: <smallest specific decision, essential content, access, or authority needed>
affected_scope: <work paused before the affected action and independent work that may still proceed>
```

Record the answer as a scoped cycle decision, revalidate any changed baseline, and resume automatically. Do not interpret an answer as approval of unrelated publishing, scope expansion, or residual risk.

## Delegation Record

Keep one compact record per native agent in the root chat, linked from Cycle Status. Fill requested values before spawning and update observed values only when runtime evidence becomes available. Reuse its agent ID on follow-ups rather than repeating the record. This is not a new governed artifact and must not change the manifest, approved baseline, or Cycle Identity Handoff. Do not create another agent or review to gather this metadata.

Use the exact runtime agent ID, including native identifiers such as `/root/planner`. Agent IDs in assignment ownership, evidence provenance and review records are opaque identifiers. Resolve files only from the separate path fields.

```text
agent_id: <runtime agent identifier; pending before spawn; not verified if unavailable>
requested_role: <exact native sdd-* profile>
requested_model: <model from that profile>
requested_effort: <configured requested effort when exposed>
selection_evidence: <supported tool/profile arguments actually used, or blocking limitation>
context_policy: <none | recent | all | not verified>
context_argument: <exact supported argument and value used, or not verified>
context_reason: <self-contained brief, or task-specific need and boundary check for inherited history>
effective_model: <runtime-observed value, or not verified>
effective_effort: <runtime-observed value, or not verified>
runtime_evidence: <agent-linked metadata source and observed values, or not verified>
configuration_status: <verified | not verified | mismatch | blocked>
```

`verified` requires matching runtime evidence for the effective model and effort and a supported context selection. Use `not verified` for missing observability. A confirmed contrary value takes `mismatch` precedence. Use `blocked` if the required profile or source boundary cannot be applied. Pause the affected assignment for mismatch or blocked and record the recovery attempt in Cycle Status. These observations confer no approval. Every role receives the literal identity and a bounded brief.

## Planning Evidence

Preserve the accepted original Planner result at the current planning baseline under `planning_evidence.evidence_refs` using kind `planner_result` and the native agent ID as producer. Main records its own boundary and coherence checks alongside it. Every eligible v2 plan has one original Planner result. A Reviewer must be independent of that planner and of the implementers.

```text
cycle_id: <generated cycle identity from sdd-cycle.json>
source_ids: <complete authorized source identifiers from the manifest>
artifact_directory: <exact selected package directory, relative to speckit_root>
artifact_reads: <every active governed artifact path read in this action; none when no artifact was read>
historical_reads: <none, or exact Historical Read Records for bounded remote lookups>
artifacts: <resolved root plus complete generated artifact paths and purpose>
evidence: <source or repository evidence mapped to requirement or decision>
assumptions: <each assumption in the required four-line assumption format>
routing evidence: <complexity, isolation, dependencies, owned paths, and independent checks>
questions: <none, or unavoidable material question, evidence reviewed, and why only user input can resolve it>
changed_paths: <exact SDD artifact paths written in this action, including .specify/feature.json when official speckit-specify created or updated it>
cycle_validation_command: <exact validate_cycle.py command with manifest, expected workspace, cycle ID, SpecKit root, primary source, each repeatable source ID, artifact directory, and exactly one new-cycle or expected-continuation identity>
cycle_validation_result: <exit status plus concise stdout or stderr evidence>
blockers: <unresolved condition, evidence, recovery tried, impact, and accountable next action>
```

## Writing Assignment

```text
profile: <sdd-implementer-main or sdd-implementer-simple, with routing evidence>
objective: <bounded behavior or outcome from an approved task>
criteria: <applicable approved criterion identifiers and expected evidence>
owned paths: <exclusive exact paths or path boundaries permitted for this assignment>
prohibited paths: <exact paths or boundaries reserved for others or outside scope>
dependencies: <completed prerequisites and permitted interfaces>
base state: <branch/worktree/revision, current artifact baseline, state validation and plan_authorization evidence, workspace condition>
checks: <tests, builds, lint, inspection, and expected result>
delivery contract: <Implementation Evidence fields, evidence location, and handoff recipient>
```

Include the selected profile and the actual native agent ID as the assignment's profile and owner_id in v2 state. Record closure with the original result or observed stop evidence in a committed event before another writer takes overlapping paths. Reserve the cycle control store, official package and exact bootstrap to their respective owners. Link each delivered task to the completed implementer assignment's original result_ref under the current planning baseline. An implementer may use a read-only assignment for a verification-only delivery.

## Implementation Evidence

```text
changed paths: <exact paths changed by this delivery>
historical_reads: <none, or exact Historical Read Records for bounded remote lookups>
behavior: <criterion-to-observed-behavior mapping>
tdd: <criterion, expected failure before product edits with command/result, passing check and checked versions, or mechanical verification rationale>
checks: <exact command or inspection, exit status/output evidence, and checked baseline>
blockers: <condition, evidence, recovery tried, impact, and accountable next action>
residual risk: <remaining risk, affected criterion, and mitigation or follow-up>
```

## Reviewer Result

```text
cycle_id: <cycle identity from the manifest supplied by the root chat>
source_ids: <complete authorized source identifiers from the manifest>
artifact_directory: <exact selected package directory supplied by the root chat>
artifact_reads: <every active governed artifact path read in this action; none when no artifact was read>
historical_reads: <none, or exact Historical Read Records for bounded remote lookups>
changed_paths: <exact paths changed by the reviewed delivery, or none for a planning-package review>
scope: <artifact set, delivery, or integrated result reviewed plus baseline identity>
criterion evidence: <criterion-to-source, artifact, code, test, or observed-result mapping>
findings: <structured confirmed findings with reviewed location, impact, concrete case and expected correction>
commands: <exact read-only command or inspection and result>
cycle_validation_command: <exact validate_cycle.py command with manifest, expected workspace, cycle ID, SpecKit root, primary source, each repeatable source ID, artifact directory, and exactly one new-cycle or expected-continuation identity>
cycle_validation_result: <exit status plus concise stdout or stderr evidence>
conditioned checks: <required check not completed, reason, affected criteria, accountable role, and retry condition>
residual risk: <verified remaining risk and impact>
status: <approved | corrections required | conditionally verified>
```

Select exactly one Reviewer status:

- `approved`: all required evidence and checks for the reviewed scope are complete and no correction finding remains. This is the Reviewer's verdict, not a user confirmation.
- `corrections required`: one or more findings require a change before approval; the root chat routes bounded correction automatically.
- `conditionally verified`: an environmental or access condition prevented a required check from completing; list it under `conditioned checks`. This status records incomplete verification and satisfies no approval gate. Resolve checks internally whenever the authorized runtime permits them.

For each confirmed finding return one JSON object with exactly `id`, `review_id`, `criterion`, `severity`, `path`, `line`, `impact`, `case` and `expected_correction`. Use a workspace-relative path and a positive one-based line from the reviewed version. For missing work cite the controlling criterion or contract line. The `case` object has nonempty `steps`, `observed` and `expected` strings. A case may reference a concrete execution or source inspection as long as it shows the discrepancy. Required evidence that could not be obtained goes in conditioned checks.

Main stores the original finding object under evidence/ with kind `review_finding`, the native Reviewer's ID and the originating review's exact planning and product versions. Add that same reference to the original review's evidence_refs and to the finding's evidence_ref. Preserve it when applying or resolving corrections. The referencing IDs and criterion must match the original object.

## Operational state and read-only CLI
Main alone persists state.json, events/ and evidence/ inside .sdd/cycles/<cycle_id>/ and outside the governed manifest. Create new cycles with operational schema_version 2 in the checkpoint, payload and every event. Keep existing version 1 cycles on their original workflow version for execution. Use `--state` with `--inspect` to check their history and evidence, without advancing them. The schema and CLI also describe `--state` with `--transition` for v2 eligibility and `--capture` for snapshots.

### User approval for v2

Keep `plan_authorization` null until the user explicitly approves the technical plan and test strategy. Main preserves that decision as a JSON evidence file recorded by `Main`, of kind `plan_user_decision`, with exactly `cycle_id`, `planning_baseline_id`, `decision` (the value `approved`), `message_ref`, `scope` and `test_strategy`. Record the actual user message or its stable reference. The current record has `approved_baseline_id`, `applicable_baseline_id`, `decision_ref` and `equivalence_ref`. Set both IDs to the approved plan hash and leave `equivalence_ref` null for a direct approval. The decision ref carries the approved planning ID and a null implementation snapshot.

After an editorial change, Main compares the actual terms across both versions, preserves the original decision, and records the applicable new ID and a `plan_editorial_equivalence` evidence ref. Its JSON has exactly `cycle_id`, `approved_baseline_id`, `applicable_baseline_id`, `assessment` (the value `unchanged`) and `reason` explaining the compared changes. Main records the original direct approval in committed history before carrying it forward. Preserve its decision reference during an editorial comparison. Clearing or replacing the decision ends that approval's continuity. The equivalence ref carries the new planning ID and a null implementation snapshot. Material changes require renewed user approval. When planning review applies, the current independent verdict is still required on the exact new baseline. Main checks the actual decision and semantic equivalence.

### Snapshot verification

The external identity flags match validate_cycle.py. Product capture requires --base-revision and one --snapshot-scope regular JSON file in exact cycle evidence/: {schema_version:1,required_inputs:[relative-path],excluded_outputs:[{path:relative-path,kind:build|cache|temp,reason:nonempty-string}]}. No other input/exclusion flag family. Capture never writes or emits product contents. Main stores returned inventory/id. Scope hash is control metadata in snapshot exclusions, not a generated-output permission.

Scope version 1 retains exactly those three fields and its existing snapshot shape/identity. Opt-in version 2 requires exactly `schema_version`, `required_inputs`, `required_file_aliases` and `excluded_outputs`; the new field is an array of unique literal relative UTF-8 paths. Declare canonical source files/trees as ordinary required inputs and consumed file aliases separately. Alias declarations cannot overlap each other, ordinary required inputs, active controls or output exclusions. Parents must be existing nonsymlink directories and the final alias entry must be a symlink. Its raw relative UTF-8 POSIX target is validated component by component with `lstat` before collapsing parent steps: intermediate symlink/missing/non-directory components and workspace escape fail immediately, including escape followed by return or a symlink then `..`. Real-directory then parent steps and `.` are permitted when every traversed parent is safe. The final target must be a nonsymlink regular workspace file already in the expanded required input set. Absolute, dangling, chained and directory bindings fail; no generic symlink traversal is enabled.

With aliases in use, the snapshot adds bytewise sorted `file_aliases` records with exactly `path`, raw `link_target` and canonical `resolved_path`. The existing inventory hashes target bytes, size and executable bit; aliases carry bindings rather than duplicated contents. No `file_aliases` field is emitted when unused. Alias paths are protected dependencies: skip only exact validated aliases during regular-file collection, never report aliases or their ancestors as ignored omissions and never hide them through output exclusions. Current snapshots/gates recompute actual bindings and bytes, so raw spelling, same-byte retargeting, content and executable changes revoke older evidence. Verification `dependency_coverage.required_inputs` may name an exact declared alias only after actual current snapshot validation maps it to the captured required target; stored binding claims alone grant no coverage. Tracked aliases receive the same explicit validation, while undeclared index/base links and submodules remain unsupported. Semantic alias/dependency declaration completeness still requires independent inspection.

Planning snapshots cover exact inventoried artifacts/manifest plus applicable bootstrap. Product snapshots cover pinned-base/current actual tracked/untracked regular content and required ignored dependencies; executable bits/add/delete count, staging alone does not. Exclude only exact active artifacts/control files and explicit justified output paths, never workspace_root/speckit_root/specs root/source/config/required dependencies. Reject unsupported file types, escaping links or ambiguous coverage; semantic dependency completeness remains independently assessed.

Git ignored-directory summaries have one trailing slash terminator, accepted only in the ignored collection after path, uniqueness and nonsymlink-directory validation. An ignored summary disjoint from tracked/untracked inputs, declared dependencies and active controls is recorded as an opaque `ignored` omission: its contents are neither inspected nor hashed. This does not classify the directory as generated output or prove dependency completeness. Declare any needed ignored inputs in `required_inputs`; overlapping summaries must reopen strict covered traversal and cannot report an ancestor omission over included dependencies. Reopened ignored ancestors are partitioned at real child directories disjoint from protected paths; those children may remain opaque. Disjoint ignored optional symlink entries are individually disclosed without following targets. Derived omission names receive literal relative-path and UTF-8 validation. No omission may be an ancestor of a required, tracked/untracked or control input, and declaring a previously omitted input reopens its coverage. Required/protected and nonignored symlinks without the explicit version 2 alias declaration above, and covered devices/FIFOs, remain unsupported. Explicit output exclusions still undergo source/config/resource and dependency guards, including actual subtree inspection when Git summarized its filenames. A build/cache name alone grants no exclusion permission. Main and Reviewer must reconcile these disclosed omissions against the task's actual dependencies before claiming complete evidence.

Main creates immutable numbered hash-linked event files with full payload, writes/flushed temporary files, renames, then atomically replaces/flushed checkpoint referencing the committed event. Checkpoint is the commit point; orphan events never grant approval. A corrupt record does not reconstruct missing verdicts. Keep last consistent state or block. Local hashes are integrity checks, not authenticated attestations.

Reviewer Result also includes reviewer_id, review_id, review_kind, planning_baseline_id and implementation_snapshot_id. Findings retain IDs and correction/resolution references; corrected is not resolved until Reviewer confirms. Preserve original results and checked version/command/exit evidence.
