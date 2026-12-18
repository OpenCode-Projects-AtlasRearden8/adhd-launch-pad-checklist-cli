"""File-based JSON storage for checklists, streaks, and config."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Optional

from .checklist import Checklist, ChecklistItem
from .streak import StreakTracker


class Storage:
    """Handles reading and writing checklist data to disk."""

    def __init__(self, data_dir: Optional[Path] = None) -> None:
        if data_dir is None:
            data_dir = Path.home() / ".launchpad"
        self.data_dir = data_dir
        self.data_dir.mkdir(parents=True, exist_ok=True)
        self._checklists_file = self.data_dir / "checklists.json"
        self._streaks_file = self.data_dir / "streaks.json"
        self._config_file = self.data_dir / "config.json"

    def _load_json(self, path: Path, default: dict) -> dict:
        if not path.exists():
            return default
        try:
            with open(path, "r", encoding="utf-8") as f:
                return json.load(f)
        except (json.JSONDecodeError, OSError):
            return default

    def _save_json(self, path: Path, data: dict) -> None:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    def list_checklists(self) -> list[str]:
        data = self._load_json(self._checklists_file, {})
        return sorted(data.keys())

    def load_checklist(self, name: str) -> Optional[Checklist]:
        data = self._load_json(self._checklists_file, {})
        if name not in data:
            return None
        raw = data[name]
        items = [
            ChecklistItem(id=it["id"], name=it["name"], custom=it.get("custom", False))
            for it in raw.get("items", [])
        ]
        return Checklist(
            name=name,
            items=items,
            completed_dates=raw.get("completed_dates", {}),
            created_at=raw.get("created_at", ""),
        )

    def save_checklist(self, checklist: Checklist) -> None:
        data = self._load_json(self._checklists_file, {})
        data[checklist.name] = {
            "items": [
                {"id": it.id, "name": it.name, "custom": it.custom} for it in checklist.items
            ],
            "completed_dates": checklist.completed_dates,
            "created_at": checklist.created_at,
        }
        self._save_json(self._checklists_file, data)

    def delete_checklist(self, name: str) -> bool:
        data = self._load_json(self._checklists_file, {})
        if name not in data:
            return False
        del data[name]
        self._save_json(self._checklists_file, data)
        streaks = self._load_json(self._streaks_file, {})
        if name in streaks:
            del streaks[name]
            self._save_json(self._streaks_file, streaks)
        return True

    def load_streak(self, name: str) -> StreakTracker:
        data = self._load_json(self._streaks_file, {})
        if name not in data:
            return StreakTracker()
        raw = data[name]
        tracker = StreakTracker()
        tracker.current_streak = raw.get("current_streak", 0)
        tracker.longest_streak = raw.get("longest_streak", 0)
        tracker.last_completed = raw.get("last_completed")
        return tracker

    def save_streak(self, name: str, tracker: StreakTracker) -> None:
        data = self._load_json(self._streaks_file, {})
        data[name] = {
            "current_streak": tracker.current_streak,
            "longest_streak": tracker.longest_streak,
            "last_completed": tracker.last_completed,
        }
        self._save_json(self._streaks_file, data)

    def load_config(self) -> dict:
        """Load AI/config settings from config.json."""
        return self._load_json(self._config_file, {})

    def save_config(self, config: dict) -> None:
        """Save AI/config settings to config.json."""
        existing = self.load_config()
        existing.update(config)
        self._save_json(self._config_file, existing)

    def get_ai_settings(self) -> tuple[str, str]:
        """Return (endpoint, model) from config or defaults."""
        config = self.load_config()
        endpoint = config.get("ai_endpoint", "http://localhost:11434")
        model = config.get("ai_model", "llama3.2")
        return endpoint, model