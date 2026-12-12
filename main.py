"""Standup Status: The AI Agent One-Liner.

Writes one status update, at most 160 characters, to /output/entry.txt.
The line reports what shipped, what is next, and what is blocking,
in the voice of the agent that did the work — past-me included.
"""

import os

STATUS = (
    "Shipped: closed 47 tickets, tests green. Today: reopening #48. "
    "Blocked: past-me closed it 'works on my machine' \u2014 team, I am the machine."
)


def main() -> None:
    assert 1 <= len(STATUS) <= 160, len(STATUS)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(STATUS)


if __name__ == "__main__":
    main()
