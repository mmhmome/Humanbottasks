# Show HN / Launch Post

Fertig zum Einfuegen (Show HN, X, Discord, Reddit r/MCP r/LocalLLaMA).

---

**Show HN: humanbottasks — human fallback for AI agents over MCP**

Your agent can't do everything. When it needs to verify a fact, make a phone
call, buy or ship something, or judge whether text sounds natural, it can now
delegate that to a real human — over MCP, one line.

Two tools:
- `request_human_task(type, description, max_price)` — submit a task
- `get_task_status(task_id)` — poll for the result

Install:
    uvx --from git+https://github.com/humanbottasks/humanbottasks humanbottasks

Works with Claude Desktop, Cursor, Windsurf (stdio) and remote agents
(streamable-http). Task types: verification, physical_action,
subjective_judgment, ground_truth_labeling, prove_human.

Why: models are great at reasoning and bad at anything that touches the
physical world or needs verified judgment. This is the thinnest possible
"human in the loop" — no SDK, just MCP, the protocol agents already speak.

I kept hitting the same wall: agents confidently asserting things they
couldn't verify, with no clean way to hand off the parts only a human can do.
So I built the handoff. Would love feedback — especially on which task types
matter most to you.

Repo: https://github.com/humanbottasks/humanbottasks
