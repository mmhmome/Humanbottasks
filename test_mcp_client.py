"""End-to-End MCP-Protokolltest gegen das gepublishte PyPI-Package.

Simuliert exakt, was ein MCP-Client (Claude Desktop/Cursor) tut:
  connect -> initialize -> list_tools -> call request_human_task
  -> (Mensch erfuellt) -> call get_task_status -> Ergebnis.

Der Server wird als `uvx humanbottasks` (PyPI) via stdio gespawnt.
"""
import asyncio
import re
import sys
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
import store as q


async def main():
    # Lokalen Server spawnen (fuer die Fix-Verifikation).
    # Fuer den Test gegen das PyPI-Package stattdessen:
    #   StdioServerParameters(command="uvx", args=["humanbottasks"])
    params = StdioServerParameters(command=sys.executable, args=["server.py"])
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            tools = await session.list_tools()
            print("=== Tools (via MCP) ===")
            for t in tools.tools:
                print(f"  - {t.name}")

            res = await session.call_tool(
                "request_human_task",
                arguments={
                    "task_type": "verification",
                    "description": "TEST: Pruefe ob die Landing-Page erreichbar ist",
                    "max_price_usd": 2.0,
                },
            )
            msg = res.content[0].text
            print("\n=== request_human_task Antwort ===")
            print(msg)

            tid = re.search(r"task_id=([a-f0-9]+)", msg).group(1)
            print("task_id:", tid)

            t = q.get_task(tid)
            print("\n=== DB-Status (sollte pending sein) ===")
            print(f"  status={t['status']}  typ={t['task_type']}  max=${t['max_price_usd']}")

            q.complete(tid, "OK - HTTP 200, Seite erreichbar")
            print("\n[Mensch hat erfuellt: 'OK - HTTP 200, Seite erreichbar']")

            res2 = await session.call_tool("get_task_status", arguments={"task_id": tid})
            print("\n=== get_task_status Antwort ===")
            print(res2.content[0].text)


if __name__ == "__main__":
    asyncio.run(main())
