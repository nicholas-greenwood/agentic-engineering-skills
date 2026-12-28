"""Report the model and effort only for an active, unambiguous Codex turn."""

import json
import os
import sys
from pathlib import Path
from uuid import UUID


def active_context(lines):
    turn = None
    context = {}
    for line in lines:
        entry = json.loads(line)
        if entry["type"] == "event_msg":
            event = entry["payload"]
            if event["type"] == "task_started":
                turn, context = event.get("turn_id"), {}
            elif event["type"] in ("task_complete", "turn_aborted", "thread_rolled_back"):
                turn, context = None, {}
        elif entry["type"] == "turn_context":
            data = entry["payload"]
            context = data if turn and data.get("turn_id") == turn else {}
    if context.get("model") and context.get("effort"):
        return context["model"], context["effort"]


def current_model():
    try:
        thread = UUID(os.environ["CODEX_THREAD_ID"])
        home = Path(os.getenv("CODEX_HOME") or "~/.codex").expanduser()
        # Reverts can add a rollout ID after the thread ID. Never guess between files.
        (session,) = (home / "sessions").glob(f"*/*/*/rollout-*-{thread}*.jsonl")
        with session.open("rb") as lines:
            return active_context(lines)
    except (KeyError, OSError, ValueError, TypeError, AttributeError):
        return None


if __name__ == "__main__":
    result = current_model()
    if not result:
        sys.exit("cannot confirm the current codex model and effort")
    print(*result)
