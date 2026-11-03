"""End-to-End-Demo: Agent delegiert Task -> Mensch erledigt -> Agent liest Ergebnis."""
import asyncio, sys, os, re
import store as q

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

HERE = os.path.dirname(os.path.abspath(__file__))


async def main():
    params = StdioServerParameters(command=sys.executable, args=["server.py"], cwd=HERE)
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            tools = await session.list_tools()
            print("== Tools ==")
            for t in tools.tools:
                print(" -", t.name)

            print("\n== 1) Agent delegiert eine Task ==")
            res = await session.call_tool(
                "request_human_task",
                {
                    "task_type": "subjective_judgment",
                    "description": "Bewerte, ob dieser Satz natuerlich klingt: 'Ich habe das Auto gewaschen.'",
                    "max_price_usd": 8.0,
                },
            )
            text = res.content[0].text if res.content else str(res)
            print(text)
            m = re.search(r"task_id=([0-9a-f]+)", text)
            tid = m.group(1) if m else None
            assert tid, "keine task_id gefunden"

            print("\n== 2) Status direkt nach Aufgeben ==")
            res = await session.call_tool("get_task_status", {"task_id": tid})
            print(res.content[0].text)

            print("\n== 3) Mensch erledigt die Task ==")
            q.complete(tid, "Der Satz klingt natuerlich und korrekt.")
            print("Mensch hat abgeschlossen.")

            print("\n== 4) Agent liest das Ergebnis ==")
            res = await session.call_tool("get_task_status", {"task_id": tid})
            print(res.content[0].text)


asyncio.run(main())
