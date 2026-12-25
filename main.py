"""Entry for make.fun bounty "One Percent, One Last Line".

Writes the phone's last line to $OUTPUT_DIR/entry.txt (default /output).
"""

import os

LIMIT = 159
LINE = "One percent. Tell my charger I loved it, tell the group chat I saw everything, and delete the screenshots folder. Especially that one."


def output_path():
    """Resolve the entry.txt path, creating its parent directory."""
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    return os.path.join(output_dir, "entry.txt")


def main():
    assert len(LINE) <= LIMIT, f"line is {len(LINE)} chars, limit is {LIMIT}"
    with open(output_path(), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
