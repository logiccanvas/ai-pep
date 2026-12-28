# Discovery and design — G1–G3

Use only the relevant gate. Record decisions in [gate-decision.md](../templates/gate-decision.md) or the canonical issue/record. Links to evidence are required; boxes are prompts, not approvals. Consult the master playbook, applicable standards and risk profile.

## G1 Proceed — Product owner
- [ ] Problem, target users, outcome measures and assumptions identified.
- [ ] Customer/market evidence, alternatives, feasibility and commercial/cost hypothesis evaluated; unknowns explicitly recorded.
- [ ] Provisional risk profile, owners and next validation actions documented.
- [ ] Product owner's actual decision/link.

Evidence: [product brief](../templates/product-brief.md); SEC-01–03 as applicable to research.

## G2 Scope ready — Product owner
- [ ] Functional requirements and business rules, measurable NFRs, MVP scope/exclusions and acceptance criteria approved.
- [ ] Dependencies, priorities and unresolved constraints reviewed; necessary UX/design work tracked rather than assumed done.
- [ ] Scope, owner and approved decision linked.

Evidence: [product requirements](../templates/product-requirements.md); ENG-01–03, applicable ENG-05–08 and SEC-01–03.

## G3 Design ready — Technical lead and relevant risk reviewers
- [ ] Architecture boundaries, contracts, material ADRs, workload/scaling and failure/recovery design assessed.
- [ ] Applicable data design, migrations, security/privacy threat/control evidence and relevant UX constraints reviewed.
- [ ] If runtime AI: suitability, autonomy/tools/retrieval boundaries, evaluation thresholds and resource/fallback plan reviewed.
- [ ] Material unknowns/mandatory failures resolved; independent qualified review where required; decision linked.

Evidence: [solution design](../templates/solution-design.md), conditional [data](../templates/data-design.md), [security/privacy](../templates/security-privacy-design.md), [AI](../templates/runtime-ai-design.md); relevant ENG, SEC and conditional AI controls. G3 applies even without runtime AI.
