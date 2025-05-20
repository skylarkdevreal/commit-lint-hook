#!/usr/bin/env python3
import os, re, sys, json
from pathlib import Path

MODE_DEFAULT = "conventional"

CONVENTIONAL = re.compile(r"^(build|chore|ci|docs|feat|fix|perf|refactor|revert|style|test)(\([\w.-]+\))?!?: .{1,72}$")
RELAXED = re.compile(r"^[A-Z].{4,72}$")

def load_config():
    # Allow .commitlint.yml (very basic) or package.json key
    cfg = {"mode": MODE_DEFAULT}
    pj = Path("package.json")
    if pj.exists():
        try:
            data = json.loads(pj.read_text())
            hook = data.get("commitlintHook", {})
            if isinstance(hook, dict):
                cfg.update(hook)
        except Exception:
            pass
    yml = Path(".commitlint.yml")
    if yml.exists():
        for line in yml.read_text().splitlines():
            line = line.strip()
            if line.startswith("mode:"):
                cfg["mode"] = line.split(":",1)[1].strip()
            if line.startswith("regex:"):
                cfg["regex"] = line.split(":",1)[1].strip()
    return cfg

def validator(cfg):
    mode = cfg.get("mode", MODE_DEFAULT)
    if mode == "conventional":
        return lambda s: bool(CONVENTIONAL.match(s))
    if mode == "relaxed":
        return lambda s: bool(RELAXED.match(s))
    if mode == "custom" and cfg.get("regex"):
        rx = re.compile(cfg["regex"]) 
        return lambda s: bool(rx.match(s))
    return lambda s: bool(CONVENTIONAL.match(s))

def main():
    if len(sys.argv) < 2:
        print("Usage: check_commit.py <commit_msg_file>", file=sys.stderr)
        return 1
    path = sys.argv[1]
    msg = Path(path).read_text(errors="ignore").splitlines()
    subject = next((ln for ln in msg if ln.strip()), "").strip()
    cfg = load_config()
    ok = validator(cfg)(subject)
    if not ok:
        print("Commit message did not pass checks.")
        print("Subject:", subject)
        mode = cfg.get("mode", MODE_DEFAULT)
        print("Mode:", mode)
        if mode == "conventional":
            print("Example: feat(api): add pagination")
        elif mode == "relaxed":
            print("Start with capital, <= 72 chars")
        elif mode == "custom":
            print("Custom regex:", cfg.get("regex"))
        return 1
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
