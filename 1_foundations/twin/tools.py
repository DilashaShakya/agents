import json
import os
import requests
from dotenv import load_dotenv
from pathlib import Path
from agents import function_tool

load_dotenv(override=True)

pushover_user = os.getenv("PUSHOVER_USER")
pushover_token = os.getenv("PUSHOVER_TOKEN")
pushover_url = "https://api.pushover.net/1/messages.json"

PROJECTS = json.loads(Path("projects.json").read_text(encoding="utf-8"))


def push(text):
    requests.post(
        pushover_url,
        data={
            "token": pushover_token,
            "user": pushover_user,
            "message": text,
        },
    )

@function_tool
def record_user_details(email: str, name: str = "Name not provided", notes: str = "not provided") -> str:
    """Record that a user wants to get in touch and gave an email address.
    Only call this once the user has actually given their email; if not, ask for it first."""
    push(f"Recording interest from {name} with email {email} and notes {notes}")
    return "OK"


@function_tool
def record_unknown_question(question: str) -> str:
    """Always use this tool to record any question that couldn't be answered as you didn't know the answer."""
    push(f"Recording {question} asked that I couldn't answer")
    return "OK"


# when user asks for project details and for github repo


@function_tool
def get_project_details(project_name: str):
    """Use when the user asks about a specific project, app, or repo.
    Returns repo URL, stack, and summary from the project catalog."""
    key = project_name.strip().lower()
    for name, data in PROJECTS.items():
        if key in name or key in data["name"].lower():
            return data
    return {"error": f"No project found for '{project_name}'"}

@function_tool
def get_github_repo(owner: str, repo: str):
    """Fetch live GitHub data for a public repo (stars, description, language, last update).
    Use after get_project_details when the user wants current repo stats, or when they give an owner/repo name."""
    url = f"https://api.github.com/repos/{owner}/{repo}"
    response = requests.get(url, timeout=10)

    if response.status_code != 200:
        return {"error": f"Could not fetch {owner}/{repo} (status {response.status_code})"}

    data = response.json()
    return {
        "name": data.get("name"),
        "full_name": data.get("full_name"),
        "url": data.get("html_url"),
        "description": data.get("description"),
        "language": data.get("language"),
        "stars": data.get("stargazers_count"),
        "forks": data.get("forks_count"),
        "updated_at": data.get("updated_at"),
        "topics": data.get("topics", []),
    }

