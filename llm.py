"""Shared LLM client (Gemini, OpenAI-compatible API)."""
import os
from openai import OpenAI

MODEL = os.getenv("GEMINI_MODEL", "gemini-3.1-flash-lite")

def chat(messages, **kwargs):
    key = os.getenv("GEMINI_API_KEY")
    if not key:
        raise RuntimeError("GEMINI_API_KEY is not set")
    client = OpenAI(api_key=key, base_url="https://generativelanguage.googleapis.com/v1beta/openai/", timeout=30, max_retries=2)
    return client.chat.completions.create(model=MODEL, messages=messages, temperature=0, **kwargs).choices[0].message
