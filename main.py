#!/usr/bin/env python3
"""One-line excuse for forgetting a birthday (make.fun entry)."""
import os

ENTRY = (
    "My calendar reminded me at 9, my phone at noon, and your mom at 6 "
    "— I assumed one of us had texted you, and all four of us chose confidence."
)


def clean(text):
    """Soft validation: one line, non-empty, within the 200-char gate."""
    try:
        line = " ".join(str(text).split())
    except Exception:
        line = ""
    if not line or len(line) > 200:
        return "I remembered three times and texted zero times."
    return line


def main():
    line = clean(ENTRY)
    print(line)
    for out in ("/output/entry.txt", "entry.txt"):
        try:
            parent = os.path.dirname(out)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(out, "w", encoding="utf-8") as fh:
                fh.write(line + "\n")
            os.chmod(out, 0o644)
            break
        except Exception:
            continue


if __name__ == "__main__":
    main()
