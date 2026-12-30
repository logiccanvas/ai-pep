# Connect your project to AI-PEP

Keep AI-PEP and your application in **separate sibling folders**. One AI-PEP checkout can support several projects.

## Set up your project

1. Keep your trusted `ai-pep/` checkout and create a new folder beside it. For an existing application, use its current folder.

   ```text
   Repos/
   ├── ai-pep/       # Framework and its own Git repository
   └── my-store/     # Your application and its own Git repository
   ```

2. Open `my-store/` in Codex, Claude Code or another coding assistant. Give it read access to the sibling `ai-pep/` folder if needed.
3. Send this prompt.

   > Set up AI-PEP from ../ai-pep for this project.

4. Review the proposed setup and answer any questions. The agent can initialize the configuration and verify it. If you want Git for the application, ask the agent to initialize it in `my-store/` too. Existing Git history stays intact.
5. Describe what you want to build. For example, “Use AI-PEP to help me explore an idea for an e-commerce business.”

See the [store walkthrough](../guides/quickstart.md) for the stages and your role in each.

## What connects the folders?

The setup adds three files to your project.

| File | Responsibility |
|---|---|
| [`AGENTS.md`](project/AGENTS.md) | Tells your coding agent how to follow AI-PEP and your project rules. |
| [`.ai-pep/manifest.json`](project/.ai-pep/manifest.json) | Records the framework location, version and checksum. |
| [`.ai-pep/context-map.json`](project/.ai-pep/context-map.json) | Points to project requirements, designs, tasks and evidence. |

Each folder has its own Git history and remote if configured. Avoid putting the application inside the AI-PEP repository. The initializer creates AI-PEP configuration and can add editor adapters. It does not initialize Git or create application code.

## How each request works

```mermaid
flowchart TD
    A("<b>You request a task</b><br/>Let shoppers sign in to view their orders.")
    B("<b>The agent reads AGENTS.md</b><br/>It uses the manifest to locate and verify AI-PEP.")
    C("<b>The agent selects the relevant workflow and checks</b><br/>It follows the context map to your sign-in requirements.")
    D("<b>The agent builds and tests the approved change</b><br/>It verifies shoppers can see only their own orders.")
    E("<b>The agent updates the task</b><br/>It saves test results, blockers and the next step for later.")
    A --> B --> C --> D --> E
```

The agent asks the responsible person when requirements or approvals are missing.

## Choose a starting point

Your agent recommends a [review profile](../PLAYBOOK.md#4-risk-profiles).

| Profile | When to use it |
|---|---|
| Lite | Low-risk work. Use existing records or [one shared note](../templates/lite.md). |
| Standard | Typical products with integrations. |
| High assurance | Sensitive data, critical services or privileged agents. Requires independent qualified review. |

## Preview setup

**For the coding agent**

1. [Validate AI-PEP and preview setup](../guides/commands.md#setup) for the current editor. Link existing records. Show the destination, profile, proposed files and any [conflicts](#existing-files-or-manual-setup) before writing.
2. Once confirmed, apply the setup. Preserve existing files and approvals. In the context map, use one project-relative path or authorized HTTPS link per record. Leave unknowns as `null`.
3. [Check the configuration](../guides/commands.md#check-a-task) and follow the project's `AGENTS.md`. Before coding, record owners, source, tracker, approved design, build and test commands, data limits and permissions there. Log deviations in the manifest.

## Coding assistant adapters

| Tool | How it finds project instructions |
|---|---|
| [Codex](https://developers.openai.com/cookbook/examples/codex/codex_prompting_guide) | Reads `AGENTS.md` directly |
| [Claude Code](https://code.claude.com/docs/en/how-claude-code-works) | [CLAUDE.md](../adapters/claude/CLAUDE.md) points to `AGENTS.md` |
| [Cursor](https://cursor.com/blog/agent-best-practices) | [ai-pep.mdc](../adapters/cursor/ai-pep.mdc) points to `AGENTS.md` |

If your assistant misses the instructions, ask it to read `AGENTS.md` and grant read access to the pinned framework as needed. Setup leaves global settings, prompts and skills untouched.

## Existing files or manual setup

Setup stops on conflicts. If a manifest exists, verify the pin first. Otherwise initialize a fresh sibling folder at the same depth. Merge instructions into existing policies, copy only missing settings, verify relative paths and rerun a route. Preserve approvals.

Without Python, adapt the [starter](project/) and selected adapters manually. Fill in the trusted checkout's relative path, version and SHA-256 of LOCK.json. Verify the pin and file hashes. Combine the task and affected areas from [routes.json](../routing/routes.json) with mapped records. Include the AI baseline for AI sub-areas and check selected skills, standards and gates.

## Upgrading an existing pin

Keep the old checkout available. Validate the trusted new copy and review [changes](../CHANGELOG.md), deviations and starter differences. Obtain the new pin from a fresh sibling initialization. Update the manifest's `framework` fields together after review. Merge instructions, preserve settings and evidence, then verify representative routes. A digest detects changes since pinning but cannot establish initial trust.
