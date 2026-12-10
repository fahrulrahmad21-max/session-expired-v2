"""make.fun entry: Your Session Has Expired, the one-line version that hurts.

One painful line about an expired-session notice, written to
/output/entry.txt. The gate allows 1 to 199 characters.
"""

# The notice, split into beats so the sting lands in order.
SEGMENTS = [
    "Your session has expired. Please log in again",
    "\u2014 ideally before the password you just typed evaporates",
    "and the two-factor code you already entered becomes a historical artifact.",
]

LINE = " ".join(SEGMENTS)

MAX_CHARS = 199


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, f"entry is {len(LINE)} chars, gate is 1-{MAX_CHARS}"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
