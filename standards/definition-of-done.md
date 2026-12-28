# Definition of Done (DoD)

**AI-PEP · DOD**

**Load when:** completing a feature, defect, refactor, migration, runtime AI change or production release. Use with applicable controls in [ENG](engineering-standards.md), [SEC](security-standards.md) and conditional [AI](ai-engineering-standards.md). This is the canonical completion rule; future checklists link to these IDs rather than repeat policy.

## D1 · Change completion (G5)

An implementation is **done** only when all applicable items pass:

| ID | Required outcome |
|---|---|
| DOD-01 | Approved scope and acceptance criteria met. Unapproved material scope, dependency, architecture or security changes resolved. |
| DOD-02 | Changed code, contracts, schema, specs and relevant documentation align; decisions and justified deviations linked. |
| DOD-03 | Applicable format/lint/type/build and risk-based tests pass; regression tests cover changed behavior, negative/edge and failure cases as needed. Evidence corresponds to the exact change. |
| DOD-04 | Applicable ENG and SEC controls verified, especially access behavior, data integrity, sensitive information and measurable performance/NFRs. |
| DOD-05 | Runtime AI only: evaluation thresholds, applicable safety and permission tests, versioned assets, fallback and resource limits verified (AI controls). |
| DOD-06 | Review findings resolved or non-blocking risks explicitly accepted by authorized owner with remediation/expiry. High assurance has independent qualified review. |
| DOD-07 | Migration, deployment compatibility and recovery implications addressed; no unresolved release blockers in the changed scope. |
| DOD-08 | Canonical task/PR record contains changed scope, evidence, status and next action. Feature owner and engineering reviewer accept G5. |

## D2 · Production readiness and release (G6/G7)

Feature completion does not authorize deployment. A release is ready only when:

| ID | Required outcome |
|---|---|
| DOD-09 | Release scope, artifact/version and applicable acceptance/UAT, regression, security, accessibility, load/performance and AI checks verified in representative conditions. |
| DOD-10 | Applicable migration rehearsal, backup/restore, rollback or safe forward-recovery verified against agreed service/recovery targets; rollout and stop criteria documented. |
| DOD-11 | Monitoring, alerts, cost/resource limits, incident/runbook and service owner established; privacy/security and operational risks reviewed. |
| DOD-12 | G6 readiness approved; G7 explicit release authorization obtained; deploy via approved environment and pipeline. Record rollout and health checks; use G8 for post-release outcome review. |

## D3 · Evidence and status

Store evidence in a single existing task/PR/release record, not a new duplicate checklist:

```yaml
scope: <feature/change/release and version>
applicable_controls: [ENG-..., SEC-..., DOD-...] # add AI controls if relevant
checks:
  - id: <control or criterion>
    status: <pass|fail|blocked|not-applicable>
    evidence: <test/CI/report/decision link; reason for N/A>
decision: <pending|accepted|blocked>
owner: <accountable human>
reviewer: <authorized reviewer; independent if required>
residual_risk: <risk/approval/expiry/remediation or none>
next_action: <next step or none>
```

Record actual commands/results and limitations; a skipped, blocked or failed applicable check is **not** a pass. If an essential test cannot run, report why and keep the gate blocked until verified. A time-bounded accepted non-blocking residual risk is not a passing test and cannot waive mandatory obligations. A conditional decision is not authorization to release with unresolved blockers.

Automate objective checks; require human judgment for acceptance, exceptions and release approval. AI agents cannot fabricate evidence, declare their own high-risk work approved or mark a blocked gate complete.

Lite can use a short evidence record; Standard uses linked CI/PR and relevant specialist results; High assurance adds independent review and rigorous evidence. Gate criteria are not relaxed merely to reduce documentation.
