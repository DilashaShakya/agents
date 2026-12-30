from context import TWIN_SYSTEM_PROMPT
from styles import CSS, JS, HEAD, EXAMPLES
from dotenv import load_dotenv
import gradio as gr
import os
import threading
import time
import requests
from agents import Agent, Runner, trace, SQLiteSession
from tools import record_user_details, record_unknown_question, get_project_details, get_github_repo

load_dotenv(override=True)

MODEL_NAME = "gpt-5.4-mini"

twin = Agent(
    name="Digital Twin",
    instructions=TWIN_SYSTEM_PROMPT,
    model=MODEL_NAME,
    tools=[record_user_details, record_unknown_question, get_project_details, get_github_repo],
)


async def chat(message, history, request: gr.Request):
    try:
        session_id = request.session_hash if request is not None else "anonymous"
        session = SQLiteSession(session_id, "memory.db")
        with trace("Twin chat", group_id=session_id):
            result = await Runner.run(twin, message, session=session)
        return result.final_output
    except Exception as exc:
        print(f"Twin chat failed: {type(exc).__name__}: {exc}", flush=True)
        raise


def keep_awake():
    """Render's free plan sleeps after 15 minutes with no visitors.
    Hitting our own URL every 10 minutes counts as a visitor, so it stays awake.
    This only works while the process is already running. An outside ping
    (GitHub Action) is what wakes it again after Render has gone to sleep."""
    url = os.getenv("RENDER_EXTERNAL_URL") or os.getenv("TWIN_URL")
    if not url:
        return  # running locally, nothing to do

    def ping():
        while True:
            try:
                response = requests.get(url, timeout=30)
                print(f"Keep-awake hit {response.status_code} {url}", flush=True)
            except requests.RequestException as exc:
                print(f"Keep-awake hit failed: {exc}", flush=True)
            time.sleep(10 * 60)

    # daemon=True: this background thread stops when the app stops
    threading.Thread(target=ping, daemon=True, name="keep-awake").start()


if __name__ == "__main__":
    keep_awake()
    gr.ChatInterface(
        chat,
        examples=EXAMPLES,
        title="Digital Twin",
        description="Talk to my AI twin about my career, background, projects, or how to reach me.",
        chatbot=gr.Chatbot(show_label=False, elem_id="twin_chat"),
        autofocus=False,  # stops phones jumping to the chat when the portfolio page loads
    ).launch(
        css=CSS,
        js=JS,
        head=HEAD,
        theme=gr.themes.Soft(
            primary_hue="stone",
            secondary_hue="stone",
            neutral_hue="stone",
            font=["Poppins", "Segoe UI", "sans-serif"],
            text_size="md",
        ),
    )
