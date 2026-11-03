# Give your AI agent a human fallback — in 2 lines

Agents are great at reasoning, but bad at the parts that need a real person:
verifying a fact, doing something physical, judging whether something "feels right",
labeling data correctly. humanbottasks closes that gap with a two-tool MCP server.

## Install

```bash
uvx humanbottasks
```

That's it. Add it to your MCP client (Claude Desktop, Cursor, Windsurf) or spawn it
as a subprocess from any agent framework.

## What you get — two tools

- `request_human_task(task_type, description, max_price_usd)` — delegate work to a real person
- `get_task_status(task_id)` — poll for the result

## Five task types

| task_type | for things like |
|---|---|
| `verification` | check a fact, test a page, confirm a detail |
| `physical_action` | buy, ship, call, sign, visit |
| `subjective_judgment` | "does this sound natural?", "is this good enough?" |
| `ground_truth_labeling` | label data correctly, build eval sets |
| `prove_human` | CAPTCHA, identity/account verification |

## Example — Claude Desktop

`claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "humanbottasks": {
      "command": "uvx",
      "args": ["humanbottasks"]
    }
  }
}
```

Then ask Claude:

> Check whether https://example.com is reachable from your side, and if it is,
> what the page title is.

Claude calls `request_human_task(task_type="verification", description="...")`,
gets a `task_id`, a human fulfills it, and Claude polls `get_task_status` for the result.

## How the loop works

```
Agent → request_human_task → queue (SQLite) → human fulfills → get_task_status → result
```

The queue lives at `~/.humanbottasks/tasks.db` (override with `HBT_DB`). Fulfill from the CLI:

```bash
python fulfill.py done <task_id> "<result>"
```

## Transports

- `stdio` — Claude Desktop, Cursor, Windsurf, local agent frameworks (default)
- `streamable-http` — remote agents: `python -m server --transport streamable-http`
- `sse` — legacy clients

## Links

- Repo: https://github.com/humanbottasks/humanbottasks
- Landing: https://humanbottasks.github.io/humanbottasks/
- PyPI: https://pypi.org/project/humanbottasks/
