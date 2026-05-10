from pydantic import BaseModel
from typing import Optional


# --- Request payloads ---

class AnswerPayload(BaseModel):
    question_id: int
    answer: str
    field_type: str  # client's declared input type, validated server-side


# --- Response models ---

class StartResponse(BaseModel):
    session_key: str


class SessionStatusResponse(BaseModel):
    progress: int
    total: int = 6
    current_question_id: Optional[int] = None


class QuestionResponse(BaseModel):
    id: int
    question_text: str


class HintResponse(BaseModel):
    hint: str
    progress: int  # progress after the -1 penalty so the client can update immediately
