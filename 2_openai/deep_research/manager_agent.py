from pydantic import BaseModel, Field
from agents import Agent
import os
from dotenv import load_dotenv
load_dotenv(override=True)
from planner_agent import planner_agent
from search_agent import search_agent
from writer_agent import writer_agent
from email_agent import email_agent

MODEL_NAME= os.getenv("DEFAULT_MODEL_NAME", "gpt-5.4-mini")

INSTRUCTIONS = """
You are a research manager. You receive a user query and the user's answers to clarifying questions.

Follow these steps:
1. Use the planner_agent tool to plan the web searches. Pass in the query and the clarifying answers.
2. Use the search_agent tool once for each search term from the plan.
3. Use the writer_agent tool to write the report from the query and the search results.
4. Hand off to the Email Agent to send the report.

Do not skip steps. Do not write the report yourself. Do not send the email yourself.
"""

planner_tool = planner_agent.as_tool(
    tool_name = "planner_agent",
    tool_description=" Plan the web searches to answer the query, using the clarifying answers."
)

search_tool = search_agent.as_tool(
    tool_name="search_agent",
    tool_description="Search the web for one search term and return a short summary."
)

writer_tool = writer_agent.as_tool(
    tool_name="writer_agent",
    tool_description="Write a detailed markdown report from the original query and the search results."
)

handoffs = [email_agent]
tools = [planner_tool, search_tool, writer_tool]

manager_agent = Agent(
    name="Research Manager",
    instructions=INSTRUCTIONS,
    tools=tools,
    handoffs=handoffs,
    model=MODEL_NAME
)