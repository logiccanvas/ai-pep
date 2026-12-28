# Solution design — <system/capability>

**Owner:** <technical lead> · **Status:** <draft/approved/superseded> · **Updated:** <date> · **Scope/risk:** <affected modules/profile> · **Inputs:** <approved requirements/NFRs/G2>

**Use:** P06–P07; solution-architecture. Include necessary HLD and scoped LLD, not an exhaustive code description. Reference ENG-01–03 and affected ENG/SEC controls.

## Architecture and decisions
- System context, boundaries, actors, trust/dependency map: <diagram/link>
- Module/service ownership, domain rules, interfaces/contracts and integration flows: <table or links>
- Options considered, trade-offs, selected approach and ADRs:
- Runtime topology, environments, external providers/terms, operational cost and portability:

## Quality and scale
| Concern / NFR | Assumption or bottleneck | Design/control | Verification/scale trigger |
|---|---|---|---|
| <front/back/data/integration> | <workload/growth/failure> | <design> | <check/threshold> |

- Failure handling: timeouts, retries, idempotency, concurrency, limits and recovery as applicable:
- Data: ownership, schema/invariants, queries/indexes, migrations, retention and restore (or link data-design):
- Security/privacy: assets, trust boundaries, threats, access/isolation, protections and verification (or link security-privacy-design):
- Runtime AI: <runtime-ai-design link or justified N/A>.

## Delivery foundation and decision
- Stack/dependency decisions, required CI checks, environments/access, test approach and release dependencies:
- Unresolved risks/decisions, owner, validation actions:
- G3 decision: <link or pending> (include data/security and, where relevant, AI evidence).
