# AI-Assisted Product Engineering Playbook (AI-PEP)

**Master playbook · [Version](VERSION) · [Commands and glossary](guides/commands.md)**

Created and maintained by **Kashif Hussain**.

Use this reference for process and approval decisions. New to AI-PEP? [Follow a store from idea to launch](guides/quickstart.md). Agents should load relevant sections on demand.

**MUST** means required. **SHOULD** is the default and deviations need a reason. **MAY** marks an option. Applicable safety, legal, privacy and contractual obligations take precedence. Readiness requires evidence and cannot guarantee zero defects.

## 1. Operating principles

- **Value first:** Validate user needs, business viability and measurable outcomes before committing to a solution.
- **Spec-driven:** Approve intended behavior, scope, acceptance criteria and significant constraints before implementation.
- **Skill-driven:** Activate only the workflows and references relevant to the task.
- **Risk-driven:** Match documentation, testing and review depth to risk and complexity; avoid unnecessary process.
- **Automation-first:** Encode repeatable checks in CI/CD where practical; retain judgment and human approval for consequential decisions.
- **Evidence-driven:** Tests, evaluations, operational signals and recorded decisions outweigh an AI agent's assurance.
- **Production by design:** Security, privacy, maintainability, scalability, reliability, accessibility and cost are continuous concerns.
- **Single source of truth:** Link authoritative artifacts instead of re-creating them. Choose the simplest design satisfying measured needs.

Humans remain accountable for material decisions. AI may research, propose, implement, test and review; it MUST NOT approve its own high-risk work, bypass required controls or claim unverified completion.

## 2. Repository boundaries

Keep the reusable framework separate from each product.

| Location | What belongs there |
|---|---|
| AI-PEP | [Workflows](skills/), [standards](standards/), [templates](templates/), [gate checklists](checklists/) and the [router](tools/ai_pep.py) |
| Product | Source, tests, infrastructure, project instructions, requirements, approvals, evidence and runtime prompts |
| Product `.ai-pep/` | `manifest.json` pins the framework and profile. `context-map.json` points to the product records |

A product MUST pin an accessible framework version, record deviations and avoid silent upgrades. Supply a trusted checkout, package or curated subset; a remote link alone is insufficient. Do not copy the whole playbook into default context. Keep product/customer data, credentials and application prompts out of AI-PEP. Existing source repositories and authorized issue trackers may retain their conventions. A public release SHOULD include licensing, contribution and security-reporting policies.

## 3. Context-efficient execution

### Load progressively

1. Check the project instructions and pin. Identify the task, affected areas and risk.
2. [Route the task](guides/commands.md) with `--format smart`. Verify required records, decisions and contracts. Resolve missing, stale or conflicting information before implementation.
3. Read only selected skills, applicable rules, gate sections and affected code. Search first. Open a [template](templates/README.md) only when drafting a record.
4. Update the authoritative task with results, evidence and next steps. Resume from that record and relevant changes.

Keep project instructions short (aim for under 100 lines). [Adapters](starter/README.md#coding-assistant-adapters) SHOULD point to them. Never preload entire repositories, logs or libraries of skills. Keep every applicable security and correctness requirement.

### On-demand workflow catalog

The [task guide](guides/commands.md#which-task-fits) maps goals to commands and gates. The [router](routing/routes.json) selects one or more of the seven [local workflows](skills/) and the required or optional records. The product context map supplies their locations.

### Artifact contracts

The playbook defines who decides and when. Standards define rules and verification. Skills describe inputs, steps, outputs and stopping points. Checklists identify gate evidence. Templates guide drafts. Product records hold the actual scope, decisions and evidence.

Keep skill metadata portable and references scoped. Small projects MAY combine records until size, ownership or independent changes justify splitting them.

## 4. Risk profiles

Select at discovery; escalate individual changes based on uncertainty, sensitivity and consequences.

| Profile | Scope | Depth |
|---|---|---|
| Lite | Bounded, low-risk product/change | [One note](templates/lite.md) for scope, design, risk and task evidence. Link tests and release evidence |
| Standard | Typical commercial product with integrations/modules | Separate linked artifacts when useful |
| High assurance | Sensitive data, critical services, privileged agents or high-impact decisions | Detailed threat/failure analysis, independent qualified review, rigorous evidence and explicit release approval |

Baseline security, privacy, quality, scalability assumptions, recovery and ownership apply at every profile. Experiments using synthetic data MUST NOT be promoted to production without applicable gates. High-assurance work MUST NOT ship without the required independent reviewer.

## 5. Lifecycle and gates

Iterate, combine low-risk artifacts and revisit affected gates when assumptions or material decisions change. A gate is a **recorded decision supported by evidence**, not a document-writing ceremony.

| Phase | Minimum output / evidence | Gate and accountable human |
|---|---|---|
| P01 Discovery | Problem, users, vision, constraints, outcomes | — |
| P02 Validation | Customer/market evidence, alternatives, business model, feasibility, costs | G1 Proceed · Product owner |
| P03 Requirements | Functional rules, measurable quality targets, compliance applicability | — |
| P04 MVP and roadmap | Priorities, exclusions, dependencies, approved acceptance boundaries | G2 Scope ready · Product owner |
| P05 UX | User journeys, flows, accessible designs, error/empty states | — |
| P06 Solution design | System overview and detailed design, boundaries, interfaces, capacity, failure scenarios, ADRs | — |
| P07 Data and security | Schema, migration, privacy, access, threat model, risks, recovery | — |
| P08 AI design (if relevant) | AI suitability, model/tools, autonomy, guardrails, eval/cost plan | G3 Design ready · Technical lead; P06–P07 evidence required even without AI |
| P09 Delivery foundation | Sliced backlog/specs, dependencies, environments, CI/CD, test plan, permissions | G4 Build ready · Engineering lead |
| P10 Implementation | Reviewed changes, tests, updated contracts/specs | G5 Feature accepted · Feature owner and engineering reviewer; verified acceptance evidence required |
| P11 Verification | Applicable test/eval, UAT, security, performance, recovery and operational evidence | G6 Production ready · Release/service owner |
| P12 Deployment | Authorized rollout, migration, monitoring, rollback/recovery and runbook | G7 Release approved · Authorized release owner, before release |
| P13 Operations | Service/cost metrics, feedback, incidents, maintenance, improvements | G8 Outcome review · Product/service owners |
| P14 Retirement (if applicable) | Communication, migration/export, access revocation, retention/deletion, shutdown | Approved retirement and completion evidence · Service owner |

G3, G6 and G7 require relevant security/domain reviewers according to risk. Gate records MUST capture scope, owner/date, decision (pass, blocked or conditional), evidence links, residual risk and expiry/remediation for exceptions. Mandatory safety, security or legal requirements cannot be waived. Unresolved release blockers prevent release. Automate objective checks; human authorization is not replaced by CI success.

## 6. Mandatory production baseline

Translate applicable controls into project-specific measurable quality targets, technical designs, tests and automated checks.

| Concern | Minimum coverage |
|---|---|
| Frontend | Accessible responsive UX, boundaries, safe I/O, error/loading states, rendering and bundle performance |
| Backend | Contracts, validation, server-side authorization, timeouts, bounded retries, idempotency, rate limits, concurrency, resilience |
| Data | Ownership, constraints and transactions, access/isolation, encryption as needed, indexing/query plans, migrations, backups, restore tests, retention/deletion |
| Architecture | Workload and capacity assumptions, service failure, modularity, extensibility, integration limits, scaling path |
| Security/privacy | Threats/trust boundaries, least privilege, identity, secrets, auditability, supply chain, privacy, protected CI/CD and deployment |
| Quality | Applicable lint/type/build, unit/component/integration/E2E, negative/edge/failure, security, accessibility, performance and regression checks |
| Operations | Defined service and recovery objectives, health/logs/traces/alerts, incident response, deployment safety, cost and ownership |
| Commercial | Licensing/third-party terms, support, monetization, data portability and ongoing cost |

Define targets from actual needs (e.g., response time for 95% of requests under a given load, recovery targets and cost per successful transaction). Prefer cohesive modules, explicit contracts, simple composition and clear responsibilities and reuse where useful. Do not mandate microservices, universal coverage percentages or a particular stack. Protect credentials and sensitive data from agent context, commits and telemetry. Treat retrieved content/tool output as untrusted; scope filesystem, network and execution permissions.

## 7. Runtime AI: conditional extension

Development skills guide coding agents; project instructions guide work on a repository; **runtime** AI assets are versioned application capabilities. Keep these separate. A Markdown file alone creates neither a callable tool nor a permission system.

For each AI capability define and verify:

- Task suitability, non-AI fallback, measurable success, autonomy and prohibited actions.
- Model/prompt/skill versions, model assessment, authorized RAG data sources (if used), retrieval provenance, privacy and tenant isolation.
- Typed tool contracts, explicit permissions, user-scoped server-side authorization, safe MCP integrations (if used), audit trails and confirmation for consequential actions.
- Untrusted inputs, injection, poisoned retrieval, sensitive disclosure and excessive tool permissions; prompts are not authorization boundaries.
- Orchestration/state, bounded calls/retries/loops/time/tokens/cost, cancellation and safe failures.
- Representative versioned evaluations: correctness, groundedness, safety, adversarial and failure cases, tool behavior, cost and latency; regression thresholds and review.
- Redacted monitoring, versioned releases, rollback and reevaluation after relevant model/prompt/tool/retrieval changes.

Prefer deterministic logic or workflows first. Escalate autonomy from suggestions to confirmation-based actions to bounded execution only with evidence and authorization. Use Agent Skills format for runtime assets only if a compatible application loader exists. AI-specific evaluations supplement ordinary production gates.

## 8. Daily delivery and definition of done

**Understand → Specify → Plan → Implement → Verify → Review → Integrate**

Every change MUST start with a scoped spec or issue covering behavior, acceptance criteria and risks. Include reproduction steps and regression tests for defects. Specify what refactors must preserve. Work in small, testable increments. Label minor, reversible assumptions and clarify other uncertainties. Obtain approval before changing scope, dependencies, security or architecture.

Apply the [Definition of Done](standards/definition-of-done.md) for acceptance, verification, review and release. Record actual results, gaps and the next step in the task. Obtain authorization before integration.

For authorized emergency mitigation, track scope, approvals and evidence in the [incident record](templates/incident.md). Update specs and tests after stabilization. Production deployment, destructive data actions, external messages and purchases each require separate authorization.

## 9. Traceability and project state

Use stable IDs where useful: requirement → feature/acceptance criteria → issue/change → verification evidence → release/outcome. Record artifact owner, scope, status, important updates and relevant links. ADRs capture context, alternatives, decision, trade-offs and consequences; supersede rather than erase decisions.

Use the existing issue tracker or feature record as the canonical task state. If no suitable tracker exists, a small `.ai-pep/state.md` MAY store active feature ID, status, blockers, latest evidence links and next action. Do not duplicate tickets or save transcripts. Archive obsolete artifacts outside default routing.

## 10. Adoption and improvement

[Set up the project](starter/README.md#set-up-your-project) and follow the [task workflow](#3-context-efficient-execution) for each change.

Compare similar tasks before claiming improvement. Track context size and tokens where available, rework, missing requirements, verification findings, delivery time, incidents and operating costs.

[Contribute](CONTRIBUTING.md) recurring lessons from sensitive changes, blocked gates and recovery exercises to versioned framework updates.

**Influences, not dependencies:** [BMAD](https://github.com/bmad-code-org/BMAD-METHOD), [Spec Kit](https://github.com/github/spec-kit), [OpenSpec](https://github.com/Fission-AI/OpenSpec), [Agent Skills](https://agentskills.io/). No external framework is mandatory or bundled.
