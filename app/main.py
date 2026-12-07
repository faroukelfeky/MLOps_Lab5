import os

os.environ.setdefault("GRADIO_ANALYTICS_ENABLED", "False")

import gradio as gr
import requests
from fastapi import FastAPI

MODEL_NAME = "qwen2.5-coder:1.5b-instruct"
LOCAL_OLLAMA_ENDPOINT = "http://127.0.0.1:11434/api/generate"


def generate_text(prompt: str) -> str:
    """Send a programming prompt to the local Ollama model."""
    if not prompt or not prompt.strip():
        return "Please enter a programming prompt."

    payload = {
        "model": MODEL_NAME,
        "system": "You are a coding assistant. Generate correct, readable code. "
                  "When asked for a function, provide the complete function.",
        "prompt": prompt.strip(),
        "stream": False,
        "options": {"temperature": 0.1, "num_ctx": 4096, "num_predict": 512},
    }

    try:
        response = requests.post(LOCAL_OLLAMA_ENDPOINT, json=payload, timeout=300)
        response.raise_for_status()
        result = response.json()
        return result.get("response", "").strip() or "The model returned no text."
    except requests.exceptions.ConnectionError:
        return "Error: Ollama is not running. Open Ollama and try again."
    except requests.exceptions.Timeout:
        return "Error: Generation timed out. Try a shorter prompt."
    except requests.exceptions.HTTPError as error:
        if error.response is not None and error.response.status_code == 404:
            return f"Error: Model not found. Run: ollama pull {MODEL_NAME}"
        return f"Ollama HTTP error: {error}"
    except (requests.exceptions.RequestException, ValueError) as error:
        return f"Error: {error}"


gui = gr.Interface(
    fn=generate_text,
    inputs=gr.Textbox(
        lines=4,
        label="Programming Prompt",
        placeholder="Write a Python function that checks whether a number is prime.",
    ),
    outputs=gr.Textbox(lines=14, label="Generated Code"),
    title="Local AI Coding Assistant",
    description=f"Model: {MODEL_NAME} | Powered by Ollama, FastAPI and Gradio. Runs locally.",
    examples=[
        ["Write a Python function that checks whether a number is prime."],
        ["Write a Python function that calculates the factorial of a number."],
        ["Write a Python function that reverses a string."],
    ],
    cache_examples=False,
    submit_btn="Generate Code",
    analytics_enabled=False,
)

app = FastAPI(title="Local AI Coding Assistant")
app = gr.mount_gradio_app(app, gui, path="/")
