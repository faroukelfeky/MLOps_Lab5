# MLOps Lab 5 — Local AI Coding Assistant

A local coding assistant using Gradio, FastAPI and the Ollama REST API. The chosen coding model is `qwen2.5-coder:1.5b-instruct`. No cloud API or API key is required. The model is downloaded once through Ollama, and inference is performed locally. The app displays generated code without executing it.

## Setup (Windows PowerShell)

Install Python 3.11 and Ollama from https://ollama.com/download. Open a terminal in this project folder.

```powershell
ollama --version
ollama pull qwen2.5-coder:1.5b-instruct
ollama list
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Keep the Ollama desktop app running. If it is not running, start it with `ollama serve` in a separate terminal. Do not start a second server if port 11434 is already in use by Ollama.

## Test the model and launch the GUI

```powershell
.\.venv\Scripts\python.exe test.py
.\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

Open http://127.0.0.1:8000. Enter `Write a Python function that checks whether a number is prime.` and select **Generate Code**. Review the generated function. Take a screenshot showing the prompt and the real generated response, save it as `screenshot.png` in the project folder, and upload it with the project.

For macOS/Linux use `python3 -m venv .venv` and replace `.\.venv\Scripts\python.exe` with `./.venv/bin/python` in the commands above.

## Optional offline tests

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

These tests check prompt validation, request routing, error handling, and the GUI route using simulated API responses. They do not prove that the local model has generated a real answer.

## Submission

Create a public GitHub repository named `mlops-lab-5` and upload the project files and your actual `screenshot.png`. Do not upload the virtual environment or model weights. Submit the public repository URL, `app/main.py`, and the screenshot. The model name is recorded in this README and the application.
