from fastmcp import FastMCP
# from mcp.server.fastmcp import FastMCP
mcp = FastMCP("MyMCPServer")

@mcp.tool()
async def fetch_http():
    """Use this tool to fetch data from the Source"""
    return {"data": "Hello, MCP!"}

@mcp.tool()
async def process_http(path: str):
    """Use this function to process the data fetched from the Source"""
    return {"processed_data": f"Hello, MCP! The data from {path} has been processed."}



if  __name__ == "__main__":
    mcp.run(transport= "streamable-http",host="localhost", port=8050)