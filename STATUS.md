# Launchpad - Build Status

## What Was Built

A Python CLI tool (`launchpad`) that generates printable "by-the-door" checklists for ADHD adults with:

- **Default checklist items**: keys, wallet, phone, medication, charger
- **Daily streak tracking**: gamifies completion with current/longest streaks
- **Custom items**: add/remove items from any checklist
- **Visual progress**: text-based progress bars showing completion %
- **Export to printable format**: `launchpad export <name>` prints a clean version suitable for posting by the door
- **AI suggestions**: configurable OpenAI-compatible endpoint (default: Ollama) for context-aware item suggestions
- **Config file**: persistent AI settings in `~/.launchpad/config.json`
- **Local-first storage**: JSON files in `~/.launchpad/`, no cloud dependencies
- **No API keys required**: works with local Ollama or any OpenAI-compatible server

## Project Structure

```
launchpad/
├── cli.py              # Main CLI entry point with argparse (12 commands)
├── checklist.py        # Checklist & ChecklistItem data models
├── streak.py           # StreakTracker for consecutive-day tracking
├── storage.py          # File-based JSON storage (checklists, streaks, config)
├── progress.py         # Visual rendering (progress bars, checklists)
├── ai_suggestions.py   # Ollama/OpenAI-compatible API client
└── __init__.py         # Package exports

tests/
├── test_checklist.py   # Checklist model tests
├── test_streak.py      # StreakTracker tests
├── test_storage.py     # Storage CRUD tests
├── test_progress.py    # Progress rendering tests
├── test_ai_suggestions.py  # AI suggestion client tests (mocked)
├── test_cli.py         # CLI integration tests
└── __init__.py
```

## How to Run

```bash
# Install in development mode
pip install -e .

# Or run directly
python -m launchpad.cli --help

# Common commands
launchpad create morning          # Create checklist with defaults
launchpad export morning > ~/morning.txt   # Export printable version
launchpad show morning            # Print today's checklist
launchpad check morning keys      # Mark item complete
launchpad complete morning        # Complete all items
launchpad streak morning          # Show streak info
launchpad progress morning        # Visual progress bar
launchpad suggest morning "work"  # AI suggestions (needs Ollama)
launchpad add morning "water"     # Add custom item
launchpad remove morning "water"  # Remove item
launchpad config --endpoint http://localhost:11434 --model llama3.2  # Save AI settings
```

## Verification Results

- **Tests**: 33/33 passing (pytest)
- **CLI**: All 12 commands functional end-to-end
- **Storage**: Checklists, streaks, and config persist in `~/.launchpad/`
- **Streak logic**: Consecutive-day tracking works correctly
- **Progress rendering**: Visual bars and checklists display correctly
- **Export**: Printable checklist format works for physical posting
- **Config**: AI endpoint/model settings persist across sessions
- **AI suggestions**: Mocked tests cover parsing, availability detection, and failure modes
- **License**: MIT LICENSE with correct copyright (c) 2026 Asdale Dynamics, LLC
- **README**: Includes Usage section with copy-paste commands, example workflow, command table
- **Git**: Repository initialized with commits (no co-author trailers)

## Known Gaps

1. **AI suggestions require running Ollama**: The `suggest` command returns an error if no OpenAI-compatible endpoint is available. This is by design (local-first, no API keys). Default endpoint is `http://localhost:11434`.

2. **No web UI / GUI**: CLI-only interface; a GUI or TUI could improve accessibility.

3. **Single-user design**: Storage is per-user (~/.launchpad), no multi-user or sync support.

4. **No export/import**: Checklists cannot be exported to portable formats like PDF or CSV (text export available via `launchpad export`).

5. **No reminders/notifications**: Passive tool; requires user to run commands manually.

6. **No per-item streak tracking**: Streak is checklist-level only, not per-item.

7. **Exit code 1 when AI unavailable**: The `suggest` command exits with code 1 when Ollama is not reachable; this is intentional to signal setup is needed.

## Quality Gates Met

- [x] idea.md with VERDICT: BUILD
- [x] All 33 pytest tests pass
- [x] README.md with Usage section and copy-paste commands
- [x] MIT LICENSE with exact copyright line
- [x] Asdale Dynamics, LLC credit in README
- [x] No stubs, TODOs, or placeholder content
- [x] No secrets, API keys, or personal data
- [x] No .github/workflows files
- [x] Git initialized with commits (no co-author trailers)
- [x] Scope small enough to finish properly