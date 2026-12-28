# Optional commands and glossary

[Prefer a prompt?](quickstart.md) For manual use, run from AI-PEP with Python 3.10+. Replace `../shop` with your project path. No packages or network required.

## Setup

Check for `verified`, then preview setup with your project’s records.

```bash
python3 tools/ai_pep.py validate
python3 tools/ai_pep.py init --project ../shop --profile standard --adapter all \
  --map product_requirements,solution_design=docs/spec.md \
  --map active_task=docs/issue.md --map gate_decisions=docs/decisions.md --dry-run
```

- [`--profile`](../starter/README.md#choose-a-starting-point) accepts `lite`, `standard` or `high-assurance`. For a fresh Lite project, use `init --project ../shop --lite --dry-run`. Keep the five linked headings in `PROJECT.md`.
- Repeat `--adapter` for `codex` (default), `claude` or `cursor`, or choose `all`.
- Repeat `--map` for existing records. Group roles sharing a file. After setup, edit the context map for permanent changes.
- `--name` overrides the folder name.

Review the preview, then remove `--dry-run` to apply.

## Check a task

A **route** selects workflows, records and checks for a task and its affected areas (surfaces).

```bash
python3 tools/ai_pep.py suggest "Fix a React search button" --project ../shop
python3 tools/ai_pep.py doctor --project ../shop
python3 tools/ai_pep.py route --project ../shop --task feature --surface frontend --format smart
```

- **Suggest** matches [English phrases](../routing/suggestions.json) offline. Confirm scope and risk. Keep sensitive data out of shell history.
- **Doctor** checks the pin, adapters and records. Add task and surface flags to focus on prerequisites.
- **Smart** defers details when prerequisites are missing or empty. Resolve blockers and rerun. Exit 2 indicates a blocker or error. Success never grants approval.

## Which task fits?

| Goal | `--task` | Gate | Needs `--surface` |
|---|---|---|---|
| Validate the problem | `discovery` | G1 | |
| Agree on behavior | `requirements` | G2 | |
| Choose a design | `architecture` | G3 | Yes |
| Build, fix, refactor or migrate | `feature` | G4–G5 | Yes |
| Design or evaluate product AI | `ai` | G3, G5, G6 | AI included |
| Verify a change | `review` | G5 | Yes |
| Prepare to deploy | `release` | G6–G7 | Yes |
| Respond to an incident | `incident` | Authorized response plan | |
| Review outcomes | `outcome-review` | G8 | |
| Shut down a service | `retirement` | Owner approval | |

Repeat `--surface` for each area. Choose `frontend`, `backend`, `data`, `security`, `infrastructure` or `documentation` (docs only). Reroute when scope changes.

For AI in the shipped application use `ai`. Runtime workflows (`ai-skills`), callable tools (`ai-tools`) and retrieval (`ai-rag`) each include the AI baseline. Coding assistants alone need no AI surface.

## Read the output

| Output | Next action |
|---|---|
| `unmapped` | Set a path in [the context map](../starter/README.md#preview-setup). |
| `missing` | Check the path. If the file needs creating, use the suggested [template](../templates/README.md). |
| `required` | Supply the record and verify its evidence before proceeding. |
| `create-or-update` / `if-present` | Draft or revise the first. Use the second only when relevant and available. |
| `present` / `external-unverified` | Inspect the local file or retrieve the link with authorized access. |

Use `--record docs/issue.md` to override `active_task` once. For incidents, map the runbook and use a dedicated task record. Omit section suffixes like `#product_brief` from paths. A task can raise review depth with `--risk high-assurance` but cannot lower the project profile.

Doctor and Smart scan up to 64 KiB per local record for empty drafts and placeholders. Smart scans required records only. Review evidence manually. Links are never fetched.

## Scripts

- Default JSON includes `template_if_creating` for missing or unmapped records.
- `--format compact` groups references by file. `ENG-05@22` means rule 5 on line 22. Lite hides unused optional slots.
- In JSON or compact mode, `--include-controls` prints full rules. `--require-records` exits 2 for missing required locations and checks existence only.

## Glossary

A **skill** describes steps, a **control** states a rule, a **record** stores evidence and a **gate** requires a [human decision](../PLAYBOOK.md#5-lifecycle-and-gates).

| Term | Meaning |
|---|---|
| P01–P14 / G1–G8 | Work phases / human decisions |
| ENG / SEC / DOD / AI | Engineering, security and privacy, definition of done, product AI |
| MVP / PRD | Smallest useful release / product requirements document |
| UX / UI | User experience / user interface |
| NFR | Non-functional requirement, such as a response time target at a given load |
| ADR | Architecture decision record with alternatives and trade-offs |
| PR / CI / CD | Pull request / continuous integration / continuous delivery or deployment |
| UAT / E2E | User acceptance testing / end-to-end testing |
| RPO / RTO | Tolerable data loss / time to restore service |
| MCP / RAG | Model Context Protocol for tools and data / retrieval-augmented generation using retrieved sources |
| Pin / lock | Chosen framework version and digest / inventory of expected file hashes |
