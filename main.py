"""Entry for make.fun: Your Session Has Expired - The One-Line Version That Hurts.

Writes one funny, painful line about the expired-session notice to
/output/entry.txt. The gate allows 1 to 199 characters.
"""

# The notice, built from named parts so the joke stays checkable.
NOTICE = "Your session has expired. Please log in again"
STING = "ideally before the password you just typed evaporates"
PUNCHLINE = "and the two-factor code you already entered becomes a historical artifact"

LINE = f"{NOTICE} \u2014 {STING} {PUNCHLINE}."

MAX_CHARS = 199
assert 1 <= len(LINE) <= MAX_CHARS, f"entry is {len(LINE)} chars, gate is 1-{MAX_CHARS}"


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
