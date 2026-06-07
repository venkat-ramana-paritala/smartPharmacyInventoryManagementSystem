import requests

import os

OLLAMA_BASE = os.getenv("OLLAMA_HOST", "http://localhost:11434")
OLLAMA_URL = OLLAMA_BASE + "/api/generate"
MODEL = os.getenv("OLLAMA_MODEL", "phi3")

def chat_with_ollama(prompt: str) -> str:
    try:
        response = requests.post(
            OLLAMA_URL,
            json={
                "model": MODEL,
                "prompt": prompt,
                "stream": False
            },
            timeout=60   # VERY IMPORTANT
        )

        # 404 = model not pulled yet
        if response.status_code == 404:
            return (
                f"⚠️ AI model '{MODEL}' is not installed in Ollama. "
                f"Please run: ollama pull {MODEL}"
            )

        response.raise_for_status()
        return response.json().get("response", "").strip()

    except requests.exceptions.ConnectionError:
        return "⚠️ Cannot connect to Ollama. Make sure Ollama is running (ollama serve)."

    except requests.exceptions.Timeout:
        return "⚠️ AI is still loading. Try again in a few seconds."

    except Exception as e:
        return f"⚠️ AI error: {str(e)}"
