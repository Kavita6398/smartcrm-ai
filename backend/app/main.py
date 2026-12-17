
from fastapi import FastAPI

from app.api.chat_routes import router as chat_router


app = FastAPI(
    title="SmartCRM AI",
    description="AI-powered Zoho CRM Assistant",
    version="1.0.0"
)


@app.get("/")
async def root():
    return {
        "message": "Welcome to SmartCRM AI",
        "status": "running"
    }


@app.get("/health")
async def health_check():
    return {
        "status": "healthy"
    }


# Register Chat API
app.include_router(chat_router)
