import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from locked import validate


class CandidateTest(unittest.TestCase):
    def test_fresh(self):
        self.assertEqual(self.exercise("fresh"), ["empty", "candidate"])

    def test_update(self):
        self.assertEqual(self.exercise("update"),
                         ["locked", "update", "update", "candidate"])

    def exercise(self, mode):
        events = []
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            lock = home / "config/nvim/lazy-lock.json"
            candidate = {"lazy.nvim": {"branch": "main", "commit": "new"}}

            def run(args, **kwargs):
                if args[0] != "nvim":
                    return
                if "Lazy! update" in args:
                    events.append("update")
                elif not lock.exists():
                    events.append("empty")
                elif json.loads(lock.read_text()) == candidate:
                    events.append("candidate")
                else:
                    events.append("locked")
                if events[-1] in ("update", "empty"):
                    lock.write_text(json.dumps(candidate))
                plugins = {name: item["commit"] for name, item in json.loads(lock.read_text()).items()}
                (home / "plugins.json").write_text(json.dumps(plugins))

            with patch("locked.subprocess.run", run), patch(
                "locked.subprocess.check_output", lambda args, **kw: args[2]
            ), patch("locked.manager_path", return_value=home / "lazy"), patch("builtins.print"):
                validate(home, mode)
        return events
