# Release and operations — G6–G8 and retirement

Use relevant gate only. Record exact release candidate, scope, authority and evidence in the canonical release/service record or [gate-decision.md](../templates/gate-decision.md). Mandatory failure, unresolved blocker or absent authorization prevents production release.

## G6 Production ready — Release/service owner plus risk reviewers
- [ ] DOD-09: exact artifact/version, feature acceptance, required UAT and applicable regression/security/accessibility/performance/AI evidence verified.
- [ ] DOD-10: applicable migration rehearsal, backup/restore, rollback or safe forward-recovery verified against agreed targets.
- [ ] DOD-11: monitoring/alerts, service owner/runbook, resource budgets and residual risks reviewed.
- [ ] Required independent/domain review completed; actual readiness decision linked.

## G7 Release approved — Authorized release owner (before execution)
- [ ] G6 approved for identical scope/artifact; material changes re-reviewed.
- [ ] Target environment, operator, stages/window, stop criteria and authorized recovery procedure confirmed.
- [ ] DOD-12: actual scope-bound human authorization obtained before deployment.
- [ ] After authorized execution: record rollout, health evidence, failures and recovery if needed.

## G8 Outcome review — Product/service owners
- [ ] Post-release service/quality/cost and conditional AI signals measured against targets.
- [ ] Customer feedback, incidents, root causes and improvements recorded with owners/next review.
- [ ] Actual outcome review decision/evidence linked.

## Retirement — Service owner (conditional)
- [ ] Approved communications, migration/export, retention/deletion and access revocation plan.
- [ ] Authorized shutdown and verification of residual dependencies/costs; completion evidence reviewed.

Evidence: [release record](../templates/release-record.md), [service operations](../templates/service-operations.md), [DoD](../standards/definition-of-done.md), applicable ENG-13/17–19, SEC-09–15 and conditional AI-12–14.
