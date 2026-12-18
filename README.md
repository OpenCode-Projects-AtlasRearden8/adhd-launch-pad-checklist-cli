# Launchpad

Printable by-the-door checklists for ADHD adults with streak tracking and AI suggestions.

## Installation

```bash
pip install .
```

Or from source:
```bash
git clone https://github.com/asdaledynamics/launchpad-cli.git
cd launchpad-cli
pip install .
```

## Usage

```bash
# Create a new checklist
launchpad create morning

# List all checklists
launchpad list

# Show today's checklist
launchpad show morning

# Mark an item complete
launchpad check morning keys

# Mark all items complete
launchpad complete morning

# Check streak info
launchpad streak morning

# Visual progress
launchpad progress morning

# Get AI suggestions from Ollama
launchpad suggest morning "leaving for work today"

# Add a custom item
launchpad add morning "water bottle"

# Remove an item
launchpad remove morning "water bottle"
```

## Commands

| Command | Description |
|---|---|
| `launchpad create <name>` | Create a new checklist with default items |
| `launchpad list` | List all existing checklists |
| `launchpad show <name>` | Print today's checklist |
| `launchpad add <name> <item>` | Add a custom item |
| `launchpad remove <name> <item>` | Remove an item |
| `launchpad check <name> <item>` | Mark an item complete for today |
| `launchpad complete <name>` | Mark all items complete for today |
| `launchpad streak <name>` | Show current streak count |
| `launchpad progress <name>` | Print progress bar for today |
| `launchpad suggest <name> [context]` | Get AI suggestions from Ollama |

## Default Items

- keys
- wallet
- phone
- medication
- charger

All items can be customized. Checklists use JSON storage in `~/.launchpad/`.

---

Built by **Asdale Dynamics, LLC** — beginner-friendly AI education, practical open-source tools, and life-admin helpers.