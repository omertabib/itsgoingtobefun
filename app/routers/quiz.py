import asyncio
import random
import uuid

from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import JSONResponse

from ..config import CTF_FLAG, PROGRESS_GOAL
from ..data.questions import get_question_by_id, QUESTIONS
from ..dependencies import get_session
from ..schemas.quiz import (
    AnswerPayload,
    HintResponse,
    QuestionResponse,
    SessionStatusResponse,
    StartResponse,
)
from ..session import SessionState, sessions

router = APIRouter(prefix="/api")


@router.post("/start", response_model=StartResponse)
async def start() -> StartResponse:
    """Create a fresh session and return its key."""
    key = str(uuid.uuid4())
    sessions[key] = SessionState()
    return StartResponse(session_key=key)


@router.get("/session/status", response_model=SessionStatusResponse)
async def session_status(
    session: SessionState = Depends(get_session),
) -> SessionStatusResponse:
    """
    Return current progress and active question ID.
    Used by TanStack Router loaders to rehydrate UI state after a page refresh.
    """
    return SessionStatusResponse(
        progress=session.progress,
        current_question_id=session.current_question_id,
    )


@router.get("/question", response_model=QuestionResponse)
async def get_question(
    session: SessionState = Depends(get_session),
) -> QuestionResponse:
    """
    Return the next (or current) question for this session.

    Intentional side-effects for frontend training:
    - 1 s artificial delay  → exercises TanStack Query loading states.
    - 10% random 500 error  → forces the frontend to implement retry logic.
    """
    await asyncio.sleep(1)

    if random.random() < 0.1:
        raise HTTPException(status_code=500, detail="Simulated server error — please retry")

    # Resume the active question so a page refresh lands back on the same question
    if session.current_question_id is not None:
        question = get_question_by_id(session.current_question_id)
        return QuestionResponse(id=question.id, question_text=question.question_text)

    available = [q for q in QUESTIONS if q.id not in session.asked_question_ids]
    if not available:
        raise HTTPException(status_code=404, detail="No more questions available")

    question = random.choice(available)
    session.current_question_id = question.id
    return QuestionResponse(id=question.id, question_text=question.question_text)


@router.post("/hint", response_model=HintResponse)
async def get_hint(
    session: SessionState = Depends(get_session),
) -> HintResponse:
    """
    Reveal the hint for the active question at the cost of -1 progress.
    Forces the frontend to use a Mutation and invalidate the session status query cache.
    """
    if session.current_question_id is None:
        raise HTTPException(status_code=400, detail="No active question to get a hint for")

    question = get_question_by_id(session.current_question_id)
    session.progress = max(0, session.progress - 1)
    return HintResponse(hint=question.hint, progress=session.progress)


@router.post("/answer")
async def answer(
    payload: AnswerPayload,
    session: SessionState = Depends(get_session),
):
    """
    Validate the submitted answer AND the declared field_type.
    Both must be correct to advance progress.
    Answers are compared case-insensitively after stripping whitespace.
    """
    question = get_question_by_id(payload.question_id)
    if question is None:
        raise HTTPException(status_code=400, detail="Invalid question ID")

    answer_ok = payload.answer.strip().lower() == question.correct_answer.strip().lower()
    type_ok = payload.field_type.strip().lower() == question.expected_field_type.lower()

    if not answer_ok:
        return JSONResponse(
            status_code=400,
            content={"status": "error", "message": "Wrong answer."},
        )

    if not type_ok:
        return JSONResponse(
            status_code=400,
            content={"status": "error", "message": "Correct answer, but wrong field type used!"},
        )

    # Both correct — advance state and clear the active question slot
    session.progress += 1
    session.asked_question_ids.add(payload.question_id)
    session.current_question_id = None

    if session.progress >= PROGRESS_GOAL:
        return {"status": "success", "flag": CTF_FLAG, "message": "CTF Completed"}

    return {"status": "success", "progress": session.progress}
