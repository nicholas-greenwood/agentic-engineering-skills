"""Report the model and effort only for an active, unambiguous Codex turn."""

import json
import os
import sys
from pathlib import Path
from uuid import UUID


def active_context(lines):
    turn = None
    current = None
    for line in lines:
        entry = json.loads(line)
        if entry["type"] == "event_msg":
            event = entry["payload"]
            if event["type"] == "task_started":
                turn, current = event.get("turn_id"), None
            elif event["type"] in ("task_complete", "turn_aborted", "thread_rolled_back"):
                turn, current = None, None
            elif event["type"] == "thread_settings_applied":
                settings = event["thread_settings"]
                if current != (settings.get("model"), settings.get("reasoning_effort")):
                    current = None
        elif entry["type"] == "turn_context":
            data = entry["payload"]
            current = None
            if turn and data.get("turn_id") == turn and data.get("model") and data.get("effort"):
                current = data["model"], data["effort"]
    return current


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
