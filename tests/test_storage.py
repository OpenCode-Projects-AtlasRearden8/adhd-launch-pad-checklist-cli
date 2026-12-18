"""Tests for launchpad.storage module."""
import sys
import os, json, tempfile
sys.path.insert(0, "/workspace/opencode-lab/adhd-launch-pad-checklist-cli")

from launchpad.storage import Storage
from launchpad.checklist import Checklist, ChecklistItem
from launchpad.streak import StreakTracker


def setup_storage():
    """Create a temporary storage dir for each test."""
    tmpdir = tempfile.mkdtemp()
    old_cwd = os.getcwd()
    os.chdir(tmpdir)
    storage = Storage()
    return storage, tmpdir, old_cwd


def teardown_storage(tmpdir, old_cwd):
    os.chdir(old_cwd)
    import shutil
    shutil.rmtree(tmpdir)


def test_list_no_checklists():
    storage, tmpdir, old_cwd = setup_storage()
    try:
        names = storage.list_checklists()
        assert names == []
    finally:
        teardown_storage(tmpdir, old_cwd)


def test_crud_checklist():
    storage, tmpdir, old_cwd = setup_storage()
    try:
        # Create
        from launchpad.checklist import Checklist, ChecklistItem

        checklist = Checklist.create_with_defaults("mymorning")
        storage.save_checklist(checklist)

        # List
        names = storage.list_checklists()
        assert "mymorning" in names

        # Load
        loaded = storage.load_checklist("mymorning")
        assert loaded is not None
        assert loaded.name == "mymorning"
        assert len(loaded.items) == 5

        # Add item
        loaded.add_item("water bottle")
        storage.save_checklist(loaded)

        # Remove item
        loaded.remove_item("water bottle")
        storage.save_checklist(loaded)

        # Delete
        assert storage.delete_checklist("mymorning") is True
        names = storage.list_checklists()
        assert "mymorning" not in names
    finally:
        teardown_storage(tmpdir, old_cwd)


def test_streak_crud():
    storage, tmpdir, old_cwd = setup_storage()
    try:
        # Create and save checklist first
        from launchpad.checklist import Checklist

        checklist = Checklist.create_with_defaults("streaktest")
        storage.save_checklist(checklist)

        # Save streak
        from launchpad.streak import StreakTracker
        tracker = StreakTracker()
        tracker.current_streak = 5
        tracker.longest_streak = 10
        storage.save_streak("streaktest", tracker)

        # Load streak
        loaded = storage.load_streak("streaktest")
        assert loaded.current_streak == 5
        assert loaded.longest_streak == 10
    finally:
        teardown_storage(tmpdir, old_cwd)


def test_save_load_checklist_with_completions():
    storage, tmpdir, old_cwd = setup_storage()
    try:
        from launchpad.checklist import Checklist

        checklist = Checklist.create_with_defaults("completetest")
        today = "2025-06-15"
        checklist.mark_complete(1, today)
        checklist.mark_complete(2, today)
        storage.save_checklist(checklist)

        loaded = storage.load_checklist("completetest")
        assert loaded.is_complete_for_date(today) == False  # only 2 of 5
        assert loaded.completion_count(today) == 2
    finally:
        teardown_storage(tmpdir, old_cwd)