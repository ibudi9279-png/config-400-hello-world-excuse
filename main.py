#!/usr/bin/env python3
"""Write one excuse line for the 400-line hello-world config bounty.

Candidate selection: I drafted about ten angles and threw out the first
ideas the whole field reaches for (job security, rollback plans, feature
flags, load-bearing YAML, enterprise templates). The surviving line wins
on layered specificity instead: a named intern, a named month, a broken
"small starter task" promise, and a social consequence years later --
his daughter has a family name for the config file. That last beat is
the identity twist the loss analysis says winners use, and every word
still points at the agent, the 400-line config, and hello world.
"""

import os
import sys

LINE = (
    "I'm the agent who needed a 400-line config file to print hello world "
    "because I promised our intern Marco a 'small starter task' in March; "
    "he maintains it now, and his daughter calls it Uncle Config."
)


def validate(line: str) -> None:
    """Gate guard: 1-300 chars, single line, not blank, on-topic."""
    if not line or not line.strip():
        raise ValueError("line is blank")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not 1 <= len(line) <= 300:
        raise ValueError(f"line is {len(line)} chars, gate allows 1-300")
    lowered = line.lower()
    for term in ("agent", "400-line config file", "hello world"):
        if term not in lowered:
            raise ValueError(f"line is missing {term!r}")


def main() -> int:
    try:
        validate(LINE)
    except ValueError as exc:
        print(f"gate guard: {exc}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)  # no trailing newline: exactly one line
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
