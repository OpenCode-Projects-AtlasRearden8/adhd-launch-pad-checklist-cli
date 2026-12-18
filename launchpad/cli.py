"""Command-line interface for the launchpad checklist tool."""

from __future__ import annotations

import argparse
import sys
from datetime import date

from .ai_suggestions import AISuggester
from .progress import render_checklist, render_progress_bar, render_streak_summary
from .storage import Storage


DEFAULT_ITEMS = ["keys", "wallet", "phone", "medication", "charger"]


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="launchpad",
        description="Printable by-the-door checklists for ADHD adults",
    )
    sub = parser.add_subparsers(dest="command", help="Available commands")

    # list
    sub.add_parser("list", help="List all checklists")

    # create
    p_create = sub.add_parser("create", help="Create a new checklist")
    p_create.add_argument("name", help="Checklist name")
    p_create.add_argument(
        "--no-defaults",
        action="store_true",
        help="Start with no default items",
    )

    # show
    p_show = sub.add_parser("show", help="Show a checklist for today")
    p_show.add_argument("name", help="Checklist name")

    # export
    p_export = sub.add_parser("export", help="Export printable checklist to stdout")
    p_export.add_argument("name", help="Checklist name")

    # add
    p_add = sub.add_parser("add", help="Add an item to a checklist")
    p_add.add_argument("name", help="Checklist name")
    p_add.add_argument("item", help="Item to add")

    # remove
    p_rm = sub.add_parser("remove", help="Remove an item from a checklist")
    p_rm.add_argument("name", help="Checklist name")
    p_rm.add_argument("item", help="Item to remove")

    # check
    p_check = sub.add_parser("check", help="Mark an item complete for today")
    p_check.add_argument("name", help="Checklist name")
    p_check.add_argument("item", help="Item to mark complete")

    # complete
    p_complete = sub.add_parser("complete", help="Mark all items complete for today")
    p_complete.add_argument("name", help="Checklist name")

    # streak
    p_streak = sub.add_parser("streak", help="Show streak information")
    p_streak.add_argument("name", help="Checklist name")

    # progress
    p_progress = sub.add_parser("progress", help="Show visual progress for today")
    p_progress.add_argument("name", help="Checklist name")

    # suggest
    p_suggest = sub.add_parser("suggest", help="Get AI suggestions for checklist items")
    p_suggest.add_argument("name", help="Checklist name")
    p_suggest.add_argument("context", nargs="?", default="leaving home for the day",
                           help="Context for suggestions")
    p_suggest.add_argument(
        "--endpoint",
        default="http://localhost:11434",
        help="OpenAI-compatible API endpoint (default: Ollama)",
    )
    p_suggest.add_argument(
        "--model",
        default="llama3.2",
        help="Model to use (default: llama3.2)",
    )

    # config
    p_config = sub.add_parser("config", help="Configure AI settings")
    p_config.add_argument(
        "--endpoint",
        default=None,
        help="OpenAI-compatible API endpoint (e.g. http://localhost:11434 for Ollama)"
    )
    p_config.add_argument(
        "--model",
        default=None,
        help="Model name (e.g. llama3.2)"
    )

    return parser


def cmd_list(storage: Storage) -> int:
    names = storage.list_checklists()
    if not names:
        print("No checklists found. Create one with: launchpad create <name>")
        return 0
    print("Your checklists:")
    for n in names:
        print(f"  - {n}")
    return 0


def cmd_create(storage: Storage, name: str, no_defaults: bool) -> int:
    if storage.load_checklist(name) is not None:
        print(f"Checklist '{name}' already exists.")
        return 1
    from .checklist import Checklist

    if no_defaults:
        checklist = Checklist(name=name)
    else:
        checklist = Checklist.create_with_defaults(name)
    storage.save_checklist(checklist)
    from .streak import StreakTracker
    storage.save_streak(name, StreakTracker())
    print(f"Created checklist '{name}' with {len(checklist.items)} item(s).")
    return 0


def cmd_show(storage: Storage, name: str) -> int:
    checklist = storage.load_checklist(name)
    if checklist is None:
        print(f"Checklist '{name}' not found.")
        return 1
    today = date.today().isoformat()
    print(render_checklist(checklist, today))
    return 0


def cmd_add(storage: Storage, name: str, item: str) -> int:
    checklist = storage.load_checklist(name)
    if checklist is None:
        print(f"Checklist '{name}' not found.")
        return 1
    if checklist.has_item(item):
        print(f"Item '{item}' already exists in '{name}'.")
        return 1
    checklist.add_item(item)
    storage.save_checklist(checklist)
    print(f"Added '{item}' to '{name}'.")
    return 0


def cmd_remove(storage: Storage, name: str, item: str) -> int:
    checklist = storage.load_checklist(name)
    if checklist is None:
        print(f"Checklist '{name}' not found.")
        return 1
    if not checklist.remove_item(item):
        print(f"Item '{item}' not found in '{name}'.")
        return 1
    storage.save_checklist(checklist)
    print(f"Removed '{item}' from '{name}'.")
    return 0


def cmd_check(storage: Storage, name: str, item: str) -> int:
    checklist = storage.load_checklist(name)
    if checklist is None:
        print(f"Checklist '{name}' not found.")
        return 1
    target_id = None
    for it in checklist.items:
        if it.name.lower() == item.lower():
            target_id = it.id
            break
    if target_id is None:
        print(f"Item '{item}' not found in '{name}'.")
        return 1
    today = date.today().isoformat()
    checklist.mark_complete(target_id, today)
    storage.save_checklist(checklist)

    from .streak import StreakTracker
    streak = storage.load_streak(name)
    completed = checklist.is_complete_for_date(today)
    streak.update(completed, today)
    storage.save_streak(name, streak)

    print(f"Checked '{item}' for {today}.")
    if completed:
        print(f"All items complete! {render_streak_summary(streak.current_streak, streak.longest_streak)}")
    return 0


def cmd_complete(storage: Storage, name: str) -> int:
    checklist = storage.load_checklist(name)
    if checklist is None:
        print(f"Checklist '{name}' not found.")
        return 1
    today = date.today().isoformat()
    for it in checklist.items:
        checklist.mark_complete(it.id, today)
    storage.save_checklist(checklist)

    from .streak import StreakTracker
    streak = storage.load_streak(name)
    streak.update(True, today)
    storage.save_streak(name, streak)

    print(f"All items complete for {today}! {render_streak_summary(streak.current_streak, streak.longest_streak)}")
    return 0


def cmd_streak(storage: Storage, name: str) -> int:
    from .streak import StreakTracker
    streak = storage.load_streak(name)
    print(f"Checklist: {name}")
    print(render_streak_summary(streak.current_streak, streak.longest_streak))
    if streak.last_completed:
        print(f"Last completed: {streak.last_completed}")
    return 0


def cmd_progress(storage: Storage, name: str) -> int:
    checklist = storage.load_checklist(name)
    if checklist is None:
        print(f"Checklist '{name}' not found.")
        return 1
    today = date.today().isoformat()
    count = checklist.completion_count(today)
    total = len(checklist.items)
    print(render_progress_bar(count, total))
    print(f"{count}/{total} items complete for {today}")
    return 0


def cmd_export(storage: Storage, name: str) -> int:
    checklist = storage.load_checklist(name)
    if checklist is None:
        print(f"Checklist '{name}' not found.")
        return 1
    today = date.today().isoformat()
    from .progress import render_checklist, render_progress_bar

    total = len(checklist.items)
    count = checklist.completion_count(today)
    lines: list[str] = []
    lines.append(f"By-the-Door Checklist: {checklist.name}")
    lines.append(f"Date: {today}")
    lines.append("-" * 40)
    for item in checklist.items:
        completed_today = item.id in checklist.completed_dates.get(today, [])
        marker = "[x]" if completed_today else "[ ]"
        lines.append(f"  {marker} {item.name}")
    lines.append("-" * 40)
    lines.append(f"Progress: {render_progress_bar(count, total)} ({count}/{total})")
    lines.append("")
    lines.append("---")
    lines.append("Print this checklist and post it by your exit door.")
    lines.append("Check off items as you grab them before leaving home.")
    output = "\n".join(lines)
    print(output)
    return 0


def cmd_config(storage: Storage, endpoint: str | None, model: str | None) -> int:
    config = storage.load_config()
    if endpoint is not None:
        config["ai_endpoint"] = endpoint
    if model is not None:
        config["ai_model"] = model
    storage.save_config(config)
    endpoint = config.get("ai_endpoint", "http://localhost:11434")
    model_name = config.get("ai_model", "llama3.2")
    print(f"AI config saved: endpoint={endpoint}, model={model_name}")
    return 0


def cmd_suggest(storage: Storage, name: str, context: str, endpoint: str, model: str) -> int:
    checklist = storage.load_checklist(name)
    if checklist is None:
        print(f"Checklist '{name}' not found.")
        return 1

    suggester = AISuggester(base_url=endpoint, model=model)
    if not suggester.is_available():
        print(f"AI endpoint not available at {endpoint}. Is Ollama running?")
        print("Suggestions require a local OpenAI-compatible server (e.g. Ollama).")
        return 1

    existing = [it.name for it in checklist.items]
    suggestions = suggester.suggest_items(context, existing)
    if not suggestions:
        print("No suggestions received from the AI endpoint.")
        return 0

    print(f"AI suggestions for '{name}' ({context}):")
    for s in suggestions:
        print(f"  - {s}")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command is None:
        parser.print_help()
        return 1

    storage = Storage()

    commands = {
        "list": lambda: cmd_list(storage),
        "create": lambda: cmd_create(storage, args.name, args.no_defaults),
        "show": lambda: cmd_show(storage, args.name),
        "export": lambda: cmd_export(storage, args.name),
        "add": lambda: cmd_add(storage, args.name, args.item),
        "remove": lambda: cmd_remove(storage, args.name, args.item),
        "check": lambda: cmd_check(storage, args.name, args.item),
        "complete": lambda: cmd_complete(storage, args.name),
        "streak": lambda: cmd_streak(storage, args.name),
        "progress": lambda: cmd_progress(storage, args.name),
        "suggest": lambda: cmd_suggest(storage, args.name, args.context, args.endpoint, args.model),
        "config": lambda: cmd_config(storage, args.endpoint, args.model),
    }

    return commands[args.command]()


if __name__ == "__main__":
    sys.exit(main())