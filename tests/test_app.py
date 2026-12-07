"""Offline tests. Mock responses are not evidence of live model generation."""
import unittest
from unittest.mock import patch, Mock
import requests
from fastapi.testclient import TestClient
from app.main import app, generate_text, MODEL_NAME, LOCAL_OLLAMA_ENDPOINT


class AppTests(unittest.TestCase):
    def test_blank_prompt(self):
        self.assertIn("Please enter", generate_text("  "))

    @patch("app.main.requests.post")
    def test_generation(self, post):
        post.return_value.json.return_value = {"response": "def add(a, b):\n    return a + b"}
        self.assertIn("def add", generate_text("Write an add function"))
        self.assertEqual(post.call_args.args[0], LOCAL_OLLAMA_ENDPOINT)
        self.assertEqual(post.call_args.kwargs["json"]["model"], MODEL_NAME)
        self.assertFalse(post.call_args.kwargs["json"]["stream"])

    @patch("app.main.requests.post", side_effect=requests.exceptions.ConnectionError)
    def test_connection_error(self, post):
        self.assertIn("Ollama is not running", generate_text("Write code"))

    @patch("app.main.requests.post", side_effect=requests.exceptions.Timeout)
    def test_timeout(self, post):
        self.assertIn("timed out", generate_text("Write code"))

    @patch("app.main.requests.post")
    def test_missing_model(self, post):
        response = Mock(status_code=404)
        post.return_value.raise_for_status.side_effect = requests.exceptions.HTTPError(response=response)
        self.assertIn("ollama pull", generate_text("Write code"))

    def test_gui_route(self):
        with TestClient(app) as client:
            response = client.get("/")
            self.assertEqual(response.status_code, 200)
            self.assertIn("Local AI Coding Assistant", response.text)


if __name__ == "__main__":
    unittest.main()
