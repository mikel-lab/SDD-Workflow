---
name: sdd-workflow
description: Run an explicitly requested SDD cycle with four Codex agent profiles. Also handle explicitly requested SDD archival, tracked artifact migration or PR references.
---

# SDD Workflow

## Authority and invariants
Main is the chat that starts the cycle. It owns user contact, scope, lifecycle, evidence and recovery, with its existing model and reasoning effort. Only the invoking chat dispatches. Use the planner, one of the two implementers per batch, and the independent reviewer through their native profiles. Subagents do not delegate.

Preserve eight invariants: specification before implementation; plan before implementation; requirement → specification → tasks/changes → verification traceability; implementation verification; independent final review for every cycle; findings return to Main for correction and the same Reviewer rechecks the delta; evidence before completion; scope protection.

Explicit activation authorizes intake and planning within the requested scope. Product and implementation test edits require the user's explicit approval of the applicable technical plan and test strategy, plus an independent planning review when there is risk. An existing scoped approval can be used if it meets the current evidence contract. Routine in-scope work proceeds on that authority. Git delivery, publication, deployment and scope expansion need their own applicable authority.

| Profile | Model | Effort | Role |
| --- | --- | --- | --- |
| sdd-planner | gpt-6.3-astra | high | Spec Kit planning |
| sdd-implementer-main | gpt-6.1-terra | high | Default implementation and TDD |
| sdd-implementer-simple | gpt-6-luna | high | Mechanical implementation and checks |
| sdd-reviewer | gpt-6.3-astra | high | Independent read-only review |

## Core sequence
1. Intake: identify request/sources and exact workspace/SpecKit roots; select a new isolated cycle ID/directory without discovering historical packages. Follow [Sources and Artifacts](references/sources-and-artifacts.md).
2. Delegate official Spec Kit specification, necessary clarification, checklist, plan and tasks to the same planner under [Planning](references/planning.md). Create sdd-cycle.json first, inventory all generated artifacts, validate external identity, and run read-only speckit-analyze. Keep product files read-only before eligibility.
3. Assess all nine risk categories under [Lifecycle and Gates](references/lifecycle-and-gates.md). For evidenced risk obtain independent approval of the exact plan version first. Present the technical plan and test strategy together for user approval. Validate and freeze the eligible version.
4. The [Main](references/main.md) procedure owns state, dispatch and recovery. Route verified, dependency-ready work to the default or mechanical implementer under [Execution](references/execution.md) with exclusive write ownership and current approval evidence.
5. Obtain one independent integrated final review under [Reviewer](references/reviewer.md), including read-only speckit-analyze and reconciliation of intent, planning, changes and evidence. Main routes confirmed corrections to the appropriate author and returns the verified result to the same Reviewer. Replacement needs demonstrated unavailability and full pending-scope review.
6. Complete only with current independent approved final verdict, required verification and no pending findings/conditioned checks. Validate current identities and gates; record evidence and residual risks. Report any archival limitation separately.

## Operational evidence and validators
Use [Contracts](references/contracts.md) and the shipped schemas/operational-state.schema.json for version 2 state, immutable events and evidence in .sdd/cycles/<cycle_id>/, separate from frozen planning. Main alone writes control records. Preserve the user's decision and original agent results. Record requested and observed runtime configuration. Existing version 1 cycles use their original workflow and can be inspected with this one.

scripts/validate_cycle.py checks external cycle identity, isolation, inventory and references. scripts/validate_state.py is read-only: capture planning/product versions, inspect state/history/evidence and reject ineligible transitions, unresolved risk, stale versions or ownership overlap. Run identity validation at planning completion, before required review/freeze/implementation and final reconciliation; run state validation before affected transitions/assignments and recovery. Recalculate actual file identities; never trust a declared approved label alone. Validators neither intercept all tools nor authenticate reviewers or semantic dependency coverage: independent inspection remains required.

## Remote Memory (Conditional)
The project may configure an authorized documentation destination in .sdd/config.json. Do not read the remote index at intake or routinely load history. Read [Remote Memory](references/remote-memory.md) only for configured closure archival, a justified bounded lookup, explicit storage/import or tracked-artifact migration, or authorized PR preparation. Setup/reference-only administrative operations need no development cycle. Missing configuration/access preserves local evidence; archive_status is separate from task verification. Routine cleanup preserves tracked/active/user files. Do not configure new destinations, import history, create PRs or add archive automation implicitly.

## Quick Reference
| Action | Required guidance |
| --- | --- |
| Main orchestration and approval | Main; Sources and Artifacts; Planning; Execution; Lifecycle and Gates; Contracts |
| Planner | Planning; Sources and Artifacts; Lifecycle and Gates; Contracts |
| Default and mechanical implementers | Execution; Sources and Artifacts; Lifecycle and Gates; Contracts |
| Independent Reviewer | Reviewer; Sources and Artifacts; Lifecycle and Gates; Contracts |

Read applicable references completely before acting. Spec Kit is the planning artifact authority. Use the compatible Superpowers execution practices in Execution within the approved plan.
