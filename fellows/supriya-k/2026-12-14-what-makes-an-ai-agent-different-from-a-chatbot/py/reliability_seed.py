"""ask() at Ollama's default sampling with a fixed seed (shared by the reliability scripts)."""
from llm import post
def make(seed):
    def ask(msgs, tools=None):
        body = {"model": "llama3.2", "messages": msgs, "stream": False, "options": {"seed": seed}}
        if tools: body["tools"] = tools
        return post(body)["message"]
    return ask
