# Forum-/Community-Posts (fertig zum Copy-Paste)

Englisch, weil die Zielgruppe (AI-Builder) englischsprachig ist.
Posten braucht deine Accounts — die Texte sind einsatzbereit.

---

## Reddit r/MCP

**Title:** I built humanbottasks — delegate anything your agent can't do to a real human, over MCP

**Body:**
Two tools. That's the whole API:

- `request_human_task(type, description, max_price)` — verification, physical_action, subjective_judgment, ground_truth_labeling, prove_human
- `get_task_status(task_id)` — poll for the result

Install: `uvx humanbottasks`

Works over stdio (Claude Desktop, Cursor, Windsurf) and streamable-http (remote agents).

I built this because I kept hitting the same wall: agents confidently asserting things they couldn't verify, with no clean handoff for the parts only a human can do. The existing options either want me to wire up a marketplace account or bolt on a whole SDK — I wanted the thinnest possible thing that just works.

It's an MVP (SQLite queue, no payments yet — I fulfill tasks manually right now). Honest question for this sub: which task type actually matters to you? Where do your agents actually get stuck?

Repo: https://github.com/mmhmome/Humanbottasks

---

## Reddit r/LocalLLaMA

**Title:** Local agents can now call a human — humanbottasks (MCP, stdio, no cloud)

**Body:**
If you run local agents (Ollama/LM Studio + LangChain/CrewAI), here's a human-in-the-loop fallback that's just an MCP server on your own machine. No cloud account, no hosted service.

- stdio (spawn it as a subprocess, same as any MCP server) + streamable-http for remote
- Two tools: request_human_task / get_task_status
- SQLite queue, you (or anyone) fulfill via a one-line CLI

Install: `uvx humanbottasks`

Why this matters for local agents specifically: local models are even worse at verification and physical-world actions than frontier models, and they can't buy things or pick up a phone at all. A local agent that can delegate the "actually check this" part to a human is much more useful.

Repo: https://github.com/mmhmome/Humanbottasks

---

## X/Twitter (Thread, 3 Posts)

**Post 1:**
Your agent can't do everything. Now it can ask a human — over MCP, one line:
`uvx humanbottasks`

**Post 2:**
Two tools: `request_human_task` and `get_task_status`. That's it. Verification, physical actions, subjective judgment, ground-truth labeling — delegate it to a real person, poll for the result. stdio + streamable-http.

**Post 3:**
Built this after watching agents confidently assert things they couldn't verify, with no clean handoff for the human parts. Open source, MIT, works with Claude Desktop / Cursor / Windsurf / local agents.
https://github.com/mmhmome/Humanbottasks

---

## Discord (MCP / LangChain / n8n / Dify servers)

**Kurzer Blurb:**
> humanbottasks — human fallback for AI agents over MCP. Two tools (request_human_task / get_task_status), stdio + streamable-http, one-line install:
> `uvx humanbottasks`
> MIT, works with Claude Desktop/Cursor/Windsurf and local agent frameworks.
