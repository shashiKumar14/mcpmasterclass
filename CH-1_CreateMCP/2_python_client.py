import os
from mcp.client.stdio import stdio_client
from mcp import ClientSession,StdioServerParameters,Client 
import asyncio
    
mcp_server_script = os.path.join(os.path.dirname(__file__), "1_first_mcpserver_stdio.py")
print(f"Starting MCP server from script: {mcp_server_script}")


server_params = StdioServerParameters(
    command="python",
    args=[str(mcp_server_script)],
    env={}
)

async def main():
    async with stdio_client(server_params) as (reader, write):
        async with ClientSession(reader, write) as session:
            await session.initialize()
            tools = await session.list_tools()
            print(f"Available tools: {tools}")

            result = await session.call_tool("process",arguments={"path": "path/to/data"})
            print(f"Fetch Result: {result}")
            # client = Client(session)
            # # Call the fetch tool
            # fetch_result = await client.call_tool("fetch")
            # print(f"Fetch Result: {fetch_result}")

            # # Call the process tool
            # process_result = await client.call_tool("process")
            # print(f"Process Result: {process_result}")       

if __name__ == "__main__":
    asyncio.run(main())