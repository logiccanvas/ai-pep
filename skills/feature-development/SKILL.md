---
name: feature-development
description: Implement and test an approved feature, fix, refactor or migration. Route new scope or design decisions for approval first.
---

# Feature development

## Context
Use the pinned P09–P10/G4–G5 route. Check project rules, task, acceptance criteria, affected code, contracts, design decisions and local changes. Apply ENG-01–04, SEC-01–03, affected checks and applicable DOD-01–08. Add `ai-engineering` for product AI changes.

## Execute
1. Confirm scope, risk and prior decisions. Reproduce bugs and define regression tests. For refactors specify preserved behavior. For migrations plan compatibility and recovery.
2. Check dependencies, environment, permissions, test commands and automated checks. Plan small testable steps, affected files, data/security risks and rollout. Resolve material gaps and obtain the engineering lead's G4 decision before building.
3. Follow project conventions. Preserve unrelated changes. Get approval before changing scope, dependencies, architecture or access. Keep code, contracts, schemas and specs aligned.
4. Test behavior and contracts including invalid inputs, boundaries and failures. Run required checks in the authorized environment. Fix in-scope failures without weakening tests.
5. Review the diff against acceptance criteria and completion checks. Use `quality-assurance` for deeper or independent verification. High assurance requires independent qualified review.

## Output
Update the task with changed files, version, commands, results, evidence, risks, blockers and next action. Request G5 acceptance from the feature owner and engineering reviewer.

## Stop / handoff
Stop for missing scope, approval, pinned checks or safe permissions. Keep acceptance pending for blocked checks or review. Route design questions back to design. G5 permits no deployment. Use `release-management` when ready.
