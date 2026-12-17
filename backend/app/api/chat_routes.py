
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.agents.crm_agent import run_crm_agent


router = APIRouter(
    prefix="/chat",
    tags=["SmartCRM AI Chat"]
)


class ChatRequest(BaseModel):
    message: str = Field(
        ...,
        min_length=1,
        description="Ask a question about your Zoho CRM data"
    )


class ChatResponse(BaseModel):
    answer: str


@router.post("/", response_model=ChatResponse)
async def chat_with_crm(request: ChatRequest):

    try:
        answer = await run_crm_agent(request.message)

        return ChatResponse(
            answer=answer
        )

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="An error occurred while processing your CRM request."
        )
