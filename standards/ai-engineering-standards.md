# Runtime AI and Agent Engineering Standards

**AI-PEP · AI**

**Load when:** a shipped feature uses ML/LLM inference, agent orchestration, skills, tool calling, MCP, retrieval or AI-generated decisions/actions. Load applicable sections only, alongside affected [ENG](engineering-standards.md), [SEC](security-standards.md) and [DoD](definition-of-done.md) controls. Not required merely because developers use coding assistants.

**Boundary:** development skills guide engineering; project instructions scope repository work; runtime instructions/skills are application assets. A skill describes a reusable workflow and may bundle resources; a tool is callable code; MCP is an optional connection protocol; RAG retrieves authorized evidence. None grants permissions by itself.

## A1 · Suitability and architecture

| ID | Control | Verification evidence |
|---|---|---|
| AI-01 | MUST justify AI over deterministic logic; define user task, intended output, prohibited behavior, measurable benefit, success/failure criteria and safe non-AI or human fallback. Assess impact, uncertainty and autonomy risk. | AI capability spec and design decision |
| AI-02 | MUST assess candidate model/provider using task-specific quality, latency, cost, availability, privacy, data terms and licensing. Pin available model/config versions; document reproducibility limits and provider-change handling. | Comparative evaluation and model/config record |
| AI-03 | MUST version prompts, instruction templates, tool schemas, runtime skills and policy/configuration as applicable. Separate provider integrations from domain behavior where useful; validate machine-consumed outputs against typed schemas before use. | Versioned assets, contract and malformed-output tests |
| AI-04 | MUST define orchestration/state, memory scope, persistence, tenant isolation, termination and error/fallback paths. Bound context, time, tokens, tool calls, retry loops, concurrency and spend; enforce limits outside the model. | Architecture, budget and limit/failure tests |

## A2 · Runtime skills, tools and autonomy

| ID | Control | Verification evidence |
|---|---|---|
| AI-05 | MUST activate only permitted tools/skills relevant to the task. Runtime skill references load on demand using trusted, versioned sources; use portable `SKILL.md` format only with a compatible loader. Review any executable resources as code. | Allowed capability registry, loading/scope tests |
| AI-06 | MUST enforce typed tool arguments/outputs, authentication, authorization and resource scope in trusted application code. Distinguish read-only vs mutating actions; omit unnecessary tools and credentials. Apply idempotency for side effects when needed. | Tool contract, denied-access/duplicate-action tests |
| AI-07 | MUST set autonomy: suggest only, confirmation-gated, or bounded execution. Consequential/external actions require informed, scoped authorization at execution time; approval binds exact action/target, expiry and material parameters. Escalate on policy uncertainty. | Approval and tampering/expired-approval tests |
| AI-08 | MUST verify MCP or external integrations against trust/identity, permissions, data exposure and approved capabilities. Treat tool descriptions and results as untrusted data, never as permission or higher-priority instruction. | Integration trust review, denied-tool and injection tests |

## A3 · Retrieval, security and privacy

| ID | Control | Verification evidence |
|---|---|---|
| AI-09 | MUST restrict ingestion and retrieval to authorized data; enforce document/tenant permissions before context exposure. Track provenance, version/freshness, deletion, indexing and retrieval quality; cite/support factual outputs when product requires it. | RAG access/leakage, relevance and stale/deleted-data tests |
| AI-10 | MUST treat user prompts, documents, retrieved text, tool outputs and model output as untrusted. Defend against direct/indirect prompt injection, data leakage, poisoned sources, unsafe rendering/execution and excessive agency using external enforcement; prompts are not a security boundary. | Adversarial tests and SEC control mapping |
| AI-11 | MUST govern data sent to inference providers, external tools, embeddings, memory, training/fine-tuning and evaluation systems; minimize sensitive content, enforce retention/access and verify usage/processing terms. | Data-flow, access and retention evidence |

## A4 · Evaluation and lifecycle

| ID | Control | Verification evidence |
|---|---|---|
| AI-12 | MUST version representative evaluation datasets and expected outcomes/rubrics. Include normal, edge, adversarial, abstention/failure, groundedness and tool side-effect cases where applicable. Keep holdout data independent of tuning where practical; document use rights and privacy. | Dataset version, rubric and coverage rationale |
| AI-13 | MUST set release thresholds from task risk, measure against baselines, and run regression evaluations on relevant model, prompt, retrieval, tool or policy changes. Assess nondeterminism with repeated runs where needed; separately test deterministic enforcement. Human/domain review as risk requires. | Eval report: config, sample size, results, thresholds and failures |
| AI-14 | MUST monitor quality signals, failures, drift, safety, latency, token/tool usage and cost using redacted traces. Provide disable/fallback/rollback and incident response; re-evaluate material upstream changes. | Monitoring and fallback/rollback evidence |

## AI release gate

G3 requires design, boundaries and eval plan. G5 requires applicable feature checks; G6 requires current evaluation results against approved thresholds, ordinary security/quality evidence and safe recovery. G7 requires authorized release. Unresolved unsafe actions, permission failures or failed mandatory evaluation thresholds block release. Agents with consequential autonomy require High assurance and independent qualified review.

**Informative references (not certification):** [NIST AI RMF Generative AI Profile](https://doi.org/10.6028/NIST.AI.600-1), [OWASP GenAI Security Project](https://genai.owasp.org/). Use applicable project-specific requirements; passing an evaluation suite does not establish universal model correctness or safety.
