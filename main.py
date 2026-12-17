"""The funniest one-line text a grandma would send.

Fourteen likes, one suspicious Wi-Fi man, zero regrets.
"""

import os

GREETING = "Hi dear, I liked your photo 14 times because the heart kept moving. "
QUESTION = "Who is this Wi-Fi man and why is he in my house?"

LINE = GREETING + QUESTION
MAX_CHARS = 120
ENTRY_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars, gate is {MAX_CHARS}"
    os.makedirs("/output", exist_ok=True)
    with open(ENTRY_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
