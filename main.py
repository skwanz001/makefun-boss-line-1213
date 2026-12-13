"""One line to a boss, written to /output/entry.txt.

Angle chosen after brainstorming past the brief's saturated scenes
(2am ping, final_v7_REAL, the nephew, the stolen all-hands idea):
a newer ritual, the boss's public LinkedIn wisdom colliding with
his private Slack three minutes later. The timestamps do the work:
9:04 he protects weekends, 9:07 he spends one. Direct address,
one exact moment, and the closing question names the hypocrisy
without explaining the joke.
"""

import os

LINE = (
    "You posted 'protect your team's weekends' on LinkedIn Sunday at 9:04, "
    "then Slacked me 'quick deck?' at 9:07 \u2014 which one of you is my actual boss?"
)


def main():
    # Gate: UTF-8 text, 1..200 characters, not only whitespace.
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.strip() == LINE and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
