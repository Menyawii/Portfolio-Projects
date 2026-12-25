"""One Gemini call, with the key read from the environment."""

import os
import time

import requests

ENDPOINT = "https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
DEFAULT_MODEL = "gemini-2.0-flash"


def api_key():
    return os.environ.get("GEMINI_API_KEY", "").strip()


def available():
    return bool(api_key())


def call(prompt, json_mode=False, model=None, retries=4):
    """Send one prompt and return the text that comes back."""
    key = api_key()
    if not key:
        raise RuntimeError("GEMINI_API_KEY is not set")

    model = model or os.environ.get("GEMINI_MODEL", DEFAULT_MODEL)
    body = {
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": {"temperature": 0.2},
    }
    if json_mode:
        body["generationConfig"]["responseMimeType"] = "application/json"

    for attempt in range(retries):
        response = requests.post(
            ENDPOINT.format(model=model), params={"key": key}, json=body, timeout=60
        )
        if response.status_code == 429:
            # the free tier is rate limited; wait a little longer each time
            time.sleep(5 * (2 ** attempt))
            continue
        response.raise_for_status()
        data = response.json()
        return data["candidates"][0]["content"]["parts"][0]["text"]

    raise RuntimeError("still rate limited after retries, try again in a minute")
