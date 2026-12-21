"""Exercise the public command in disposable directories with no live services."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


HERE = Path(__file__).resolve().parent
EXAMPLE = HERE / "example"


class Preview(unittest.TestCase):
    def invoke(self, action, expected=0, snapshot=None):
        run = subprocess.run(
            [sys.executable, "-B", str(HERE / "observe.py"), action, str(self.folder)],
            input=snapshot or "", capture_output=True, text=True, timeout=10,
        )
        self.assertEqual(run.returncode, expected, run.stdout + run.stderr)
        return json.loads(run.stdout)

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.folder = Path(temp.name)
        for name in ("packet.md", "intent-preview.md", "plan-preview.md"):
            (self.folder / name).write_bytes((EXAMPLE / name).read_bytes())
        self.packet = self.folder / "packet.md"
        self.plan = self.folder / "plan-preview.md"
        self.intent = self.folder / "intent-preview.md"
        self.entry = (EXAMPLE / "feedback-entry.md").read_bytes()
        self.feedback = self.folder / "feedback.md"
        self.snapshot = json.dumps(self.invoke("start"))
        self.feedback.write_bytes(self.entry)

    def check(self, code=0):
        return self.invoke("check", code, self.snapshot)

    def files(self):
        return {file.name: file.read_bytes() for file in self.folder.iterdir()}

    def test_preview_is_read_only_and_scoped(self):
        before = self.files()
        self.invoke("start")
        result = self.check()
        self.assertEqual(result["scope"], "preview structure only")
        self.assertEqual(result["result"], "covered")
        self.assertEqual(result["snapshot"]["issue"], "42")
        self.assertEqual(self.files(), before)

    def test_brief_has_decision_and_limits_without_builder_verdict(self):
        brief = self.invoke("brief")
        self.assertEqual(brief["packet"], json.loads(self.snapshot)["packet"])
        self.assertIn("confirmed success", brief["excerpts"]["Direction"])
        self.assertIn("Preview only", brief["excerpts"]["Authority and assurance"])
        self.assertNotIn("director reused", str(brief))

    def test_mixed_example_format_cannot_silently_drop_an_id(self):
        self.packet.write_bytes(self.packet.read_bytes().replace(b"- E2 ", b"- **E2** "))
        self.assertIn("distinct", self.invoke("start", 2)["reason"])

    def test_windows_line_endings_and_bom(self):
        for file in self.folder.iterdir():
            data = file.read_text(encoding="utf-8").replace("\n", "\r\n")
            file.write_bytes(data.encode("utf-8-sig"))
        self.feedback.rename(self.folder / "new.md")
        self.snapshot = json.dumps(self.invoke("start"))
        (self.folder / "new.md").rename(self.feedback)
        self.assertEqual(self.check()["result"], "covered")

    def test_success_then_failure_then_repair(self):
        good = self.plan.read_bytes()
        first = self.check()
        self.plan.write_bytes(b"".join(line for line in good.splitlines(True) if not line.startswith(b"| AC-42-2 |")))
        second = self.check(1)
        self.assertEqual(second["issues"], ["missing test row: AC-42-2"])
        self.assertNotEqual(first["outputs"], second["outputs"])
        self.plan.write_bytes(good)
        self.assertEqual(first["outputs"], self.check()["outputs"])

    def test_previous_attempt_does_not_count(self):
        self.snapshot = json.dumps(self.invoke("start"))
        self.feedback.write_bytes(self.entry + b"\n- E1 -> AC-42-1\n")
        self.assertIn("missing feedback example: E2", self.check(1)["issues"])

    def test_overwritten_feedback(self):
        self.snapshot = json.dumps(self.invoke("start"))
        self.feedback.write_bytes(b"replaced\n" + self.entry)
        self.assertIn("prior feedback changed", self.check(2)["reason"])

    def test_packet_changes_even_with_same_ids(self):
        self.packet.write_bytes(self.packet.read_bytes().replace(b"eleven", b"twelve"))
        self.assertIn("packet changed", self.check(2)["reason"])

    def test_no_baseline(self):
        self.assertEqual(self.invoke("check", 2, "{}")["result"], "blocked")

    def test_missing_plan(self):
        self.plan.unlink()
        self.assertIn("missing plan-preview.md", self.check(2)["reason"])

    def test_wrong_issue(self):
        self.intent.write_bytes(self.intent.read_bytes().replace(b"issue: 42", b"issue: 43"))
        self.assertIn("issue numbers", self.check(1)["issues"][0])

    def test_no_first_ticket(self):
        self.plan.write_bytes(self.plan.read_bytes().replace(b"| 1 |", b"| 2 |"))
        self.assertIn("missing first ticket", self.check(1)["issues"])

    def test_unmapped_criterion(self):
        self.intent.write_bytes(self.intent.read_bytes().replace(
            b"## Out of scope", b"- **AC-42-3** Unexpected addition\n\n## Out of scope"))
        self.assertIn("missing feedback criterion: AC-42-3", self.check(1)["issues"])

    def test_malformed_packet(self):
        self.packet.write_bytes(self.packet.read_bytes().replace(b"- E2 ", b"- E1 "))
        self.assertIn("distinct", self.invoke("start", 2)["reason"])

    def test_weak_plan_is_a_semantic_blind_spot(self):
        self.plan.write_bytes(self.plan.read_bytes().replace(
            b"Reject deletion and observe error, page two and row eleven", b"Only assert response status"))
        self.assertIn(b"Only assert", self.plan.read_bytes())
        self.assertEqual(self.check()["result"], "covered")


if __name__ == "__main__":
    unittest.main()
