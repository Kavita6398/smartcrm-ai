
import asyncio

from app.config.settings import settings
from app.services.mcp_client import discover_zoho_tools


async def main():
    print("Checking Zoho MCP configuration...")

    if not settings.ZOHO_MCP_URL:
        print("ERROR: Zoho MCP URL is missing.")
        return

    print("Zoho MCP URL: Configured")

    try:
        tools = await discover_zoho_tools()

        print("\nMCP CONNECTION SUCCESSFUL")
        print(f"Total tools discovered: {len(tools)}")

    except Exception as error:
        print("\nMCP CONNECTION FAILED")
        print(f"Exception: {type(error).__name__}")
        print(f"Message: {error}")


if __name__ == "__main__":
    asyncio.run(main())
