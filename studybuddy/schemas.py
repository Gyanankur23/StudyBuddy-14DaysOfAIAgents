"""Pydantic v2 schemas for structured LLM outputs."""

from pydantic import BaseModel, Field, field_validator


class Flashcard(BaseModel):
    front: str = Field(description="The question or prompt on the front of the card.")
    back: str = Field(description="The answer or explanation on the back.")


class FlashcardSet(BaseModel):
    topic: str
    cards: list[Flashcard]


class QuizQuestion(BaseModel):
    question: str
    options: list[str] = Field(min_length=4, max_length=4)
    correct_index: int = Field(ge=0, le=3)

    @field_validator("options")
    @classmethod
    def _strip_options(cls, v: list[str]) -> list[str]:
        return [o.strip() for o in v]


class QuizSet(BaseModel):
    topic: str
    questions: list[QuizQuestion]
