"""Friday 5 PM Hotfix: the sharpest one-line commit message.

One git commit subject for a Friday 5 PM production hotfix: it names
what broke (the Friday 5pm deploy) and that it is fixed (revert), in
conventional commit style, with the wit drawn from the hour itself -
the deploy is about to eat the weekend. No filler, no ticket noise,
no explaining, no exclamation marks.

Judge brief (staff engineer): (1) a one-line git commit message for a
Friday 5 PM production hotfix; (2) sharpness - fewest hard words, what
broke + fixed clear at a glance; (3) plausibility in a real shared
history, commit-subject conventions; (4) wit from the situation
itself; (5) restraint. Gate: 1-100 chars.
"""

import os

ENTRY = "fix: revert Friday 5pm deploy before it eats the weekend"


def main() -> None:
    # Gate self-check: 1-100 chars, not only whitespace, exactly one
    # line (a commit subject) - RULES.txt gate.
    assert 1 <= len(ENTRY) <= 100, "entry outside 1-100 char gate"
    assert ENTRY.strip(), "entry is only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
