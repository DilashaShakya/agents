import os

import gradio as gr
from dotenv import load_dotenv
from research_manager import ResearchManager
from styles import CSS, JS, EXAMPLES, HEADER_HTML, HEAD

load_dotenv(override=True)


async def run(query: str):
    async for status_update in ResearchManager().run(query):
        yield status_update


with gr.Blocks(title="Deep Research") as ui:
    gr.HTML(HEADER_HTML)

    with gr.Row(elem_classes="dr-query-row"):
        query_textbox = gr.Textbox(
            placeholder="What should we investigate?",
            show_label=False,
            container=False,
            autofocus=True,
            elem_id="dr-query",
            scale=5,
            lines=1,
            max_lines=1,
        )
        run_button = gr.Button("Investigate", variant="primary", elem_id="dr-run", scale=0)

    with gr.Column(elem_id="dr-examples-panel") as examples_panel:
        gr.HTML('<div class="dr-examples-label">Try one</div>')
        gr.Examples(examples=EXAMPLES, inputs=query_textbox, elem_id="dr-examples")

    with gr.Column(visible=False) as answers_panel:
        q1 = gr.Textbox(label="Question 1")
        a1 = gr.Textbox(label="Your answer")
        q2 = gr.Textbox(label="Question 2")
        a2 = gr.Textbox(label="Your answer")
        q3 = gr.Textbox(label="Question 3")
        a3 = gr.Textbox(label="Your answer")
        continue_button = gr.Button("Continue research", variant="primary")


    report = gr.Markdown(elem_id="dr-report", visible=False)

    def show_answers(query: str):
        if not (query or "").strip():
            return gr.update(), gr.update()
        return gr.update(visible=False), gr.update(visible=True)

    async def ask_questions(query: str):
        if not (query or "").strip():
            return "", "", ""
        questions = await ResearchManager().clarify(query)
        return questions[0], questions[1], questions[2]

    run_button.click(
        show_answers,
        inputs=query_textbox,
        outputs=[examples_panel, answers_panel],
    ).then(
        ask_questions,
        inputs=query_textbox,
        outputs=[q1, q2, q3],
    )
    query_textbox.submit(
        show_answers,
        inputs=query_textbox,
        outputs=[examples_panel, answers_panel],
    ).then(
        ask_questions,
        inputs=query_textbox,
        outputs=[q1, q2, q3],
    )

    async def continue_research(query: str, answer1: str, answer2: str, answer3: str):
        clarifications = (
            f"Answer 1: {answer1}\n"
            f"Answer 2: {answer2}\n"
            f"Answer 3: {answer3}"
        )
        yield gr.update(visible=True)
        async for status_update in ResearchManager().run(query, clarifications):
            yield status_update
    continue_button.click(
        continue_research,
        inputs=[query_textbox, a1, a2, a3],
        outputs=report,
    )


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 7860))
    ui.launch(
        css=CSS,
        js=JS,
        head=HEAD,
        server_name="0.0.0.0",
        server_port=port,
    )
