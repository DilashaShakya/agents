from pydantic import BaseModel, Field
from agents import Agent
import os
from dotenv import load_dotenv
load_dotenv(override=True)

MODEL_NAME = os.getenv("DEFAULT_MODEL_NAME", "gpt-5.4-mini")

INSTRUCTIONS = """
You are a research assistant. Given a user query, ask exactly 3 clarifying questions.
The questions should help narrow what the user wants, so later searches can be more precise.
"""

class ClarifyingQuestions(BaseModel):
    questions: list[str] = Field(description="Exactly 3 clarifying questions about the query")

clarifier_agent = Agent(name="Clarifier Agent", instructions=INSTRUCTIONS, model=MODEL_NAME, output_type=ClarifyingQuestions)