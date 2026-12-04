"""Resolve the free-calls spec and reject updates to the unused root pointer."""
import os
import subprocess
from pathlib import Path

CANONICAL = "docs/free-calls/CURRENT-BATCH"

def resolve(root, explicit="", event="", changed=()):
    root = Path(root)
    changed = set(changed)
    if event == "push" and "CURRENT-BATCH" in changed and CANONICAL not in changed:
        raise ValueError("Unused root CURRENT-BATCH changed; update docs/free-calls/CURRENT-BATCH in the fire commit")
    chosen = explicit.strip()
    if not chosen:
        chosen = (root / CANONICAL).read_text(encoding="utf-8").strip()
    if not chosen or "\n" in chosen or "\r" in chosen:
        raise ValueError("Spec path must be one nonempty line")
    path = root / chosen
    if not path.is_file():
        raise ValueError("Spec file does not exist: " + chosen)
    if not path.resolve().is_relative_to(root.resolve()):
        raise ValueError("Spec path must remain inside the checkout")
    return chosen

def main():
    changed = []
    if os.environ.get("GITHUB_EVENT_NAME") == "push":
        before = os.environ.get("PUSH_BEFORE", "")
        after = os.environ.get("GITHUB_SHA", "")
        if not before or set(before) == {"0"}:
            raise ValueError("Push requires an existing comparison base")
        changed = subprocess.check_output(
            ["git", "diff", "--name-only", before, after], text=True).splitlines()
    spec = resolve(".", os.environ.get("EXPLICIT_SPEC", ""),
                   os.environ.get("GITHUB_EVENT_NAME", ""), changed)
    print("Using spec: " + spec)
    with open(os.environ["GITHUB_ENV"], "a", encoding="utf-8") as out:
        out.write("SPEC_PATH=" + spec + "\n")

if __name__ == "__main__":
    main()
