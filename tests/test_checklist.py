"""Tests for launchpad.checklist module."""
import sys
sys.path.insert(0, "/workspace/opencode-lab/adhd-launch-pad-checklist-cli")

from launchpad.checklist import Checklist, ChecklistItem


def test_default_items():
    c = Checklist.create_with_defaults("morning")
    assert len(c.items) == 5
    names = [it.name for it in c.items]
    assert "keys" in names
    assert "wallet" in names
    assert "phone" in names
    assert "medication" in names
    assert "charger" in names


def test_add_item():
    c = Checklist.create_with_defaults("test")
    new_item = c.add_item("water bottle")
    assert new_item.custom is True
    assert checklist_has_item(c, "water bottle")
    names = [it.name for it in c.items]
    assert "water bottle" in names


def checklist_has_item(c: Checklist, name: str) -> bool:
    return any(item.name.lower() == name.lower() for item in c.items)


def test_remove_item():
    c = Checklist.create_with_defaults("test")
    assert c.remove_item("keys") is True
    assert not checklist_has_item(c, "keys")


def test_remove_nonexistent_item():
    c = Checklist.create_with_defaults("test")
    assert c.remove_item("nothing") is False


def test_mark_complete():
    c = Checklist.create_with_defaults("test")
    today = "2025-01-15"
    c.mark_complete(1, today)
    assert c.is_complete_for_date(today) == False  # only 1 of 5
    c.mark_complete(2, today)
    c.mark_complete(3, today)
    c.mark_complete(4, today)
    c.mark_complete(5, today)
    assert c.is_complete_for_date(today) == True


def test_completion_count():
    c = Checklist.create_with_defaults("test")
    assert c.completion_count() == 0
    c.mark_complete(1, "2025-01-15")
    assert c.completion_count("2025-01-15") == 1


def test_check_item():
    c = Checklist.create_with_defaults("test")
    today = "2025-01-15"
    c.mark_complete(1, today)  # Use mark_complete instead
    assert c.completion_count(today) == 1


def test_item_creation():
    item = ChecklistItem(id=42, name="wallet", custom=False)
    assert item.id == 42
    assert item.name == "wallet"
    assert item.custom is False

    custom_item = ChecklistItem(id=1, name="water bottle", custom=True)
    assert custom_item.custom is True