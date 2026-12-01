"""
AI Support Triage REST API endpoint (ADR-002, Lab 12).
Author: Сәбитов Азамат (гр. АЖ-47)
"""

from fastapi import APIRouter
from pydantic import BaseModel, Field

from src.services.ai_triage import triage_student_inquiry

router = APIRouter(prefix="/support", tags=["AI Support Triage (ADR-002)"])


class TriageRequest(BaseModel):
    message: str = Field(
        ...,
        min_length=5,
        max_length=1000,
        description="Текст обращения студента на русском или казахском языке",
    )
    use_llm: bool = Field(
        default=True,
        description="Включить вызов живой LLM API с Circuit Breaker (при сбое — автооткат на Rule-Based)",
    )
    lang: str | None = Field(
        default=None,
        description="Предпочитаемый язык ответа ('ru' или 'kz'); если не задан — определяется автоматически",
    )


class TriageResponse(BaseModel):
    category: str
    category_title: str
    redacted_text: str
    pii_redacted_count: int
    suggested_reply: str
    action_url: str
    action_label: str
    needs_human_coordinator: bool
    engine_used: str
    latency_ms: float
    disclaimer: str


@router.post("/triage", response_model=TriageResponse)
def classify_inquiry(payload: TriageRequest):
    """
    Классифицирует обращение студента по 5 категориям с обязательной очисткой ПДн
    (Закон РК № 94-V), вызовом LLM API и автооткатом на Rule-Based классификатор (ADR-002).
    """
    return triage_student_inquiry(payload.message, use_llm=payload.use_llm, lang=payload.lang)
