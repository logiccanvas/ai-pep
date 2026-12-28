---
name: requirements-engineering
description: Turn a validated idea or change into testable requirements, priorities, user flows and acceptance criteria. Use for scope decisions before coding.
---

# Requirements engineering

## Context
Check the pinned route, approved brief, current requirements, contracts and risk. Verify G1 for new products. Use P03–P05, G2, ENG-01–03, relevant ENG-05–08 and SEC-01–03. Include AI-01 for product AI.

## Execute
1. Identify users, goals, roles, permissions, business rules and constraints. Clarify conflicting rules with the owner. Label assumptions.
2. Describe observable behavior, validation, denied access and accessible user flows. Cover loading, empty, error and success states. Link designs and track unfinished work. Avoid prescribing technology without a verified constraint.
3. Define measurable targets for workload, growth, response time, availability, accessibility, security, privacy, recovery and cost. Mark undecided targets as open.
4. Agree on the smallest useful release, exclusions, later priorities, dependencies, milestones and outcome measures. Escalate risk as needed.
5. Split into features. For each, give acceptance examples for success, invalid input, boundaries and failures. Include prohibited AI outcomes where relevant.

## Output
Update the existing scope or feature record with owner, status, value, decisions, targets and examples. Use stable IDs where useful. Request product-owner G2 approval of scope, exclusions and acceptance. Reapprove material changes.

## Stop / handoff
Unresolved material rules, conflicts or untestable criteria block approval. Send accepted scope to `solution-architecture` and relevant AI work to `ai-engineering`. Routine updates can reuse one specification.
