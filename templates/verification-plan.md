# Verification plan and evidence — <scope>

**Owner:** <QA/reviewer> · **Status:** <planned/in progress/blocked/verified> · **Updated:** <date> · **Risk:** <profile> · **Candidate:** <exact commit/artifact/model-config version>

**Use:** P11; quality-assurance. Optional separate record for cross-feature or high-assurance verification; otherwise link CI/test evidence from feature/release. Use actual results, not invented scores.

- Scope and linked acceptance/NFR/control IDs:
- Required test environments, representative authorized/sanitized data, commands and dependencies:
- Test layers/risk coverage: <unit/component/integration/E2E, negative/edge/failure, security/accessibility, performance/recovery, UAT and conditional AI evals>
- Criteria for pass, severity and release blockers: <approved rule links>

| Case / criterion / control ID | Test method and expected result | Actual result / status (pass/fail/blocked/N/A) | Evidence and limitations |
|---|---|---|---|
| <case> | <procedure/threshold> | <result> | <command/report/link> |

- Findings: <severity, reproducible evidence, issue owner/link and retest status>
- Conditional AI: <runtime-ai-design and versioned eval report links, sample size/thresholds>
- Required independent/domain review and UAT: <actual decision links>
- G5/G6 recommendation: <pass/blocked/pending with reasons>; actual approval: <gate record link>.
