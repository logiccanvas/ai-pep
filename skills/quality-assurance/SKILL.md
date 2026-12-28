---
name: quality-assurance
description: Review changes and verify acceptance, regressions and release readiness. Use for G5 and G6 evidence or independent checks.
---

# Quality assurance

## Context
Use pinned P11 guidance, approved requirements, contracts, risk, exact diff or release version and existing evidence. Check ENG-14–15, SEC-01–03/15, affected controls and applicable completion criteria (G5 DOD-01–08, G6/G7 DOD-09–12). Include relevant AI checks and AI-12–14 for product AI.

## Execute
1. Map acceptance criteria, quality targets, changed trust boundaries and controls to tests. Justify exclusions. Require independent qualified review for high assurance.
2. Review scope, correctness, maintainability, contracts, integrity, failures and security against project conventions.
3. Use representative environments and data. Cover success, denial, isolation, boundaries, failures, regressions, compatibility, accessibility, performance, migrations and recovery as applicable. For AI test adversarial cases and deterministic enforcement separately.
4. Run authorized checks or inspect independent evidence for this version. Rank findings by impact. Include location, reproduction, expected and actual behavior, consequences and proposed fix. Retest repairs without weakening criteria.
5. Apply release-blocker rules. Mark pass, fail, blocked or inapplicable with reasons. Skipped checks cannot pass. Non-blocking risks require authorized acceptance, owner, remediation and expiry.

## Output
Record version, environment, commands, evidence, actual results, limitations, findings, risks and G5/G6 recommendation in the task or release record. Request the responsible humans' decisions.

## Stop / handoff
Missing evidence, required review or mandatory failures block acceptance. Return issues to implementation, architecture or AI engineering. Send G6-approved candidates to `release-management` for separate authorization.
