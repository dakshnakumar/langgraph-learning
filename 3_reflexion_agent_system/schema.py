from pydantic import BaseModel, Field
from typing import List

class Reflection(BaseModel):
    missing: str = Field(description="Critique of what is missing.")
    superfluous: str = Field(description="Critique of what is superfluous.")

class AnswerQuestion(BaseModel):
    """Answer the question.."""

    answer: str = Field(
        description="~250 word detailed answer to the question" )
    search_queries: List[str] = Field(
        description="1-3 search queries for researching improvments to address the critique of your current answer" 
    )
    reflection: Reflection = Field(description="your reflection on the initial answer")

class ReviseAnswer(AnswerQuestion):
    """Revise the previous answer based on the critique and new information."""
    references: List[str] = Field(
        description="List of URLs used as references in the revised answer"
    )