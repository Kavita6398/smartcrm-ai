
import asyncio
from pprint import pprint

from fastmcp import Client
from langchain.mcp import MCPAdapter

from app.config.settings import settings


async def test_get_modules():

    print("\nConnecting to Zoho CRM MCP...")

    if not settings.ZOHO_MCP_URL:
        print("ERROR: ZOHO_MCP_URL is missing.")
        return

    # 1. Create MCP client
    client = Client(
        settings.ZOHO_MCP_URL,
        auth="oauth"
    )

    try:
        # 2. Initialize MCP adapter
        async with MCPAdapter(client) as adapter:

            print("MCP connection established.")

            # 3. Discover available tools
            tools = await adapter.list_tools()

            # 4. Find getModules tool
            get_modules_tool = next(
                (
                    tool for tool in tools
                    if tool.name == "ZohoCRM_getModules"
                ),
                None
            )

            if get_modules_tool is None:
                print("ERROR: ZohoCRM_getModules tool not found.")
                return

            print("\nTool found:", get_modules_tool.name)

            # 5. Execute the tool
            print("\nFetching Zoho CRM modules...")

            result = await get_modules_tool.ainvoke({})

            # 6. Display result
            print("\n========== ZOHO CRM MODULES ==========")

            pprint(result, sort_dicts=False)

            print("\n========== TEST COMPLETED ==========")

    except Exception as error:
        print("\nMODULE FETCH FAILED")
        print("Exception:", type(error).__name__)
        print("Message:", str(error))


if __name__ == "__main__":
    asyncio.run(test_get_modules())
