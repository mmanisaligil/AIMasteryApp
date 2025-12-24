import os

STORE_FULL_INPUT = os.getenv("STORE_FULL_INPUT", "false").lower() == "true"


def redact_input(payload: dict) -> dict:
    if STORE_FULL_INPUT:
        return payload
    redacted = {}
    for key, value in payload.items():
        if isinstance(value, str):
            redacted[key] = value[:80] + "..." if len(value) > 80 else value
        else:
            redacted[key] = value
    return redacted
