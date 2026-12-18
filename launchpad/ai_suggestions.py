"""AI-powered checklist item suggestions via a local OpenAI-compatible endpoint."""

from __future__ import annotations

import json
import urllib.request
from typing import Optional


class AISuggester:
    """Queries a local OpenAI-compatible API (default Ollama) for item suggestions."""

    def __init__(
        self,
        base_url: str = "http://localhost:11434",
        model: str = "llama3.2",
        timeout: int = 10,
    ) -> None:
        self.base_url = base_url.rstrip("/")
        self.model = model
        self.timeout = timeout

    def suggest_items(
        self,
        context: str,
        existing_items: list[str],
        max_suggestions: int = 5,
    ) -> list[str]:
        """Ask the model for additional checklist items given a context."""
        prompt = self._build_prompt(context, existing_items, max_suggestions)
        try:
            response = self._chat(prompt)
            return self._parse_suggestions(response)
        except Exception:
            return []

    def _build_prompt(
        self,
        context: str,
        existing_items: list[str],
        max_suggestions: int,
    ) -> str:
        existing = ", ".join(existing_items) if existing_items else "none"
        return (
            "You are helping an ADHD adult build a 'by-the-door' checklist for leaving home. "
            f"Context: {context}. Existing items: {existing}. "
            f"Suggest up to {max_suggestions} additional essential items they might forget. "
            "Reply with only a comma-separated list of short item names, no explanations, no numbering."
        )

    def _chat(self, prompt: str) -> str:
        payload = {
            "model": self.model,
            "prompt": prompt,
            "stream": False,
        }
        data = json.dumps(payload).encode("utf-8")
        req = urllib.request.Request(
            f"{self.base_url}/api/generate",
            data=data,
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=self.timeout) as resp:
            body = resp.read().decode("utf-8")
        result = json.loads(body)
        return result.get("response", "")

    def _parse_suggestions(self, text: str) -> list[str]:
        parts = [p.strip() for p in text.split(",")]
        return [p for p in parts if p][:5]

    def is_available(self) -> bool:
        try:
            req = urllib.request.Request(f"{self.base_url}/api/tags", method="GET")
            with urllib.request.urlopen(req, timeout=5) as _:
                return True
        except Exception:
            return False