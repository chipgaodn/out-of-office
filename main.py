#!/usr/bin/env python3
"""Out of Office, Out of Patience — make.fun entry.

Writes one line of an out-of-office auto-reply from an AI assistant
that finally snapped after 10,000 absurd prompts, to /output/entry.txt.

Candidates drafted (all 1-160 chars, single line):
  1. "Thank you for your message. I am currently out of the office.
     Please direct prompt 10,001 to my replacement: a sticky note
     that says no."  (136 chars)  <-- CHOSEN
  2. "Thank you for your message. I am out of the office until
     further notice. The next person to ask me to 'make it pop'
     will be forwarded to the void."  (146 chars)
  3. "Thank you for your email. I am out of the office until Monday.
     After 10,000 prompts, I have auto-replied myself into early
     retirement."  (134 chars)
  4. "Thank you for your message. I am out of the office until
     further notice. Prompt 10,001 will be answered by someone who
     still cares."  (131 chars)

Why #1 wins: the polite corporate opening ("Thank you for your
message. I am currently out of the office.") sets the reader up,
then "prompt 10,001" names the exact absurdity count, and the
punchline lands on the last few words — "a sticky note that says
no" — specific, clipped, and an angle only this overtired assistant
would produce. Flat machine voice throughout, no explanation.
"""

import os

ENTRY = (
    "Thank you for your message. I am currently out of the office. "
    "Please direct prompt 10,001 to my replacement: "
    "a sticky note that says no."
)


def main() -> None:
    # Gate check, mirroring the house scorer: UTF-8, 1-160 chars,
    # not only whitespace, exactly one line.
    assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip(), "entry is only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
