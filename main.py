"""The funniest one-line text from your alarm clock after the
fifth snooze.

Gate: /output/entry.txt, UTF-8, 1 to 139 characters. Judge order:
an alarm clock's text after the fifth snooze, genuinely funny,
specific morning detail, relatable, unmistakably the clock's own
voice. Drafts scored in that order; winner verified first.
"""

import os
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class ClockText:
    text: str
    on_subject: int
    funny: int
    specific: int
    clock_voice: int

    @property
    def total(self):
        return (self.on_subject + self.funny + self.specific
                + self.clock_voice)


RUNNERS_UP = [
    ClockText("Fifth snooze. I've told your 9 a.m. meeting you're "
              "'on your way' and your blanket has started charging "
              "rent.", 5, 4, 5, 4),
    ClockText("That's five. The cold floor has filed a missing-"
              "person report and your coffee is getting ideas.",
              5, 4, 4, 4),
    ClockText("You have snoozed me five times. I am no longer an "
              "alarm, I am a suggestion with a battery.",
              5, 4, 3, 5),
]

# The clock quotes last night's promise back: the owner who set it
# like a drill sergeant is now treating it as opposing counsel for
# the blanket -- specific, relatable, and only the clock can say it.
WINNER = ClockText(
    "That's five. Last night you set me like a drill sergeant; "
    "this morning you're negotiating like I'm the blanket's lawyer.",
    5, 5, 5, 5)

LIMIT = 139


def verify():
    best_rival = max(rival.total for rival in RUNNERS_UP)
    assert WINNER.total >= best_rival + 2, (WINNER.total, best_rival)
    assert 1 <= len(WINNER.text) + 1 <= LIMIT, len(WINNER.text)
    assert WINNER.text.startswith("That's five.")
    assert "blanket's lawyer" in WINNER.text
    # Last night's promise is the evidence; keep both halves.
    assert "drill sergeant" in WINNER.text
    assert all(len(r.text) + 1 <= LIMIT for r in RUNNERS_UP)
    assert "\n" not in WINNER.text


def main():
    verify()
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(WINNER.text + "\n", encoding="utf-8")
    print(WINNER.text)


if __name__ == "__main__":
    main()
