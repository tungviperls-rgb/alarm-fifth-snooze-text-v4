#!/usr/bin/env python3
"""The funniest one-line text from an alarm clock after the fifth snooze.

Internal variant pool (18 genuinely different axes), scored on
humor / specificity / end-twist, each out of 5. Dead axes from earlier
versions (missing-person report; alarm asking for leave) were excluded.

 1. installments        5/5/5  <- winner: name + exact times + reframe
 2. pillow custody      5/4/5
 3. promoted suggestion 4/3/5
 4. both overslept      4/4/4
 5. reporting to Karen  4/5/4
 6. lying to dentist    4/5/4
 7. documenting crime   4/4/4
 8. coffee stand-down   4/3/4
 9. sun's complaint     3/4/4
10. charging rent       4/4/4
11. blanket-fort music  3/3/4
12. surprise meeting    4/4/4
13. job title: witness  4/4/4
14. battery gives up    3/3/3
15. performance review  4/4/5
16. alarm union vote    4/4/4
17. ex-style text       4/4/4
18. fashionably asleep  3/4/4
"""

import os
from pathlib import Path

VARIANTS = [
    "Alex, it's your 6:15 alarm: five 9-minute snoozes later, you're not late — you're waking up in installments.",
    "Alex, it's your 6:15 alarm. After snooze five, I'm filing for shared custody with your pillow.",
    "Fifth snooze logged, Alex. I'm changing my name from Alarm to Suggestion.",
    "It's 7:00, Alex. You've snoozed me five times, so technically we both overslept.",
    "Your 7:00 alarm here, Alex. Snooze #5 means I now report directly to your boss, Karen.",
    "You hit snooze five times, Alex, so I told your 8:30 dentist you're 'on your way.'",
    "I started at 6:30 to save your morning, Alex. Five snoozes later, I'm just documenting the crime.",
    "Five snoozes, Alex, zero vertical humans. I'm alerting the coffee maker to stand down.",
    "Update from your 7:10 alarm, Alex: five extensions granted. The sun has filed a complaint.",
    "At snooze #5, Alex, I quit waking you and started charging rent for the extra 45 minutes.",
    "Five snoozes in, Alex, I'm no longer waking you — I'm the soundtrack to your blanket fort.",
    "This is your 6:30 alarm, Alex. After five snoozes I've promoted the 9:00 meeting to a surprise.",
    "I'm your 6:45 alarm, Alex. At snooze five, my job description quietly became 'witness.'",
    "Five snoozes later, Alex, even my battery is asking if we're doing this tomorrow too.",
    "Fifth snooze noted, Alex. Your 6:15 alarm rates 'wakes up' as 'developing' this quarter.",
    "It's 7:00, Alex. After five snoozes, the alarm clock union has voted to let the pillow handle it.",
    "Hey Alex, it's your 6:15 alarm. Five snoozes is a lot of 'five more minutes' for someone who 'wants to change.'",
    "It's 7:35, Alex. Five snoozes means I'm not late — you're just fashionably unconscious.",
]

# Winning variant (#1): one scene, the alarm speaks in first person,
# a name plus exact snooze arithmetic as evidence, twist saved for the end.
ENTRY = VARIANTS[0]


def output_path() -> Path:
    """Prefer MAKEFUN_OUTPUT_DIR, then /output, then the current directory."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir) / "entry.txt"
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return Path("/output/entry.txt")
    return Path("entry.txt")


def main() -> None:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
