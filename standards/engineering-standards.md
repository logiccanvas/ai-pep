# Engineering and Architecture Standards

**AI-PEP · ENG**

**Load when:** designing or changing architecture, UI, APIs, storage, integrations, infrastructure or code. Start with ENG-01–03, then read only the affected sections. Security requirements live in [SEC](security-standards.md); runtime AI requirements in [AI](ai-engineering-standards.md); acceptance in [DoD](definition-of-done.md).

**Interpretation:** applicable MUST controls are required. Record justified non-applicability, not blanket exemptions. SHOULD controls are defaults; deviations need a recorded rationale. Project targets and commands are specified in project artifacts, not duplicated here. Evidence may be an existing design, test, diff, CI result or operational record.

## E1 · Architecture and maintainability

| ID | Control | Verification evidence |
|---|---|---|
| ENG-01 | MUST align changes to approved requirements, boundaries, interfaces and acceptance criteria. Material architecture/stack/dependency decisions need an approved, scoped ADR. | Spec and link to relevant ADR/contract |
| ENG-02 | MUST define ownership, module boundaries and dependencies; isolate transport/UI, business rules and persistence/integrations as appropriate. Prefer cohesive modules, dependency inversion where useful, explicit contracts and simple composition. | Design/diff; boundary or architectural tests where useful |
| ENG-03 | MUST use the simplest solution meeting explicit functional and non-functional requirements (NFRs). Assess throughput, latency, concurrency, data growth, availability, failure modes, extensibility and cost. Scale by evidence, not fashion. | NFRs with workload, units and threshold; benchmark/capacity assumptions |
| ENG-04 | SHOULD use consistent naming, typed contracts where supported, small readable changes, meaningful error handling and established patterns. Apply SOLID and DRY purposefully; avoid speculative abstractions and unnecessary dependencies. | Code review; type/lint/build checks |

## E2 · Frontend and user experience

| ID | Control | Verification evidence |
|---|---|---|
| ENG-05 | MUST implement approved user flows, responsive behavior, meaningful loading/empty/error/success states, keyboard access, visible focus and accessible labels for applicable interfaces. Establish accessibility target by product requirements and obligations. | UI acceptance, accessibility checks including manual interaction |
| ENG-06 | MUST separate UI, application state and remote data concerns where appropriate; handle stale state, race conditions and failed requests. Authorization and business invariants belong at trusted server boundaries. | Component/integration tests; SEC authorization evidence |
| ENG-07 | MUST measure agreed frontend performance on representative devices/networks and workloads; avoid wasteful fetches, renders, oversized assets and bundles. Optimize only verified bottlenecks. | Bundle/render/network measurements against NFRs |

## E3 · Backend, integration and concurrency

| ID | Control | Verification evidence |
|---|---|---|
| ENG-08 | MUST validate inputs/outputs against explicit contracts; enforce business invariants at their authoritative boundary. Define compatibility, error behavior and evolution for APIs/events. | Schema/contract, integration and negative tests |
| ENG-09 | MUST design external calls and background work for timeouts, cancellation, bounded retries, backoff, duplicate delivery and partial failure as applicable. Side effects require explicit idempotency or deduplication where repetition is unsafe. | Failure/retry and duplicate-delivery tests |
| ENG-10 | MUST account for resource limits, concurrency and contention. Use bounded queues/work, pagination, backpressure or rate limits where required; define consistency and conflict behavior. | Load, concurrency and failure tests |

## E4 · Data architecture

| ID | Control | Verification evidence |
|---|---|---|
| ENG-11 | MUST document data ownership, canonical representation, identifiers, relationships, constraints, transaction boundaries and consistency requirements. Enforce invariants using database mechanisms when appropriate. | Schema and representative invariant/concurrency tests |
| ENG-12 | MUST assess indexes, query plans, pagination, access patterns and expected data growth; select storage, caching and partitioning based on measured needs. Define invalidation/consistency for caches. | Query plans and benchmark/capacity evidence |
| ENG-13 | MUST version schema/data changes, test them with representative data, and design forward/backward compatibility when versions overlap. Plan recovery, including irreversible migrations; never assume code rollback restores data. | Migration rehearsal and rollback or forward-recovery evidence |

## E5 · Quality and delivery

| ID | Control | Verification evidence |
|---|---|---|
| ENG-14 | MUST choose risk-based checks for behavior and contracts: unit/component, integration, end-to-end, negative/edge, failure and regression tests as applicable. Tests MUST be repeatable and not use uncontrolled live customer data. | Test mapping to acceptance criteria and results |
| ENG-15 | MUST run project's required format/lint/type/build/test checks as applicable; protect shared integration and release branches/environments with review and CI gates. Do not waive failures by default. | CI result for the exact change; reviewer decision |
| ENG-16 | MUST review dependencies, licenses, vendor terms, portability and operational cost before adopting material components. Pin/lock versions and keep dependency updates and known debt visible. See SEC for supply-chain controls. | Dependency/ADR record and build lock or equivalent |

## E6 · Reliability and operations

| ID | Control | Verification evidence |
|---|---|---|
| ENG-17 | MUST specify service objectives, health signals, failure recovery, alert ownership and cost/resource budgets. Use actionable logs/metrics/traces as appropriate; protect sensitive telemetry per SEC. | Monitoring, alert/runbook and NFR evidence |
| ENG-18 | MUST define recovery targets (RPO: tolerable data loss; RTO: recovery time), backup scope, retention and restore procedures where data/state must survive failure. Test restoration, not only backup creation. | Restore test with measured recovery outcomes |
| ENG-19 | MUST distinguish environments/configuration, deploy reproducible artifacts, rehearse applicable migration and rollout, and define rollback/forward recovery and stop criteria. Release through G6/G7 only. | Staging/release evidence, runbook and authorization |

## Review depth

Lite may use compact notes and linked CI evidence; Standard uses separate artifacts only where useful; High assurance requires additional failure/capacity analysis, independent qualified review and rigorous verification. These profiles never omit applicable controls.

**Informative references (not dependencies):** [W3C WCAG overview](https://www.w3.org/WAI/standards-guidelines/wcag/). Adopt applicable accessibility criteria in the product specification; this document does not claim conformance.
