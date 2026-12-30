"""Optional local Ollama helper. Only send simulated data. Never executes tools."""
import json
import os
from urllib.request import Request, urlopen
from urllib.error import URLError

BASE = "http://127.0.0.1:11434/api/"
CHAT = os.getenv("LAB_CHAT_MODEL", "qwen3:1.7b")
EMBED = os.getenv("LAB_EMBED_MODEL", "embeddinggemma")


def post(endpoint, payload):
    if endpoint not in ("chat", "embed"):
        raise ValueError("Unknown endpoint")
    request = Request(BASE + endpoint, data=json.dumps(payload).encode(),
                      headers={"Content-Type": "application/json"})
    try:
        with urlopen(request, timeout=45) as resp:
            return json.load(resp)
    except (URLError, TimeoutError, ValueError) as exc:
        raise RuntimeError("Model unavailable or invalid JSON. Check local service and model.") from exc


def embed(texts):
    return post("embed", {"model": EMBED, "input": texts})["embeddings"]


def chat(messages, *, schema=None, tools=None):
    args = {"model": CHAT, "messages": messages, "stream": False, "think": False,
            "options": {"temperature": 0, "num_predict": 300}}
    if schema is not None:
        args["format"] = schema
    if tools is not None:
        args["tools"] = tools
    return post("chat", args)


if __name__ == "__main__":
    # Read the returned JSON, then add your own validations before using it.
    response = chat([{"role": "user", "content": "只用一句中文说明什么是退款。"}])
    print(response["message"]["content"])
    print("input/output tokens", response.get("prompt_eval_count"), response.get("eval_count"))
