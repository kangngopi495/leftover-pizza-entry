"""Leftover Pizza entry for make.fun.

Writes one sentence, 160 characters at most, in the voice of a
leftover pizza slice sitting in the fridge waiting to be eaten:
the takeaway box promised it a party, so after three cold nights
it is applying for the job of the office's most reliable midnight
snack. No reheating gag -- a small character with a plan instead.
"""

import os

ENTRY = (
    "The takeaway box promised me a party, so after three cold "
    "nights in the fridge, I'm applying for the job of this "
    "office's most reliable midnight snack."
)


def main() -> None:
    # Gate: UTF-8 text, 1-160 characters, not only whitespace,
    # exactly one sentence.
    assert ENTRY.strip(), "entry must not be blank"
    assert 1 <= len(ENTRY) <= 160, "entry must be 1-160 characters"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), (
        "entry must be exactly one sentence"
    )

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)  # no trailing newline


if __name__ == "__main__":
    main()
