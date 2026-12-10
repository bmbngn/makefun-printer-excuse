#!/usr/bin/env python3
"""The Printer Excuse Open (make.fun entry).

The program writes one excuse line to /output/entry.txt: why the
printer never works exactly when you need it most. Gate: at most 160
characters, one spoken line, no setup and no explaining afterwards.

How the line was chosen
-----------------------
Drafts considered and set aside:
  * Paper jams, toner, and error codes -- the stock material the brief
    explicitly asks to leave behind.
  * "The printer has boundaries" -- a decent personification, but it
    reads like a slogan rather than something blurted at the machine.
  * A protest over forty pages of unread meeting agendas -- good
    grievance, slightly editorial for a spoken excuse.
  * The lunch menu -- chosen. It opens with evidence, not a claim: the
    machine demonstrably works, because it just produced two hundred
    copies of the least important document in the building. That proof
    is what makes the excuse sting -- the failure is not mechanical,
    it is a judgement call, and your deadline lost to lunch. The final
    clause personifies the printer as a sceptic rather than a broken
    appliance, which is the fresh angle: it does not malfunction at the
    worst moment, it declines to believe the moment is real.
"""

import os

ENTRY = (
    "The printer just spat out 200 copies of the lunch menu, so the "
    "machine works fine \u2014 it simply doesn't believe in your deadline."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

# Revision (coordinator review, 10 Dec 2026): the 200 lunch menus prove the
# machine works, which is what makes the deadline line land. Checked the
# 160-char gate; no trim needed.
