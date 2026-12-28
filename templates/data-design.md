# Data design — <domain/storage boundary>

**Owner:** <data/module owner> · **Status:** <draft/approved/superseded> · **Updated:** <date> · **Inputs:** <requirements, solution design and schema links>

**Use:** P07; solution-architecture. Separate only where complexity or ownership warrants it; otherwise capture these fields in solution-design. Apply ENG-11–13, ENG-18 and relevant SEC controls.

## Domain and data model
| Entity / dataset | Owner / classification | Canonical identity, units, relations and invariants | Authoritative schema |
|---|---|---|---|
| <entity> | <owner/classification> | <contract> | <link> |

- Transaction/consistency boundaries, constraints, concurrency and conflict handling:
- Access and tenant isolation, retention/delete/export (link security design):
- Expected growth, access/query patterns, indexes/query plans, pagination, cache/partition decisions and consistency:
- Versioned migration, compatibility during rollout, representative test data:
- Backup scope, RPO/RTO, restore and irreversible-change recovery:
- Verification links: invariants, isolation, query/load/concurrency, migration and restore evidence (planned/actual):
- Decisions/risks and owner: <links>; G3 reference: <link/pending>.
