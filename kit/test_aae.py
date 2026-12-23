import contextlib
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

import aae


class Pilot(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve() / "pilot fixture"
        subprocess.run(["git", "init", "-q", str(self.root)], check=True)
        self.write(".gitignore", "spikes/**/output/\n")
        for paths in aae.REQUIRED.values():
            for name in paths:
                self.write(name + "example.md" if name.endswith("/") else name, "native")

    def write(self, name, body):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(body if isinstance(body, bytes) else body.encode())

    def install(self):
        for item in aae.PILOT:
            self.write(".claude/skills/" + item, (aae.SOURCE / "pilot" / item).read_bytes())

    def snapshot(self):
        return {p.relative_to(self.root): (p.stat().st_mtime_ns, p.read_bytes() if p.is_file() else None)
                for p in self.root.rglob("*")}

    def check(self, command, expected, *args):
        before = self.snapshot()
        result = subprocess.run(
            [sys.executable, "-B", aae.__file__, command, "--target", str(self.root / "docs"),
             "--non-interactive", *args], capture_output=True, text=True, timeout=15)
        self.assertEqual(before, self.snapshot())
        output = result.stdout + result.stderr
        self.assertEqual(expected, result.returncode, output)
        return output

    def plan(self, expected, *args):
        return self.check("init", expected, "--dry-run", "--profile", "pilot", *args)

    def test_clean_checkout(self):
        report = self.plan(0)
        self.assertIn("3 create, 0 match, 0 conflict", report)
        self.assertIn("Remote configured: no", report)
        self.assertIn("Preview file checks: blocked", self.check("doctor", 1))

    def test_matches_without_delivery(self):
        self.install()
        self.assertIn("0 create, 3 match, 0 conflict", self.plan(0))
        self.assertIn("Delivery only: missing", self.check("doctor", 0))

    def test_conflict(self):
        self.install()
        name = ".claude/skills/architecture-loop/LOOP.md"
        self.write(name, "custom")
        for report in (self.plan(1), self.check("doctor", 1)):
            self.assertIn("1 conflict", report)
            self.assertIn(str(self.root / name), report)

    def test_missing_native(self):
        self.install()
        (self.root / aae.DIRECTOR).unlink()
        self.assertIn(aae.DIRECTOR, self.check("doctor", 1))
        self.assertIn("Plan: blocked", self.plan(1))

    def test_notes_not_ignored(self):
        self.write(".gitignore", "")
        self.assertIn("local pilot notes", self.plan(1))

    def test_tracked_note(self):
        self.write("spikes/aae/output/1/packet.md", "old")
        subprocess.run(["git", "-C", str(self.root), "add", "-f", "spikes"], check=True)
        self.assertIn("local pilot notes", self.plan(1))

    def test_overrides(self):
        self.write("package.json", '{"name":"other"}')
        self.assertIn("--project", self.plan(2))
        self.assertIn('"project": "fixture"', self.plan(0, "--project", "fixture"))
        self.write(aae.SETTINGS, '{"project":"custom","observer":"disabled"}')
        report = self.plan(0)
        self.assertIn('"project": "custom"', report)
        self.assertNotIn("Optional observer", report)

    def test_interactive(self):
        self.write("package.json", '{"name":"other"}')
        with patch.object(sys.stdin, "isatty", return_value=True), \
             patch("builtins.input", return_value="picked"), \
             contextlib.redirect_stdout(io.StringIO()):
            args = type("Options", (), dict(project=None, non_interactive=False))
            self.assertEqual("picked", aae.configuration(self.root, args)["project"])

    def test_invalid_settings(self):
        for data in ({"schema": 2}, {"schema": True}, {"director": "../other"},
                     {"defaultMode": "run"}, {"install": True}):
            with self.subTest(data=data):
                self.write(aae.SETTINGS, json.dumps(data))
                self.assertIn("unsupported", self.plan(2))
        self.write(aae.SETTINGS, '{"schema":1,"schema":1}')
        self.assertIn("duplicate setting", self.plan(2))

    def test_duplicate_and_escape(self):
        with contextlib.redirect_stdout(io.StringIO()), \
             patch.object(aae, "PILOT", aae.PILOT + aae.PILOT):
            with self.assertRaisesRegex(ValueError, "duplicate destination"):
                aae.inventory(self.root)
        for path in ("../x", "dir/../x", "C:/x", "/root", "dir\\x"):
            with self.assertRaises(ValueError):
                aae.local(self.root, path)

    def test_redirected_destination(self):
        outside = self.root.parent / "outside"
        outside.mkdir()
        link = self.root / ".claude/skills/architecture-loop"
        if os.name == "nt":
            subprocess.run(["cmd.exe", "/d", "/c", "mklink", "/J", str(link), str(outside)],
                           check=True, stdout=subprocess.PIPE)
        else:
            link.symlink_to(outside, target_is_directory=True)
        with self.assertRaisesRegex(ValueError, "link or reparse"):
            aae.inventory(self.root)
        self.assertFalse(list(outside.iterdir()))

    def change(self, command="init", expected=0, *args):
        extra = ["--profile", "pilot"] if command == "init" else []
        result = subprocess.run(
            [sys.executable, "-B", aae.__file__, command, "--target", str(self.root),
             "--non-interactive", "--apply", *extra, *args],
            capture_output=True, text=True, timeout=20)
        output = result.stdout + result.stderr
        self.assertEqual(expected, result.returncode, output)
        return output

    def contents(self):
        return {name: data for name, (_, data) in self.snapshot().items()}

    def test_clean_round_trip(self):
        self.write("spikes/aae/output/1/feedback.md", "preserve")
        before = self.contents()
        self.change("init", 0, "--project", "Demo")
        record = aae.read_record(self.root)
        self.assertTrue(all(x["owner"] == "kit" for x in record["files"].values()))
        self.assertIn('"project": "Demo"', self.check("doctor", 0))
        installed = self.snapshot()
        self.assertIn("No changes", self.change())
        self.assertEqual(installed, self.snapshot())
        self.assertIn("REMOVE", self.check("rollback", 0, "--dry-run"))
        self.change("rollback")
        after = self.contents()
        self.assertIn(Path(aae.SETTINGS), after)
        for key in (Path(aae.SETTINGS), Path(aae.SETTINGS).parent):
            after.pop(key)
        self.assertEqual(before, after)
        self.assertIn("Nothing to remove", self.change("rollback"))

    def test_existing_external_and_settings(self):
        self.install()
        self.write(aae.SETTINGS, '{"observer":"disabled","project":"Mine"}')
        original = self.contents()
        self.assertNotIn("Optional observer", self.change())
        self.assertTrue(all(e["owner"] == "external" for e in
                            aae.read_record(self.root)["files"].values()))
        self.change()
        self.change("rollback")
        self.assertEqual(original, self.contents())

    def test_mixed_ownership(self):
        self.install()
        first, second, third = [self.root / p for p in aae.DESTINATIONS]
        second.unlink()
        self.change()
        self.change()
        first.write_bytes(b"external changes")
        self.change("rollback")
        self.assertEqual(first.read_bytes(), b"external changes")
        self.assertFalse(second.exists())
        self.assertTrue(third.exists())

    def test_modified_owned_file(self):
        self.change()
        path = self.root / aae.DESTINATIONS[-1]
        path.write_bytes(b"keep this edit")
        before = self.snapshot()
        self.change("init", 1)
        self.assertIn("preserved", self.change("rollback", 2))
        self.assertEqual(before, self.snapshot())

    def test_same_bytes_replacement(self):
        self.change()
        path = self.root / aae.DESTINATIONS[0]
        path.rename(path.with_suffix(".old"))
        path.write_bytes(path.with_suffix(".old").read_bytes())
        self.assertIn("preserved", self.change("rollback", 2))
        self.assertTrue(path.exists())

    def test_invalid_record(self):
        self.change()
        record = aae.read_record(self.root)
        record["files"]["../foreign"] = record["files"].pop(aae.DESTINATIONS[0])
        self.write(aae.RECORD, aae.receipt(record))
        before = self.snapshot()
        self.change("rollback", 2)
        self.assertEqual(before, self.snapshot())

    def test_partial_failure_and_recovery(self):
        original = os.link
        def interrupt(src, dest):
            if dest == self.root / aae.DESTINATIONS[1]:
                raise OSError("injected interruption")
            original(src, dest)
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()), \
             patch.object(os, "link", interrupt), patch.object(sys, "argv", [
                 "aae", "init", "--profile", "pilot", "--target", str(self.root), "--apply"]):
            self.assertEqual(aae.main(), 2)
        self.assertEqual("pending", aae.read_record(self.root)["phase"])
        self.assertTrue((self.root / aae.DESTINATIONS[0]).exists())
        self.assertIn("unfinished", self.change("init", 2))
        self.change("rollback")
        self.assertFalse(any((self.root / p).exists() for p in aae.DESTINATIONS))
        self.assertFalse((self.root / aae.RECORD).exists())
        self.change()
        self.check("doctor", 0)

    def test_plan_race(self):
        plan = {}
        with contextlib.redirect_stdout(io.StringIO()):
            aae.inventory(self.root, plan)
        self.write(aae.DESTINATIONS[1], "concurrent edit")
        before = self.snapshot()
        with self.assertRaisesRegex(ValueError, "appeared"):
            aae.install(self.root, {}, plan, "test", None)
        self.assertEqual(before, self.snapshot())

    def test_blocked_apply(self):
        self.write(aae.DESTINATIONS[-1], "custom")
        before = self.snapshot()
        self.change("init", 1)
        self.assertEqual(before, self.snapshot())

    def test_tracked_deletion(self):
        self.install()
        subprocess.run(["git", "-C", str(self.root), "add", ".claude"], check=True)
        (self.root / aae.DESTINATIONS[0]).unlink()
        before = self.snapshot()
        self.assertIn("tracked deletion", self.plan(1))
        self.assertIn("tracked deletion", self.change("init", 1))
        self.assertEqual(before, self.snapshot())

    def test_changed_ownership_record(self):
        self.install()
        self.change()
        data = json.loads((self.root / aae.RECORD).read_bytes())
        data["files"][aae.DESTINATIONS[0]]["owner"] = "kit"
        self.write(aae.RECORD, json.dumps(data))
        before = self.snapshot()
        self.assertIn("invalid installation record", self.change("rollback", 2))
        self.assertEqual(before, self.snapshot())

    def test_clean_commit(self):
        def git(*args):
            return subprocess.check_output(["git", "-C", str(self.root), "-c",
                "user.name=Kit fixture", "-c", "user.email=fixture@example.invalid",
                "-c", "commit.gpgSign=false", "-c", "core.hooksPath=none", *args])

        git("add", ".")
        git("commit", "-qm", "Native pilot prerequisites")
        self.assertEqual(git("status", "--porcelain"), b"")
        self.assertIn("3 create", self.plan(0))
        self.change()
        self.check("doctor", 0)
        self.assertIn("No changes", self.change())
        self.change("rollback")
        self.assertEqual(git("status", "--porcelain"), b"")

    def test_modes_exclusive(self):
        self.assertIn("not allowed", self.plan(2, "--apply"))

    def test_remote_redacted(self):
        subprocess.run(["git", "-C", str(self.root), "remote", "add", "origin",
                        "https://secret.invalid/repo"], check=True)
        report = self.plan(0)
        self.assertIn("Remote configured: yes", report)
        self.assertNotIn("secret.invalid", report)


if __name__ == "__main__":
    unittest.main()
