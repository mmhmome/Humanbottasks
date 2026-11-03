"""Smoke-Test: Queue end-to-end + MCP-Handshake (Tools auflisten + Task aufgeben)."""
import asyncio, sys, os
import store as q

# 1) Queue end-to-end
q.init()
tid = q.add_task("verification", "Testtask", 5.0)
q.complete(tid, "OK")
t = q.get_task(tid)
assert t["status"] == "done" and t["result"] == "OK", "queue flow broken"
print("queue OK:", tid)

# 2) MCP-Handshake + Tool-Aufruf
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

HERE = os.path.dirname(os.path.abspath(__file__))


async def main():
    params = StdioServerParameters(command=sys.executable, args=["server.py"], cwd=HERE)
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            tools = await session.list_tools()
            print("tools:", [t.name for t in tools.tools])
            res = await session.call_tool(
                "request_human_task",
                {"task_type": "verification", "description": "Smoke-Test", "max_price_usd": 1.0},
            )
            text = res.content[0].text if res.content else str(res)
            print("call result:", text)


asyncio.run(main())
