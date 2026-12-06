# Lifecycle and Gates

## States and eligibility
intake → planning → (planning_review when required) → implementation → verification → final_review → complete. planning_correction and implementation_correction are bounded loops; implementation_review is optional. blocked/cancelled and explicit pause never mean complete.

Planning requires source identity/access, complete coherent spec/plan/tasks, cycle validation and risk assessment. In cycles without identified risk, present the validated plan and test strategy directly to the user. For risk, obtain an independent approved planning_review on the exact current version before presenting it. In both paths, require explicit user approval of the technical plan and test strategy before dispatching product/test writes or resuming them. Record the decision, capture the eligible baseline and run validate_state.py. PLAN_AUTHORIZATION_REQUIRED closes implementation eligibility. Conditionally verified is incomplete evidence and opens no gate.

## Required risk categories
Assess every category with evidence: auth/authorization, security-sensitive behavior, persistence/schema migrations, destructive/irreversible changes, public API/external contracts, critical infrastructure/deployment, significant architectural boundaries, cross-system consistency and data-loss/privacy-sensitive work. Require planning review when a category is triggered or Main documents another concrete risk. Resolve uncertainty before declaring eligibility. Size, UI label, deadline or model alone do not classify risk.

Late risk pauses the affected work. Preserve its evidence, move the affected assignment back to planning and review what was already written with that scope. Revalidate changed planning or sources and reassess risk. Renew user approval after a material change to requirements, architecture, contracts, scope or agreed test strategy. An editorial change keeps approval only through the recorded equivalence procedure. Risk review remains tied to the exact updated version, with focused re-review for bounded changes and full applicable review for material changes.

## Independent review and corrections
Final_review always reconciles sources, intent, planning, tasks, code, tests and observed results, including read-only speckit-analyze, in one integrated action. Main routes confirmed findings to the planner or implementer. The same Reviewer rechecks the verified changes and affected scope. Missing required tasks return to the planner and risk assessment. Optional improvements remain outside scope.

Intermediate reviews are optional and purpose-specific. Pending findings/conditioned checks block dependent scope, not unrelated work whose eligibility/ownership remain valid. They never replace required planning or final review.

A Reviewer timeout/compaction is not evidence of loss. Proven unavailability permits recorded replacement after active owner state is resolved; replacement independently reviews full pending scope and previous findings. Main cannot approve itself. A valid prior planning approval is not invalidated merely because Reviewer changes.

## Completion and evidence
Complete requires current independent final approved, matching actual planning/result versions, complete current criterion verification, resolved findings, delivered tasks and no active writer or conditioned check. A stored approval of older bytes is insufficient. Validators recalculate real identities and check eligibility; Main retains evidence before claiming completion. Scope/traceability/verification are universal.

## User attention and delivery
Use the approved plan for routine implementation and corrections. Ask only for a missing applicable plan approval, a material decision, or an essential action that needs the user's access or authority. A user reply applies to the specific decision made. At closure show the diff and observed results. Git delivery, publication, deployment and ticket changes require explicit applicable authority.

## Remote Archive at Closure
After approved final verdict and final validation, perform configured authorized archival in the same session under remote-memory.md. Report archive_status separately; pending archive failure does not change the final Reviewer verdict. Preserve local files when configuration/access/verification/cleanup authority is absent. Closed-cycle cleanup never edits live frozen planning or tracked files without separately authorized migration.
