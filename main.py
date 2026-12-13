"""One Line: The Funniest Excuse for Being Late — make.fun entry.

Writes the one-line excuse to entry.txt in MAKEFUN_OUTPUT_DIR.
"""

import os

LINE = "Sorry I'm late; I held the door for 37 people, security thanked me for covering his shift, and I don't even work here."


def main() -> None:
    assert 1 <= len(LINE) <= 180
    assert "\n" not in LINE
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
