"""Utility helpers."""

import json
import re


def parse_json_response(text: str) -> dict | list:
    """Parse JSON from an LLM response, stripping markdown code fences if present."""
    # Handle case where content is a list of blocks (newer API format)
    if isinstance(text, list):
        text = "".join(block.get("text", "") for block in text if isinstance(block, dict))

    # Strip markdown code fences like ```json ... ```
    text = re.sub(r"^```(?:json)?\s*\n?", "", text.strip())
    text = re.sub(r"\n?```\s*$", "", text.strip())

    return json.loads(text)
