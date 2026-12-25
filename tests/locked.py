"""Boot the checked-in configuration with its exact plugin revisions."""

import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]


def differences(expected, actual):
    return [
        f"{name}: expected {expected.get(name, 'missing')}, found {actual.get(name, 'missing')}"
        for name in sorted(expected.keys() | actual.keys())
        if expected.get(name) != actual.get(name)
    ]


def lock_differences(before, after):
    def describe(entry):
        return f"{entry['branch']}@{entry['commit']}" if entry else "missing"

    return [
        f"lockfile {name}: expected {describe(before.get(name))}, found {describe(after.get(name))}"
        for name in sorted(before.keys() | after.keys())
        if before.get(name) != after.get(name)
    ]


def manager_path(env):
    data = subprocess.check_output(
        ["nvim", "--headless", "-u", "NONE", "-i", "NONE",
         "-c", 'lua io.write(vim.fn.stdpath("data"))', "-c", "qa"],
        env=env, text=True, encoding="utf-8", timeout=30,
    )
    return Path(data.strip()) / "lazy/lazy.nvim"


def validate(home):
    config = home / "config/nvim"
    config.mkdir(parents=True)
    for name in ("init.lua", "lazy-lock.json"):
        shutil.copy(ROOT / name, config)
    shutil.copytree(ROOT / "lua", config / "lua")
    lock = config / "lazy-lock.json"
    original = json.loads(lock.read_text())
    expected = {k: v["commit"] for k, v in original.items()}
    env = {k: os.environ[k] for k in (
        "PATH", "SystemRoot", "WINDIR", "COMSPEC", "PATHEXT", "LANG",
        "TEMP", "TMP", "TMPDIR", "TERM", "CI",
    ) if k in os.environ}
    env.update(HOME=str(home), USERPROFILE=str(home),
               LOCALAPPDATA=str(home / "data"), APPDATA=str(home / "config"),
               GIT_TERMINAL_PROMPT="0")
    for key in ("config", "data", "state", "cache"):
        env[f"XDG_{key.upper()}_HOME"] = str(home / key)

    def run(*args):
        subprocess.run(args, check=True, cwd=home, env=env, timeout=300)

    lazy = manager_path(env)
    run("git", "clone", "--filter=blob:none", "--no-checkout",
        "https://github.com/folke/lazy.nvim.git", lazy)
    run("git", "-C", lazy, "checkout", "--detach", expected["lazy.nvim"])

    def boot():
        run("nvim", "--headless", "-i", "NONE", "-c",
            "lua dofile('check.lua')", "-c", "cquit 1")

        paths = json.loads((home / "plugins.json").read_text())
        actual = {}
        for name, path in paths.items():
            actual[name] = subprocess.check_output(
                ["git", "-C", path, "rev-parse", "HEAD"], env=env, text=True
            ).strip()
        errors = differences(expected, actual)
        errors.extend(lock_differences(original, json.loads(lock.read_text())))
        return paths, actual, errors

    paths, actual, errors = boot()
    if errors:
        print("\n".join(errors), flush=True)
        if expected.keys() != actual.keys():
            raise SystemExit("Plugin set differs")
        for name, commit in expected.items():
            if actual[name] != commit:
                run("git", "-C", paths[name], "checkout", "--detach", commit)
        shutil.copy(ROOT / lock.name, lock)
        _, _, remaining = boot()
        if remaining:
            raise SystemExit("After explicit checkout:\n" + "\n".join(remaining))
        raise SystemExit("Locked startup passed after explicit checkout, but installation drifted")
    print(f"Verified {len(actual)} plugin revisions")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as tmp:
        home = Path(tmp)
        shutil.copy(ROOT / "tests/check.lua", home)
        validate(home)
