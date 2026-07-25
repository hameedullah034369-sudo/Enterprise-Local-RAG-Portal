import requests
import json
from typing import Generator

class RAGEngine:
    def __init__(self, model_name: str = "llama3.2:1b", api_url: str = "http://localhost:11434/api/chat"):
        self.model_name = model_name
        self.api_url = api_url

    def generate_stream_response(self, user_query: str, history: list, context: str = "") -> Generator[str, None, None]:
        """Formats the context-aware payload and streams tokens from Ollama."""
        messages = []
        
        if context:
            system_prompt = (
                "You are an expert AI assistant. Your job is to answer the user's question clearly "
                "using the provided document passage below.\n\n"
                "IMPORTANT FORMATTING RULES:\n"
                "1. Always write in clean, well-formatted English with correct spaces between words.\n"
                "2. Do NOT copy raw messy text with missing spaces.\n"
                "3. Rephrase the information clearly using bullet points and short paragraphs where appropriate.\n\n"
                f"=== DOCUMENT CONTEXT ===\n{context}\n========================="
            )
            messages.append({"role": "system", "content": system_prompt})

        # Append chat history
        messages.extend(history)

        payload = {
            "model": self.model_name,
            "messages": messages,
            "stream": True,
            "options": {
                "num_ctx": 4096
            }
        }

        try:
            response = requests.post(self.api_url, json=payload, stream=True)
            response.raise_for_status()

            for line in response.iter_lines():
                if line:
                    decoded_line = json.loads(line.decode('utf-8'))
                    token = decoded_line.get("message", {}).get("content", "")
                    yield token

        except requests.exceptions.RequestException as e:
            yield f"🚨 **Engine Connection Error:** {str(e)}"