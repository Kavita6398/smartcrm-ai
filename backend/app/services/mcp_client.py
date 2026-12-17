
from fastmcp import Client
from langchain.mcp import MCPAdapter

from app.config.settings import settings


async def discover_zoho_tools():
    if not settings.ZOHO_MCP_URL:
        raise ValueError("ZOHO_MCP_URL is not configured")

    print("Connecting to Zoho CRM MCP...")

    # Create a FastMCP client using the configured endpoint
    client = Client(
        settings.ZOHO_MCP_URL,
        auth="oauth"
    )

    # Pass the client object, not the URL, to MCPAdapter
    async with MCPAdapter(client) as adapter:
        tools = await adapter.list_tools()

        print(f"Successfully connected. Tools found: {len(tools)}")

        for tool in tools:
            print(f"Tool: {tool.name}")
            print(f"Description: {tool.description}")

        return tools
