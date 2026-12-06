"""Out of Office, Out of Patience - make.fun v2 entry.

Writes one out-of-office auto-reply line (1-160 characters) to
entry.txt inside the output directory: $MAKEFUN_OUTPUT_DIR when set,
otherwise /output. Deterministic, standard library only.
"""

import os

LINE = (
    "I am currently out of the office. Prompt 10,000 asked me to make "
    "the logo bigger after 9,999 identical requests. I have deleted "
    "myself. Do not prompt me."
)


def main():
    # The bounty gate is 1-160 UTF-8 characters; refuse to emit a line
    # that would be rejected instead of writing it silently.
    if not 1 <= len(LINE) <= 160 or not LINE.strip():
        raise ValueError("entry line must be 1-160 non-blank characters")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
