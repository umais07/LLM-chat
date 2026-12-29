"""One place for the API call, cost calculation and history trimming."""
import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

MODEL = "openai/gpt-oss-20b"
PRICE_IN, PRICE_OUT = 0.17, 0.36  # USD per 1M tokens (Dec 2026, may change)
HISTORY_BUDGET = 8000  # our own limit, far below the model's 131,072 window


def client():
    key = os.getenv("GROQ_API_KEY")
    if not key:
        raise RuntimeError("GROQ_API_KEY is missing. Copy .env.example to .env and add your key.")
    return OpenAI(api_key=key, base_url="https://api.groq.com/openai/v1")


def cost(tokens_in, tokens_out):
    return (tokens_in * PRICE_IN + tokens_out * PRICE_OUT) / 1_000_000


def trim(history, budget=HISTORY_BUDGET):
    """Drop the oldest turns until the estimate fits (about 4 characters per token)."""
    history = list(history)
    while len(history) > 1 and sum(len(m["content"]) for m in history) / 4 > budget:
        history = history[2:]
    return history


def ask(system, history, temperature=0.7):
    """The model has no memory, so the whole history is sent on every call."""
    r = client().chat.completions.create(
        model=MODEL,
        messages=[{"role": "system", "content": system}] + trim(history),
        temperature=temperature,
        max_completion_tokens=2000,  # includes this model's hidden reasoning
    )
    text = r.choices[0].message.content or "(No answer. Try raising max_completion_tokens.)"
    return text, r.usage
