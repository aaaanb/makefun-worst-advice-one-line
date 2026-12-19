#!/usr/bin/env python3
"""Entry generator: One Line - The Worst Advice You Ever Actually Followed."""

import os
from pathlib import Path

LINE = (
    "I followed 'never look back' while reversing, "
    "and my bumper paid tuition for that life lesson."
)
MAX_CHARS = 140


def validate(line: str) -> None:
    if "\n" in line or "\r" in line:
        raise ValueError("the entry has to stay on one line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"the entry is over {MAX_CHARS} characters")
    if line != line.strip():
        raise ValueError("the entry has stray surrounding whitespace")


def pick_output_folder() -> Path:
    from_env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if from_env:
        return Path(from_env)
    sandbox = Path("/output")
    if sandbox.is_dir() and os.access(sandbox, os.W_OK):
        return sandbox
    return Path(__file__).resolve().parent / "output"


def main() -> None:
    validate(LINE)
    folder = pick_output_folder()
    folder.mkdir(parents=True, exist_ok=True)
    destination = folder / "entry.txt"
    destination.write_text(LINE + "\n", encoding="utf-8")
    try:
        destination.chmod(0o644)
    except OSError:
        pass  # permissions are best-effort in the sandbox
    print(LINE)


if __name__ == "__main__":
    main()
