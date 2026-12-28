---
name: solution-architecture
description: Design or review system boundaries, interfaces, storage, security, infrastructure and material technology choices. Avoid redesigning routine changes.
---

# Solution architecture

## Context
Use the pinned P06–P08/G3 route, approved scope, existing decisions, contracts, schemas, workload and deployment constraints. Apply ENG-01–03, SEC-01–03 and affected controls. Include `ai-engineering` for product AI.

## Execute
1. Confirm measurable quality targets, data sensitivity, risk and constraints. Escalate major uncertainty and high-risk work early.
2. Compare viable designs on scale, security, maintainability, team skills, licensing and total cost. Pick the simplest adequate option. Record significant choices, alternatives and trade-offs in an architecture decision record.
3. Show only needed boundaries, owners, dependencies, interfaces, domain rules and data flows. Reuse schemas. Define consistency, concurrency, invariants and migration compatibility.
4. Check growth, queries, bottlenecks, limits and scaling triggers. Define failure behavior, timeouts, retries, duplicate handling, monitoring and recovery goals.
5. Map threats, trust boundaries, identity, access, privacy, storage and integration risks to controls and tests. Include denied-access and isolation cases. Require AI design and evaluation plans where applicable.
6. Identify delivery and release dependencies, experiments and missing measurements. Seek G3 from the technical lead and required risk reviewers.

## Output
Update affected designs, contracts and decision links with capacity assumptions, mitigations, verification plan, open questions and actual G3 status. Combine notes in Lite where practical.

## Stop / handoff
Block G3 for unresolved mandatory checks, material decisions, missing targets, required AI plans or independent review. Pass approved contracts and testable steps to `feature-development`. Design grants no deployment or data-change authority.
