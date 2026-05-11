# routers/ai.py

import os
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from dotenv import load_dotenv

from google import genai
from google.genai import types

from dependencies import get_current_user

# Load .env file
load_dotenv()

router = APIRouter(
    prefix="/ai",
    tags=["AI"]
)

# Get Gemini API Key
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    raise RuntimeError("GEMINI_API_KEY is not set in .env")

# Create Gemini client
client = genai.Client(api_key=GEMINI_API_KEY)

# Model configuration
MODEL_NAME = "gemini-2.5-flash"

GENERATION_CONFIG = types.GenerateContentConfig(
    temperature=0.7,
    max_output_tokens=512,
)

# System prompt
SYSTEM_CONTEXT = """
You are a helpful programming assistant for college students learning
Python full stack development.
and about cricket players also.
and also u can generate an image 

Explain concepts clearly and simply.
Use beginner-friendly examples.
Keep answers short and easy to understand.
"""

# Request schema
class AskRequest(BaseModel):
    question: str = Field(
        min_length=1,
        max_length=1000
    )

# Response schema
class AskResponse(BaseModel):
    answer: str


# Protected AI route
@router.post("/ask", response_model=AskResponse)
def ask_ai(
    request: AskRequest,
    current_user=Depends(get_current_user)
):

    full_prompt = f"""
{SYSTEM_CONTEXT}

Student Question:
{request.question}
"""

    try:
        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=full_prompt,
            config=GENERATION_CONFIG,
        )

        return AskResponse(
            answer=response.text
        )

    except Exception as e:
        print("Gemini Error:", e)

        raise HTTPException(
            status_code=500,
            detail="AI service error"
        )