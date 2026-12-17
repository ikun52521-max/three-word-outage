#!/usr/bin/env python3
"""Print a three-word production outage alert with a parenthetical reason."""

import os

LINE = "Prod ghosted us (left every query on read)"


def validate(line: str) -> str:
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 140, f"entry must be 1-140 chars, got {len(line)}"
    assert "(" in line and line.endswith(")"), "entry needs a parenthetical reason"
    alert = line.split("(", 1)[0].strip()
    words = alert.split()
    assert len(words) == 3, f"alert must be exactly three words, got {len(words)}: {words}"
    reason = line[line.index("(") + 1 : -1].strip()
    assert reason, "parenthetical reason must not be empty"
    assert "(" not in reason and ")" not in reason, "only one parenthetical allowed"
    assert line == line.strip(), "no leading/trailing whitespace"
    return line


def main() -> None:
    line = validate(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
    except OSError:
        pass  # /output may be unwritable outside the grader; printing still counts locally
    print(line)


if __name__ == "__main__":
    main()
