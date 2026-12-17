
import asyncio
import traceback

from app.agents.crm_agent import run_crm_agent


async def main():
    print("\n========== SMARTCRM AI AGENT TEST ==========")

    question = "Show me the first five leads from my Zoho CRM."

    print("\nUser question:", question)

    try:
        response = await run_crm_agent(question)

        print("\n========== AGENT RESPONSE ==========")
        print(response)

        print("\n========== TEST COMPLETED ==========")

    except Exception as error:
        print("\n========== FULL ERROR TRACEBACK ==========")
        print("Error type:", type(error).__name__)
        print("Error message:", str(error))
        traceback.print_exc()


if __name__ == "__main__":
    asyncio.run(main())
