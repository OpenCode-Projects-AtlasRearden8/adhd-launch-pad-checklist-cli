"""Tests for launchpad.streak module."""
import sys
sys.path.insert(0, "/workspace/opencode-lab/adhd-launch-pad-checklist-cli")

from launchpad.streak import StreakTracker


def test_streak_first_completion():
    t = StreakTracker()
    t.update(True)
    assert t.current_streak == 1
    assert t.longest_streak == 1


def test_streak_consecutive():
    t = StreakTracker()
    t.update(True)  # day 1
    t.update(True)  # day 2 (consecutive after manual last_completed reset would be handled)
    # Let's test the consecutive logic properly
    t.current_streak = 1
    t.last_completed = "2025-01-15"
    t.update(True, "2025-01-16")  # should be consecutive
    assert t.current_streak == 2
    assert t.longest_streak == 2


def test_streak_break():
    t = StreakTracker()
    t.update(True)  # day 1
    t.last_completed = "2025-01-15"
    t.update(True, "2025-01-17")  # gap of 2 days - streak breaks
    assert t.current_streak == 1  # reset to 1 for the new day


def test_streak_no_completion():
    t = StreakTracker()
    t.update(False)
    assert t.current_streak == 0
    assert t.longest_streak == 0


def test_streak_reset():
    t = StreakTracker()
    t.update(True)
    t.reset()
    assert t.current_streak == 0
    assert t.longest_streak == 0
    assert t.last_completed is None


def test_streak_description():
    t = StreakTracker()
    assert t.streak_description == "No streak yet"

    t.current_streak = 1
    assert t.streak_description == "1 day streak"

    t.current_streak = 7
    assert t.streak_description == "7 day streak"


def test_streak_tracking_across_days():
    """Test streak update with proper date gap handling."""
    t = StreakTracker()
    # Day 1
    t.update(True, "2025-01-15")
    assert t.current_streak == 1
    # Day 2 - consecutive
    t.update(True, "2025-01-16")
    assert t.current_streak == 2
    # Day 4 - gap
    t.update(True, "2025-01-18")
    assert t.current_streak == 1  # reset
    # Day 5 - consecutive from reset
    t.update(True, "2025-01-19")
    assert t.current_streak == 2