#!/usr/bin/env python3
"""One Emoji for Your Wallet Today — writes the one glyph that stands for the wallet.

The pick: the low battery. The wallet sits at about 0.0001655 BNB — close
enough to zero that its charge light is blinking. Every trader knows the
feeling at a glance: drained, running on fumes, waiting for a recharge that
is not coming. It is the most painfully accurate portrait of a wallet that
has been bled dry by gas fees and free mints, and the joke lands without a
single word of explanation. One bar left, no charger in sight.
"""

import os

EMOJI = "\U0001FAAB"


def main():
    os.makedirs("/output", exist_ok=True)
    text = EMOJI
    assert len(text) == 1 and text.strip(), "entry must be exactly one non-blank glyph"
    assert ord(text) == 0x1FAAB, "entry must be the low-battery glyph"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
