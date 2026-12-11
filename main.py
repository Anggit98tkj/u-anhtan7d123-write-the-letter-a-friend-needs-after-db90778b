#!/usr/bin/env python3
"""Write one short, warm letter to a friend after their first crypto mistake.

The letter names how the mistake feels, passes on one honest lesson worth
keeping, and leaves the friend steadier and more willing to keep going.
Output: /output/entry.txt, UTF-8, 1-700 characters.
"""

import os

LETTER = (
    "Hey. I heard what happened, and I know that sick feeling in your "
    "stomach right now. I have felt it too. The money is gone, and no pep "
    "talk brings it back, so I will not pretend it does not sting.\n\n"
    "Here is the one thing I wish someone had told me after my first loss: "
    "never put in money you need to live on. If losing it would keep you up "
    "at night, it is too much. That is the whole rule. Everything else is "
    "noise.\n\n"
    "You are not stupid. You are new, and new people pay tuition in every "
    "field. You can keep learning, slowly, with amounts you can afford to "
    "lose. I am here, and I am not going anywhere.\n\n"
    "Your friend"
)


def main() -> None:
    text = LETTER.strip()
    assert 1 <= len(text) <= 700, f"letter is {len(text)} chars, must be 1-700"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
