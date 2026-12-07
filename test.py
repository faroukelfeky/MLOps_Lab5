"""Live smoke test for the Ollama API; run after pulling the model."""
import requests

MODEL_NAME = "qwen2.5-coder:1.5b-instruct"


def main():
    response = requests.post(
        "http://127.0.0.1:11434/api/generate",
        json={"model": MODEL_NAME,
              "prompt": "Write a Python function that checks whether a number is prime.",
              "stream": False,
              "options": {"temperature": 0.1, "num_predict": 512}},
        timeout=300,
    )
    response.raise_for_status()
    result = response.json()
    print(result)
    print("\nGenerated text:", result.get("response"))
    print("Model:", result.get("model"))
    print("Finished:", result.get("done"))
    print("Total duration (seconds):", (result.get("total_duration") or 0) / 1e9)
    print("Input tokens:", result.get("prompt_eval_count"))
    print("Output tokens:", result.get("eval_count"))
    assert result.get("done") and result.get("response", "").strip(), "No completed generation"


if __name__ == "__main__":
    main()
