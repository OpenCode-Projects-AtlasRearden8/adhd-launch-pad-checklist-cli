"""Streak tracking for checklist completion."""

from __future__ import annotations

from datetime import date, timedelta


class StreakTracker:
    """Tracks current and longest completion streaks for a checklist."""

    def __init__(self) -> None:
        self.current_streak = 0
        self.longest_streak = 0
        self.last_completed: str | None = None

    def update(self, completed_today: bool, today: str | None = None) -> None:
        if today is None:
            today = date.today().isoformat()

        if not completed_today:
            return

        today_date = date.fromisoformat(today)

        if self.last_completed is None:
            self.current_streak = 1
        else:
            last_date = date.fromisoformat(self.last_completed)
            if today_date == last_date:
                return  # already counted today
            elif today_date == last_date + timedelta(days=1):
                self.current_streak += 1
            else:
                self.current_streak = 1

        if self.current_streak > self.longest_streak:
            self.longest_streak = self.current_streak

        self.last_completed = today

    def reset(self) -> None:
        self.current_streak = 0
        self.longest_streak = 0
        self.last_completed = None

    @property
    def streak_description(self) -> str:
        if self.current_streak == 0:
            return "No streak yet"
        if self.current_streak == 1:
            return "1 day streak"
        return f"{self.current_streak} day streak"