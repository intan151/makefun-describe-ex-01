#!/usr/bin/env python3
"""Describe Your Ex in One Word — writes exactly one word to /output/entry.txt.

The word: Unsubscribe.

Why this word: an ex is a subscription you finally cancelled — the
newsletters stop, the notifications stop, the auto-renewal of the same
old argument stops. It is instantly readable as a verdict on a former
partner, it lands as a joke at a glance through an unexpected angle
(you do not dump someone, you unsubscribe from them), it is not the
obvious insult anyone reaches for, it is exactly one correctly spelled
word with no punctuation tricks, and anyone who has had an ex feels
the truth in it: the sweetest click after a breakup is unsubscribe.
"""

import os

WORD = "Unsubscribe"


def validate(word):
    """Gate mirror: UTF-8 text, 1-111 chars, exactly one word, not blank.

    One word means one token: any whitespace character (space, tab,
    newline) disqualifies it, not just a plain space, so the entry can
    never be read as a phrase by the judge.
    """
    assert isinstance(word, str) and word.strip() == word and word
    assert 1 <= len(word) <= 111 and not any(c.isspace() for c in word)


def main():
    validate(WORD)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(WORD)
    # Self-check gate: what was written must be exactly the entry,
    # and it must still satisfy the competition gate on its own.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == WORD
    assert 1 <= len(written) <= 111 and not any(c.isspace() for c in written)


if __name__ == "__main__":
    main()
