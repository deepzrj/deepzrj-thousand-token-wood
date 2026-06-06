import gradio as gr
from datetime import datetime

APP_VERSION = "v0.1.0"


def trail_response(builder_name, project_idea):
    builder_name = (builder_name or "").strip() or "builder"
    project_idea = (project_idea or "").strip() or "a small useful AI app"

    return f"""
## Build Small Hackathon Test App

Hello **{builder_name}**.

Your current project idea:

> {project_idea}

### Current status

- Space is live inside `build-small-hackathon`
- Gradio app file is working
- App version: `{APP_VERSION}`
- Last run: `{datetime.now().strftime("%Y-%m-%d %H:%M:%S")}`

### Next Codex task

Ask Codex to make one small improvement, then commit it clearly.
"""


with gr.Blocks(title="DeepZRJ Thousand Token Wood") as demo:
    gr.Markdown(
        """
# DeepZRJ Thousand Token Wood

This is my starter Gradio app for testing the Codex → GitHub → Hugging Face Space workflow.

The goal right now is simple: prove that changes to the code show up in the live Gradio app.
"""
    )

    gr.Markdown(
        """
## Next feature ideas

- puzzle idea generator
- small-model assistant
- demo submission checklist
"""
    )

    builder_name = gr.Textbox(
        label="Your name",
        placeholder="Example: DeepZRJ",
    )

    project_idea = gr.Textbox(
        label="Project idea",
        placeholder="Example: an AI trail guide for small-model builders",
        lines=3,
    )

    button = gr.Button("Run test")
    output = gr.Markdown()

    button.click(
        fn=trail_response,
        inputs=[builder_name, project_idea],
        outputs=output,
    )

    gr.Markdown(
        """
---

## Build log

### v0.1.0

Created the first working Gradio app inside the hackathon Space.
"""
    )


if __name__ == "__main__":
    demo.launch()
