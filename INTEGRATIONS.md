# Integrations — humanbottasks in Agent-Frameworks

humanbottasks ist ein normaler MCP-Server. Jedes Framework mit MCP-Support kann
ihn einbinden. Die zwei Tools (`request_human_task`, `get_task_status`) werden
automatisch als Agent-Tools geladen.

## LangChain

```python
# pip install langchain-mcp-adapters langchain-openai
import asyncio
from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain.agents import create_agent

async def main():
    client = MultiServerMCPClient({
        "humanbottasks": {
            "command": "uvx",
            "args": ["humanbottasks"],
            "transport": "stdio",
        }
    })
    tools = await client.get_tools()  # -> request_human_task, get_task_status

    agent = create_agent("openai:gpt-4.1", tools)
    response = await agent.ainvoke({
        "messages": "Verify whether https://example.com is up and report the page title."
    })
    print(response["messages"][-1].content)

asyncio.run(main())
```

## CrewAI

```python
# uv pip install 'crewai-tools[mcp]'
from crewai import Agent
from crewai_tools import MCPServerAdapter
from mcp import StdioServerParameters

server_params = StdioServerParameters(command="uvx", args=["humanbottasks"])

with MCPServerAdapter(server_params) as tools:
    agent = Agent(
        role="Task Delegator",
        goal="Delegate verification tasks to a human over MCP.",
        backstory="Can call humanbottasks to verify facts and trigger physical actions.",
        tools=tools,          # request_human_task + get_task_status
        verbose=True,
    )
    # ... Crew mit Task bauen und kickoff()
```

## n8n (UI)

MCP-Server als Tool-Node einbinden. Für Remote-Agents den HTTP-Transport starten:

```bash
HBT_HOST=0.0.0.0 uv run server.py --transport streamable-http
```

Dann in n8n den MCP-Client-Node auf `http://<host>:8000/mcp` zeigen.

## Dify (UI)

Unter „Tools" → „MCP-Tool hinzufügen" den Server eintragen:
- Typ: stdio
- Command: `uvx`, Args: `humanbottasks`

---

Für Claude Desktop / Cursor / Windsurf: siehe `config/`-Templates oder die
1-Zeilen-Konfiguration im README.
