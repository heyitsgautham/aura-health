"""
Small helper to call Ollama's local HTTP API. If you have an Ollama Python package, replace with that.
"""
import requests
import os

OLLAMA_URL = os.getenv('OLLAMA_URL', 'http://localhost:11434')

class OllamaError(Exception):
    pass

def is_ollama_running():
    try:
        r = requests.get(f"{OLLAMA_URL}/api/tags")
        return r.status_code == 200
    except Exception:
        return False

def generate_with_model(model: str, prompt: str, max_tokens=512, temperature=0.0):
    url = f"{OLLAMA_URL}/api/generate"
    payload = {"model": model, "prompt": prompt, "stream": False}
    r = requests.post(url, json=payload, timeout=60)
    if r.status_code != 200:
        raise OllamaError(f"Ollama request failed: {r.status_code} {r.text}")
    return r.json().get('response', '')


def embed_with_ollama(texts: list, model: str = 'embeddings'):
    # Ollama embedding path may differ; this is a placeholder. If not available, use HF.
    raise NotImplementedError("Use HuggingFace embeddings or implement Ollama embeddings if available.")