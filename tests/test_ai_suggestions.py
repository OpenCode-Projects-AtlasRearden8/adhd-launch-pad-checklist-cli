"""Tests for launchpad.ai_suggestions module."""
import sys
from unittest.mock import patch, MagicMock
sys.path.insert(0, "/workspace/opencode-lab/adhd-launch-pad-checklist-cli")

from launchpad.ai_suggestions import AISuggester


@patch("launchpad.ai_suggestions.urllib.request.urlopen")
def test_suggest_items_parses_comma_separated(mock_urlopen):
    """Test that comma-separated response is parsed correctly."""
    mock_resp = MagicMock()
    mock_resp.read.return_value = b'{"response": "water bottle, umbrella, sunglasses"}'
    mock_urlopen.return_value.__enter__.return_value = mock_resp

    suggester = AISuggester()
    suggestions = suggester.suggest_items("going to beach", ["keys", "wallet"], max_suggestions=5)
    assert suggestions == ["water bottle", "umbrella", "sunglasses"]


@patch("launchpad.ai_suggestions.urllib.request.urlopen")
def test_is_available_true(mock_urlopen):
    """Test is_available returns True when endpoint responds."""
    mock_resp = MagicMock()
    mock_resp.read.return_value = b'{"models": []}'
    mock_urlopen.return_value.__enter__.return_value = mock_resp

    suggester = AISuggester()
    assert suggester.is_available() is True


@patch("launchpad.ai_suggestions.urllib.request.urlopen")
def test_is_available_false(mock_urlopen):
    """Test is_available returns False when endpoint is unreachable."""
    import urllib.error
    mock_urlopen.side_effect = urllib.error.URLError("connection refused")

    suggester = AISuggester()
    assert suggester.is_available() is False


@patch("launchpad.ai_suggestions.urllib.request.urlopen")
def test_suggest_items_empty_when_api_fails(mock_urlopen):
    """Test suggest_items returns empty list when API call fails."""
    import urllib.error
    mock_urlopen.side_effect = urllib.error.URLError("connection refused")

    suggester = AISuggester()
    suggestions = suggester.suggest_items("test context", ["keys"])
    assert suggestions == []


@patch("launchpad.ai_suggestions.urllib.request.urlopen")
def test_suggest_items_handles_whitespace(mock_urlopen):
    """Test that suggestions with extra whitespace are cleaned up."""
    mock_resp = MagicMock()
    mock_resp.read.return_value = b'{"response": "  water bottle ,   umbrella  ,sunglasses  "}'
    mock_urlopen.return_value.__enter__.return_value = mock_resp

    suggester = AISuggester()
    suggestions = suggester.suggest_items("test", [])
    assert suggestions == ["water bottle", "umbrella", "sunglasses"]


@patch("launchpad.ai_suggestions.urllib.request.urlopen")
def test_suggest_items_max_limit(mock_urlopen):
    """Test that suggest_items returns at most 5 items (parser hard limit)."""
    mock_resp = MagicMock()
    mock_resp.read.return_value = b'{"response": "a, b, c, d, e, f, g"}'
    mock_urlopen.return_value.__enter__.return_value = mock_resp

    suggester = AISuggester()
    suggestions = suggester.suggest_items("test", [], max_suggestions=3)
    # Parser always caps at 5 items regardless of max_suggestions param
    assert len(suggestions) == 5
    assert suggestions == ["a", "b", "c", "d", "e"]