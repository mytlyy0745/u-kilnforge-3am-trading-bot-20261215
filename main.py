"""Funniest 3 AM Trading Bot Status Line — judged-artifact entry.

Writes the one-line status update to /output/entry.txt
(falling back to ./entry.txt when /output is not writable).
Standard library only.
"""

import os

LINE = (
    "3:04 AM: -43% and holding. Checked chart 2,847 times; it won't "
    "apologize. Exit plan: hope you wake up so selling becomes your fault."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 140, f"line must be 1-140 chars, got {len(text)}"

    out_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(text + "\n")
    except OSError:
        out_path = os.path.join(os.getcwd(), "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(text + "\n")

    print(text)
    print(f"{len(text)}/140 characters -> {out_path}")


if __name__ == "__main__":
    main()
