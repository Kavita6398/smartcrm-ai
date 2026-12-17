
import asyncio
from pprint import pprint

from fastmcp import Client
from langchain.mcp import MCPAdapter
from app.config.settings import settings


async def test_coql_query():
    print("\nConnecting to Zoho CRM MCP...")

    if not settings.ZOHO_MCP_URL:
        print("ERROR: ZOHO_MCP_URL is missing.")
        return

    client = Client(settings.ZOHO_MCP_URL, auth="oauth")

    try:
        async with MCPAdapter(client) as adapter:
            print("MCP connection established.")

            tools = await adapter.list_tools()

            coql_tool = next(
                (
                    tool for tool in tools
                    if tool.name == "ZohoCRM_executeCOQLQuery"
                ),
                None
            )

            if coql_tool is None:
                print("ERROR: COQL tool not found.")
                return

            print("\nTool found:", coql_tool.name)

            # Read-only query: retrieve up to five Leads
            coql_query = (
    "select id, Last_Name, First_Name, Company "
    "from Leads "
    "where id is not null "
    "limit 0, 5"
)

            print("\nExecuting COQL query:")
            print(coql_query)

            result = await coql_tool.ainvoke({
                "body": {
                    "select_query": coql_query
                }
            })

            print("\n========== COQL QUERY RESULT ==========")
            pprint(result, sort_dicts=False)

            print("\n========== TEST COMPLETED ==========")

    except Exception as error:
        print("\nCOQL QUERY FAILED")
        print("Exception:", type(error).__name__)
        print("Message:", str(error))


if __name__ == "__main__":
    asyncio.run(test_coql_query())
