# AGENTS.md

## Project summary

This repository contains a Gradio app for the Build Small Hackathon.

The app is hosted as a Hugging Face Space:

build-small-hackathon/deepzrj-thousand-token-wood

The goal is to build a small, clear, working demo for the Thousand Token Wood track.

## Main files

- `app.py` is the main Gradio application.
- `requirements.txt` contains Python dependencies.
- `README.md` should explain the project, demo, setup, and submission links.
- `docs/build-log.md` should record meaningful development progress.

## How to run

Install dependencies:

pip install -r requirements.txt

Run the app:

python app.py

Basic syntax check:

python -m py_compile app.py

## Coding rules for Codex

- Keep the app beginner-friendly and easy to understand.
- Make small changes in each task.
- Do not rewrite the whole project unless asked.
- Do not add API keys, access tokens, passwords, or secrets to the repo.
- Do not commit `.env` files.
- Keep the app suitable for Hugging Face Spaces.
- Prefer simple Gradio components before complex frontend code.
- If adding a model, document the exact model name and parameter count.
- For the hackathon, respect the small-model limit.
- Update the build log when making a meaningful feature change.

## Review checklist

Before suggesting a commit, check:

- `app.py` still launches.
- `requirements.txt` includes any new dependency.
- No secrets are present.
- The change is visible in the Gradio UI when relevant.
- The commit message is specific and readable.

## Commit style

Use clear commit messages, for example:

- Add starter Gradio app
- Add Python dependencies
- Add Codex project instructions
- Improve project idea form
- Add build log section
- Document local setup

Avoid vague messages like:

- update
- fix
- final
- changes