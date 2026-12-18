"""Checklist data model for the launchpad CLI."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date, datetime
from typing import Optional


@dataclass
class ChecklistItem:
    """A single item on a checklist."""

    id: int
    name: str
    custom: bool = False


@dataclass
class Checklist:
    """A named checklist with items and completion history."""

    name: str
    items: list[ChecklistItem] = field(default_factory=list)
    completed_dates: dict[str, list[int]] = field(default_factory=dict)
    created_at: str = field(default_factory=lambda: datetime.now().isoformat())

    DEFAULT_ITEMS = ["keys", "wallet", "phone", "medication", "charger"]

    @classmethod
    def create_with_defaults(cls, name: str) -> "Checklist":
        items = [ChecklistItem(i, n) for i, n in enumerate(cls.DEFAULT_ITEMS, start=1)]
        return cls(name=name, items=items)

    def add_item(self, name: str) -> ChecklistItem:
        next_id = max((item.id for item in self.items), default=0) + 1
        item = ChecklistItem(id=next_id, name=name, custom=True)
        self.items.append(item)
        return item

    def remove_item(self, name: str) -> bool:
        for i, item in enumerate(self.items):
            if item.name.lower() == name.lower():
                self.items.pop(i)
                return True
        return False

    def has_item(self, name: str) -> bool:
        return any(item.name.lower() == name.lower() for item in self.items)

    def mark_complete(self, item_id: int, completion_date: Optional[str] = None) -> None:
        if completion_date is None:
            completion_date = date.today().isoformat()
        completed = self.completed_dates.setdefault(completion_date, [])
        if item_id not in completed:
            completed.append(item_id)

    def is_complete_for_date(self, completion_date: Optional[str] = None) -> bool:
        if completion_date is None:
            completion_date = date.today().isoformat()
        completed = self.completed_dates.get(completion_date, [])
        return len(completed) == len(self.items) and len(self.items) > 0

    def completion_count(self, completion_date: Optional[str] = None) -> int:
        if completion_date is None:
            completion_date = date.today().isoformat()
        return len(self.completed_dates.get(completion_date, []))