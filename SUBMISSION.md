# humanbottasks — Directory Submission Copy

Fertige Texte fuer MCP-Registries (mcp.so, PulseMCP, glama.ai/mcp, smithery.ai, Cline Marketplace).
Einfuegen bei Submission; Tagline/Description je nach Feld passend kuerzen.

## Name
humanbottasks

## Tagline (eine Zeile)
Human fallback for AI agents — delegate anything a model can't do to a real person, over MCP.

## Description (lang)
humanbottasks is a managed human-service layer for AI agents. When an agent hits
something it can't or shouldn't do itself — verify a fact, make a phone call,
buy or ship something, judge whether text sounds natural, label ground-truth
data — it delegates the task to a human over MCP and polls for the result.

Two tools: `request_human_task` (submit a task with a type, description and max
price) and `get_task_status` (poll status and read the result).

Task types: verification, physical_action, subjective_judgment,
ground_truth_labeling, prove_human.

Transports: stdio (Claude Desktop, Cursor, Windsurf, local frameworks) and
streamable-http (remote agents).

## Category / Tags
human-in-the-loop, task-delegation, human-fallback, agent-tools, mcp

## Install
uvx --from git+https://github.com/humanbottasks/humanbottasks humanbottasks

## MCP client config
{"mcpServers":{"humanbottasks":{"command":"uvx","args":["--from","git+https://github.com/humanbottasks/humanbottasks","humanbottasks"]}}}

## Use cases (fuer Directory-Description)
- Prove a claim before the agent states it (verification)
- Phone calls, purchases, shipments (physical_action)
- "Does this sound natural / is this good?" (subjective_judgment)
- Ground-truth data for fine-tuning and evals (ground_truth_labeling)
- CAPTCHA / account / identity checks (prove_human)

## Repo
https://github.com/humanbottasks/humanbottasks
