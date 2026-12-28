# Runtime AI design — <capability>

**Owner:** <AI/feature owner> · **Status:** <draft/approved/superseded> · **Updated:** <date> · **Risk/autonomy:** <profile, suggest/confirm/bounded>

**Use:** P08; ai-engineering. Required only for shipped AI capabilities. Apply relevant AI-01–14 and SEC controls; link existing product and architecture records.

## Purpose and selection
- Task, users, prohibited outcomes, deterministic alternative, benefit, fallback:
- Candidate models/configs, quality/cost/latency/privacy/terms assessment, selection/version and reproducibility limits: <decision/evidence>

## Runtime architecture and boundaries
- Flow, state/memory scope, input/output contracts, validation and safe fallback: <diagram/contract link>
- Prompt/instruction/skill versions and trusted loader/resources (if supported):
- RAG (if used): authorized sources, tenant/document filters before context exposure, provenance/freshness/deletion, retrieval quality:
- MCP/external integration (if used): trusted connection, identity, consent, allowed capabilities, data exposure:
- Injection/leakage/poisoning defenses and trusted policy enforcement:
- Resource limits: time, context/tokens, calls, retries, loops, concurrency and spend:

| Tool / capability ID | Contract + version | Read/write, authorized identity and scope | Confirmation / expiry / idempotency | Denied-action test |
|---|---|---|---|---|
| <tool> | <link> | <policy> | <rule> | <test> |

## Evaluation and operation
| Metric/risk/case set | Versioned dataset/rubric | Baseline | Release threshold | Evidence / owner |
|---|---|---|---|---|
| <correctness, safety, groundedness, adversarial/tool/failure, latency/cost> | <rights/version> | <value> | <approved criterion> | <planned/result link> |

- Repeated runs/holdout where applicable; deterministic authorization tests separately:
- Safe telemetry, drift/failure/cost monitoring, disable/fallback/rollback and reevaluation triggers:
- Open risks, required human/independent review, and G3/G5/G6 decision links: <links/pending>.
