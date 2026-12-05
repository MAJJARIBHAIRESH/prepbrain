"""Optional answer generation with a local Ollama model.

Ollama must be running (it starts automatically after install; check http://localhost:11434).
Pull a model once in cmd:  ollama pull llama3.2
Change the model with the OLLAMA_MODEL environment variable if you prefer another.
Uses only the Python standard library, so no extra package is needed.
"""
import json
import os
import urllib.error
import urllib.request

OLLAMA_URL = os.environ.get("OLLAMA_URL", "http://localhost:11434")
MODEL = os.environ.get("OLLAMA_MODEL", "llama3.2")

SYSTEM = (
    "You answer interview-prep questions using ONLY the numbered source excerpts provided. "
    "Cite the excerpts you use like [1] or [2]. "
    "If the excerpts do not contain the answer, reply exactly: Not in your notes. "
    "Do not use outside knowledge."
)


class OllamaError(RuntimeError):
    pass


def generate_answer(question, hits):
    """hits: list of rag.Hit. Returns the model's answer text."""
    excerpts = "\n\n".join(
        f"[{i}] ({h.chunk.meta.get('file', '')} - {h.chunk.title})\n{h.chunk.text}"
        for i, h in enumerate(hits, 1)
    )
    payload = {
        "model": MODEL,
        "stream": False,
        "options": {"temperature": 0},
        "messages": [
            {"role": "system", "content": SYSTEM},
            {"role": "user", "content": f"Excerpts:\n{excerpts}\n\nQuestion: {question}"},
        ],
    }
    req = urllib.request.Request(
        f"{OLLAMA_URL}/api/chat",
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(req, timeout=120) as resp:
            data = json.loads(resp.read().decode("utf-8"))
    except urllib.error.URLError as e:
        raise OllamaError(
            f"Could not reach Ollama at {OLLAMA_URL} ({e.reason}). "
            f"Start Ollama and run: ollama pull {MODEL}"
        ) from e
    return data["message"]["content"].strip()


if __name__ == "__main__":
    # Shows the configured model and URL. To test generation, run the app.
    print(f"Model: {MODEL} at {OLLAMA_URL}")
