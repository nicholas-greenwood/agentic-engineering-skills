import json
import unittest

from current_model import active_context


def event(kind, **fields):
    return json.dumps({"type": "event_msg", "payload": {"type": kind, **fields}})


def context(effort):
    return json.dumps({"type": "turn_context", "payload": {"turn_id": "1", "model": "astra", "effort": effort}})


def settings(model, effort):
    return event("thread_settings_applied", thread_settings={"model": model, "reasoning_effort": effort})


class WriterEligibilityTest(unittest.TestCase):
    def setUp(self):
        self.active = [event("task_started", turn_id="1"), context("high")]

    def test_ended_or_replaced_turn_cannot_qualify_a_writer(self):
        for change in ("task_complete", "turn_aborted", "thread_rolled_back"):
            with self.subTest(change=change):
                self.assertIsNone(active_context([*self.active, event(change, turn_id="1")]))
        next_turn = [*self.active, event("task_started", turn_id="2")]
        self.assertIsNone(active_context(next_turn))
        self.assertIsNone(active_context([*next_turn, context("high")]))

    def test_changed_settings_require_fresh_confirmation(self):
        self.assertEqual(active_context([*self.active, settings("astra", "high")]), ("astra", "high"))
        self.assertIsNone(active_context([*self.active, settings("sol", "high")]))
        downgrade = [*self.active, settings("astra", "medium")]
        self.assertIsNone(active_context(downgrade))
        self.assertEqual(active_context([*downgrade, context("medium")]), ("astra", "medium"))
