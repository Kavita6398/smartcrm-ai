from langchain_groq import ChatGroq
from app.config.settings import settings


def get_llm():
    if not settings.GROQ_API_KEY:
        raise ValueError("GROQ_API_KEY is missing from .env")

    return ChatGroq(
        model="openai/gpt-oss-120b",
        temperature=0,
        max_tokens=300,
        api_key=settings.GROQ_API_KEY,
    )