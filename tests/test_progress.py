"""Tests for launchpad.progress module."""
import sys
sys.path.insert(0, "/workspace/opencode-lab/adhd-launch-pad-checklist-cli")

from launchpad.progress import render_progress_bar, render_checklist, render_streak_summary


def test_render_progress_bar():
    # 0%
    bar = render_progress_bar(0, 10)
    assert bar == "[                    ] 0%"
    # 100%
    bar = render_progress_bar(10, 10)
    assert "████████████████████" in bar
    assert "100%" in bar
    # 50%
    bar = render_progress_bar(5, 10)
    assert "█" in bar
    assert "50%" in bar
    # 0 total
    assert render_progress_bar(0, 0) == "[                    ] 0%"


def test_render_streak_summary():
    assert render_streak_summary(0, 0) == "Streak: not started"
    assert render_streak_summary(1, 5) == "Streak: 1 day(s) (best: 5)"
    assert render_streak_summary(7, 7) == "Streak: 7 day(s) (best: 7)"