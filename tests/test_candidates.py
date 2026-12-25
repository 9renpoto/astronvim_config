import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from locked import validate


class CandidateTest(unittest.TestCase):
    def test_fresh(self):
        self.assertEqual(self.exercise("fresh"), ["empty", "candidate"])

    def test_sync_without_locked_gate(self):
        self.assertEqual(self.exercise("sync"),
                         ["sync", "sync", "candidate"])

    def test_sync_rejects_leftovers(self):
        with self.assertRaisesRegex(SystemExit, "cleanup"):
            self.exercise("sync", clean=False)

    def test_categories(self):
        from locked import categories
        result = categories({"a": 1, "b": 1, "c": 1, "d": 1},
                            {"a": 1, "b": 2, "d": 1, "e": 1}, {"d"})
        self.assertEqual(result, {"Added": ["e"], "Updated": ["b"], "Removed": ["c"],
                                  "Disabled": ["d"], "Unchanged": ["a"]})

    def test_disabled_lock_entry_is_optional(self):
        self.exercise("locked", inactive=True)

    def test_stale_lock_entry_fails(self):
        with self.assertRaisesRegex(SystemExit, "Plugin set differs"):
            self.exercise("locked")

    def exercise(self, mode, clean=True, inactive=False):
        events = []
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            lock = home / "config/nvim/lazy-lock.json"
            candidate = {"lazy.nvim": {"branch": "main", "commit": "new"}}

            def run(args, **kwargs):
                if args[0] != "nvim":
                    return
                if "Lazy! sync" in args:
                    if not events:
                        self.assertTrue(lock.exists())
                        self.assertTrue((home / "obsolete-test-plugin").is_dir())
                        if clean:
                            (home / "obsolete-test-plugin").rmdir()
                    events.append("sync")
                elif not lock.exists():
                    events.append("empty")
                elif json.loads(lock.read_text()) == candidate:
                    events.append("candidate")
                else:
                    events.append("locked")
                if events[-1] in ("sync", "empty"):
                    lock.write_text(json.dumps(candidate))
                plugins = {name: item["commit"] for name, item in json.loads(lock.read_text()).items()}
                disabled = []
                if mode == "locked":
                    name = next(iter(plugins))
                    del plugins[name]
                    if inactive:
                        disabled.append(name)
                (home / "inactive.json").write_text(json.dumps(disabled))
                (home / "plugins.json").write_text(json.dumps(plugins))

            with patch("locked.subprocess.run", run), patch(
                "locked.subprocess.check_output", lambda args, **kw: args[2]
            ), patch("locked.manager_path", return_value=home / "lazy"), patch("builtins.print"):
                validate(home, mode)
        return events
