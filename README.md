# Launchpad

Printable by-the-door checklists for ADHD adults with streak tracking and AI-powered item suggestions.

## The Problem

ADHD adults often leave home without essential items—keys, wallet, phone, medication, charger—causing anxiety, lateness, and reliance on partners to repeatedly remind them. Existing tools (Todoist, sticky notes, phone alarms) lack ADHD-optimized "by-the-door" format, streak motivation, visual progress, and local AI suggestions.

## Solution

Launchpad creates **printable checklists** designed specifically for the "by-the-door" exit routine:

- **Default essentials**: keys, wallet, phone, medication, charger
- **Daily streaks**: gamifies completion with current/longest streak tracking
- **Custom items**: add/remove items per checklist
- **Visual progress**: text-based progress bars showing completion percentage
- **AI suggestions**: local Ollama/OpenAI-compatible endpoint suggests context-aware items
- **Local-first**: JSON storage in `~/.launchpad/`, no cloud, no API keys, no data leaving your machine

## Installation

```bash
# From source (recommended)
git clone https://github.com/asdaledynamics/launchpad-cli.git
cd launchpad-cli
pip install -e .

# Or install from PyPI when published
pip install launchpad-cli
```

## Quick Start

```bash
# 1. Create your morning checklist (includes default items)
launchpad create morning

# 2. Print today's checklist
launchpad show morning
# By-the-Door Checklist: morning
# Date: 2026-12-18
# ----------------------------------------
#   [ ] keys
#   [ ] wallet
#   [ ] phone
#   [ ] medication
#   [ ] charger
# ----------------------------------------
# Progress: [                    ] 0% (0/5)

# 3. Mark items as you grab them
launchpad check morning keys
launchpad check morning wallet
# ...etc...

# 4. When done, complete all and see your streak
launchpad complete morning
# All items complete for 2026-12-18! Streak: 1 day streak (best: 1)

# 5. Export a clean printable version to file
launchpad export morning > ~/morning-checklist.txt
```

## Commands

| Command | Description |
|---|---|
| `launchpad create <name>` | Create a new checklist with default items |
| `launchpad create <name> --no-defaults` | Create empty checklist |
| `launchpad list` | List all existing checklists |
| `launchpad show <name>` | Print today's checklist to terminal |
| `launchpad export <name>` | Save printable checklist to stdout (redirect to file) |
| `launchpad add <name> <item>` | Add a custom item |
| `launchpad remove <name> <item>` | Remove an item |
| `launchpad check <name> <item>` | Mark an item complete for today |
| `launchpad complete <name>` | Mark all items complete for today |
| `launchpad streak <name>` | Show current/longest streak |
| `launchpad progress <name>` | Print progress bar for today |
| `launchpad suggest <name> [context]` | Get AI suggestions from Ollama |

## AI Suggestions (Optional)

Launchpad can suggest additional checklist items using a local LLM via Ollama (or any OpenAI-compatible endpoint).

**Prerequisites:**
- [Ollama](https://ollama.ai) running locally, or
- Any OpenAI-compatible server (e.g., LM Studio, LocalAI, vLLM)

```bash
# Start Ollama (if not running)
ollama serve

# Pull a model (if not present)
ollama pull llama3.2

# Get suggestions for your checklist
launchpad suggest morning "leaving for work in winter"
# AI suggestions for 'morning' (leaving for work in winter):
#   - gloves
#   - scarf
#   - hat
#   - badge
#   - lunch

# Use custom endpoint/model
launchpad suggest morning "going to gym" --endpoint http://localhost:1234 --model mistral
```

**Config file** (`~/.launchpad/config.json`) for persistent settings:
```json
{
  "ai_endpoint": "http://localhost:11434",
  "ai_model": "llama3.2"
}
```
Create with: `launchpad config --endpoint http://localhost:11434 --model llama3.2`

## Daily Workflow Example

```bash
# Morning routine (30 seconds)
launchpad show morning          # Print checklist
launchpad check morning keys    # Tap as you grab each item
launchpad check morning wallet
launchpad check morning phone
launchpad check morning medication
launchpad check morning charger
launchpad complete morning      # Done! Streak updated

# Evening: review tomorrow's needs
launchpad suggest morning "early meeting tomorrow"
```

## Data Storage

All data lives in `~/.launchpad/`:
- `checklists.json` — checklist definitions & completion history
- `streaks.json` — current/longest streaks per checklist
- `config.json` — optional AI endpoint/model settings

No cloud sync, no accounts, no data collection.

## Why Launchpad?

| Feature | Launchpad | Todoist/Any.do | Sticky Notes |
|---|---|---|---|
| By-the-door format | ✅ | ❌ | Manual |
| Streak tracking | ✅ | ❌ | ❌ |
| Visual progress bar | ✅ | ❌ | ❌ |
| Local AI suggestions | ✅ | ❌ | ❌ |
| No subscription | ✅ | ❌ (free tier limited) | ✅ |
| Works offline | ✅ | ❌ | ✅ |
| Printable/exportable | ✅ | ❌ | Manual |

## Requirements

- Python 3.8+
- Ollama (optional, for AI suggestions)

## License

MIT License — see [LICENSE](LICENSE)

---

Built by **Asdale Dynamics, LLC** — beginner-friendly AI education, practical open-source tools, and life-admin helpers.