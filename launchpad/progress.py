"""Visual progress rendering for checklists."""

from __future__ import annotations

from .checklist import Checklist


def render_progress_bar(completed: int, total: int, width: int = 20) -> str:
    """Render a text progress bar."""
    if total == 0:
        return "[" + " " * width + "] 0%"
    filled = int(width * completed / total)
    bar = "█" * filled + " " * (width - filled)
    percent = int(100 * completed / total)
    return f"[{bar}] {percent}%"


def render_checklist(checklist: Checklist, today: str) -> str:
    """Render a printable checklist for today."""
    lines: list[str] = []
    lines.append(f"By-the-Door Checklist: {checklist.name}")
    lines.append(f"Date: {today}")
    lines.append("-" * 40)
    for item in checklist.items:
        completed_today = item.id in checklist.completed_dates.get(today, [])
        marker = "[x]" if completed_today else "[ ]"
        lines.append(f"  {marker} {item.name}")
    lines.append("-" * 40)
    count = checklist.completion_count(today)
    total = len(checklist.items)
    lines.append(f"Progress: {render_progress_bar(count, total)} ({count}/{total})")
    return "\n".join(lines)


def render_streak_summary(current: int, longest: int) -> str:
    """Render a streak summary line."""
    if current == 0:
        return "Streak: not started"
    return f"Streak: {current} day(s) (best: {longest})"