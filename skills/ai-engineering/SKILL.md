---
name: ai-engineering
description: Design, change and evaluate AI in the shipped product, including prompts, agents, tools, skills and retrieval. Skip when AI only assists development.
---

# Runtime AI engineering

## Context
Check the pinned route, product scope, assets, data rights and policy. Use P08/G3 and P10–P12/G5–G7 as applicable. Apply relevant AI, ENG, SEC and DOD-05/09–12 checks. Keep product AI separate from coding instructions.

## Execute
1. Confirm need, simpler alternatives, success criteria, prohibited outcomes, autonomy and human fallback with owners. Escalate data risks. Consequential autonomy requires high assurance.
2. Compare models and settings on representative quality, latency, cost, availability, privacy and terms. Pin available versions and document uncertainty.
3. Define typed inputs/outputs, prompts, skills, state, memory and allowed tools. For retrieval or integrations record sources, provider exposure, permission filtering, isolation and injection defenses.
4. Enforce access, least privilege, consequential-action approval and time/token/call/loop/spend limits outside the model. Validate outputs before use. Handle cancellation, retries, duplicate effects and fallback.
5. Before G3 version the evaluation plan, baseline, dataset rights, scoring and thresholds. Cover routine, boundary, adversarial and failure cases. Repeat as needed. Test authorization separately and arrange domain review.
6. Use `feature-development` for approved changes. Rerun evaluations and security checks for model, prompt, tool, retrieval or policy changes. Record failures and limits.
7. Define redacted quality, cost and latency monitoring, disable/rollback steps and reevaluation triggers.

## Output
Link design decisions, versions, permissions, risk, thresholds, results and recovery in the existing record. Keep sensitive traces out of chat.

## Stop / handoff
Block unclear rights, unauthorized actions or integrations, failed thresholds and missing independent review. Coordinate with architecture for G3, quality assurance for G5/G6 and the authorized release owner for G7.
