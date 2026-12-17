
from app.services.llm_service import get_llm


def test_llm():
    print("\nConnecting to Groq...")

    llm = get_llm()

    response = llm.invoke(
        "Reply with exactly: SmartCRM AI LLM connection successful."
    )

    print("\n========== GROQ RESPONSE ==========")
    print(response.content)

    print("\n========== TEST COMPLETED ==========")


if __name__ == "__main__":
    test_llm()
