# Planning with Spec Kit
The sdd-planner agent invokes the project's official Spec Kit skills and owns the spec, plan, tasks and their corrections. Main establishes cycle identity, supplies accessible sources, and independently checks the package and write boundary. Use the official package as the single plan.

## Ordered artifact workflow
1. Establish exact external cycle identity and an absent assigned artifact_directory. Create sdd-cycle.json first with identity and dynamic inventory. No historic/active-package discovery.
2. Read request, authorized sources and current code/tests enough to ground scope. Source authority and material questions follow Sources and Artifacts; no inaccessible content invented.
3. speckit-specify produces spec.md and checklists/requirements.md, using exact SPECIFY_FEATURE_DIRECTORY, and persists only .specify/feature.json as bootstrap. Validate identity/inventory before generated artifact reads.
4. speckit-clarify only for unavoidable material ambiguity; exhaust evidence/recovery first. User decisions are already authoritative; do not repeat resolved questions.
5. speckit-checklist generates requirement-quality checklists, not implementation test results.
6. speckit-plan produces plan.md, research.md, applicable data-model.md, contracts/ and quickstart.md. In the plan map each affected criterion to runnable checks, the intended behavior, the verification environment and whether a regression needs TDD. Distinguish mechanical verification from a behavioral failing test. Skip only inapplicable artifacts and respect the pre-gate boundaries.
7. speckit-tasks generates dependency-ordered, traceable tasks with exact paths and observable checks. Mark parallel only when prerequisites are satisfied and exclusive ownership proves safety; a task does not dispatch an agent.
8. speckit-analyze is read-only. The planner makes bounded artifact corrections separately and returns original evidence. Main validates the resulting package, assesses all risk categories, obtains independent planning review for risk and asks the user to approve the technical plan and test strategy together. Freeze the package that satisfies both applicable approvals.

## Coverage repair
A required obligation omitted from tasks goes back to the planner under speckit-tasks with source and criterion evidence. Revalidate, reassess risk and renew approval when the agreed terms change. Use speckit-converge only when its actual contract supports the executor, such as proven compatible speckit-implement execution. Native implementer assignments do not establish that prerequisite.

## Evidence
Return Planning Evidence with artifact_reads, changed_paths, generated inventory, source/criterion provenance, non-blocking assumptions, exact validation commands/results and blockers. Keep historical_reads from remote-memory.md separate, never add them to source_ids/artifact inventory. Product source/tests/config/resources remain read-only before eligibility. Only exact per-cycle operational control output may additionally persist locally under Contracts.
