# Build and feature — G4–G5

Use applicable gate only. Record actual evidence and owner decisions in the canonical task/PR or [gate-decision.md](../templates/gate-decision.md). Do not duplicate verification results.

## G4 Build ready — Engineering lead
- [ ] Bounded approved feature/defect/refactor/migration spec with observable acceptance criteria and risk reviewed.
- [ ] Applicable G2/G3 decisions linked; dependencies, slices and affected contracts/controls understood.
- [ ] Project conventions, required environment/CI/test commands, scoped permissions and verification plan ready.
- [ ] Human engineering-lead decision linked; missing approvals/blockers marked.

Evidence: [feature change](../templates/feature-change.md), applicable ENG-01–04/14–15 and SEC-01–03/14, plus affected/conditional AI controls.

## G5 Feature accepted — Feature owner and engineering reviewer
- [ ] DOD-01–02: accepted scope, aligned code/spec/contracts and decision links.
- [ ] DOD-03–05: applicable checks, ENG/SEC evidence and conditional AI evaluations passed; actual failures/blockers recorded.
- [ ] DOD-06–07: review findings addressed, independent review where required, migration/recovery risks addressed and no unresolved blockers.
- [ ] DOD-08: task record/evidence updated and actual feature-owner/reviewer acceptance linked.

Evidence: [feature change](../templates/feature-change.md), [verification plan](../templates/verification-plan.md) if needed, [Definition of Done](../standards/definition-of-done.md). G5 is not deployment permission.
