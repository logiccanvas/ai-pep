---
name: release-management
description: Plan and run authorized releases, recovery, incidents, maintenance, outcome reviews and retirement. Require scoped permission for external or destructive actions.
---

# Release management

## Context
Use pinned P12–P14 guidance and the relevant record, artifact, affected services/data, runbook and targets. Check applicable ENG-13/15/17–19, SEC-01–03/12–15, DOD-09–12 and affected controls. Include AI-14 for product AI. Scope incidents to authorized mitigation.

## Execute
1. Confirm operation, current state, scope, risk, owners, policy, permissions and environment. Draft a plan if access is missing.
2. For releases verify G6 for the exact artifact. Check compatibility, rehearsed migrations, backup/restore, rollback or forward recovery, stages, stop criteria, monitoring and cost. Obtain explicit G7 authorization before deployment.
3. Verify identity, environment, artifact and approval scope before execution. Recheck material changes. Use only authorized pipelines and procedures. On failure stop or use preauthorized recovery. Seek approval for further external or destructive actions.
4. Compare health, performance, errors, integrity, cost and relevant AI signals to targets. Report through authorized channels. Distinguish rehearsals from production. Verify before declaring success.
5. For incidents assess impact, preserve safe evidence and follow approved containment and recovery. Record timeline, scope, approvals and tests. After stabilization address causes, specifications and regressions.
6. Route maintenance through scoped changes. For retirement obtain approval for communication, migration/export, retention/deletion, revocation and shutdown. Verify completion and ownership transfer.
7. Request G8 owner review of outcomes, feedback, incidents, costs and corrective actions at the agreed interval.

## Output
Update the operational record with scope, version, owners, decisions, plan, execution, health and recovery evidence, risks and follow-up. Link runbooks and monitoring.

## Stop / handoff
Missing G6/G7, stale evidence, unsafe permissions, mandatory failures or absent monitoring/recovery block release. Route fixes to development, design changes to architecture or AI engineering and retests to quality assurance.
