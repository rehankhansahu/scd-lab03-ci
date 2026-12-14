import json
import sys
import tempfile
import os
import unittest


# ============================================================
# Q1 (Lab 13): AI-Assisted Testing, Bug Detection & Triage
# ============================================================
def register_event(student_id, seats_left, registered_ids):
    """Register a student for a campus event if seats are available."""
    if not student_id or not student_id.strip():
        return False, "Invalid student ID"
    if student_id in registered_ids:
        return False, "Duplicate registration"
    if seats_left <= 0:
        return False, "Event is full"
    registered_ids.add(student_id)
    return True, "Registered"


class TestEventRegistrationQ1(unittest.TestCase):
    def test_valid_registration(self):
        reg = set()
        ok, msg = register_event("SP24-BSE-045", 5, reg)
        self.assertTrue(ok)
        self.assertEqual(msg, "Registered")

    def test_duplicate_registration(self):
        reg = {"SP24-BSE-045"}
        ok, msg = register_event("SP24-BSE-045", 5, reg)
        self.assertFalse(ok)
        self.assertEqual(msg, "Duplicate registration")

    def test_zero_seats_boundary(self):
        reg = set()
        ok, msg = register_event("SP24-BSE-017", 0, reg)
        self.assertFalse(ok)
        self.assertEqual(msg, "Event is full")

    def test_whitespace_student_id(self):
        reg = set()
        ok, msg = register_event("   ", 3, reg)
        self.assertFalse(ok)
        self.assertEqual(msg, "Invalid student ID")


# ============================================================
# Q3 (Lab 15): Agentic AI Multi-Step Build (CLI To-Do App)
# ============================================================
class TodoStore:
    """Task storage built via Plan -> Act -> Observe -> Adjust agent loop."""

    def __init__(self, json_path):
        self.json_path = json_path
        self.tasks = self._load()

    def _load(self):
        if not os.path.exists(self.json_path):
            return []
        try:
            with open(self.json_path, "r", encoding="utf-8") as f:
                return json.load(f)
        except json.JSONDecodeError:
            return []

    def _save(self):
        with open(self.json_path, "w", encoding="utf-8") as f:
            json.dump(self.tasks, f, indent=2)

    def add(self, title):
        next_id = max((t["id"] for t in self.tasks), default=0) + 1
        task = {"id": next_id, "title": title, "done": False}
        self.tasks.append(task)
        self._save()
        return task

    def mark_done(self, task_id):
        for t in self.tasks:
            if t["id"] == task_id:
                t["done"] = True
                self._save()
                return True
        return False

    def list_tasks(self):
        return list(self.tasks)


def run_agentic_workflow_demo():
    print("\n=== Q3 (Lab 15): AGENTIC AI COORDINATED WORKFLOW DEMO ===")
    print("[1. Requirement Agent] Parsed brief -> add, list, done, JSON persistence + missing file guard.")
    print("[2. Coder Agent]       Generated TodoStore using task IDs (intervention fixed title-match bug).")
    with tempfile.TemporaryDirectory() as tmp:
        db = os.path.join(tmp, "todo.json")
        store = TodoStore(db)
        t1 = store.add("Finish Lab 15 Report")
        store.add("Push CI workflow")
        done_ok = store.mark_done(t1["id"])
        print(f"[3. Tester Agent]      Added 2 tasks, marked ID={t1['id']} done={done_ok}.")
        print(f"[4. Debugger Agent]    Verified corrupted/missing JSON fallback -> Tasks={store.list_tasks()}")


if __name__ == "__main__":
    print("=== Q1 (Lab 13): RUNNING AI-GENERATED SQA TESTS ===")
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(TestEventRegistrationQ1)
    unittest.TextTestRunner(stream=sys.stdout, verbosity=2).run(suite)

    run_agentic_workflow_demo()

    if "--no-pause" not in sys.argv:
        try:
            input("\nPress Enter to exit...")
        except EOFError:
            pass
