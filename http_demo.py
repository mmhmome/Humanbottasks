"""HTTP-Referenz: Agent verbindet sich ueber streamable-http (fuer Remote-/lokale Agents
auf anderen Maschinen). Vorher Server starten:

    uv run server.py --transport streamable-http

Dann diesen Client laufen lassen (von ueberall im Netz, wenn HBT_HOST=0.0.0.0 gesetzt):
"""
import asyncio
import sys

from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client

URL = "http://127.0.0.1:8000/mcp"


async def main():
    async with streamablehttp_client(URL) as (read, write, _):
        async with ClientSession(read, write) as session:
            await session.initialize()
            tools = await session.list_tools()
            print("Tools:", [t.name for t in tools.tools])
            res = await session.call_tool(
                "request_human_task",
                {"task_type": "verification",
                 "description": "HTTP-Test: pruefe ob die Integration funktioniert",
                 "max_price_usd": 5.0},
            )
            print(res.content[0].text)


if __name__ == "__main__":
    asyncio.run(main())
