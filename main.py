"""Entry for make.fun: Your Session Has Expired - The One-Line Version That Hurts.

Writes one funny, painful line about the expired-session notice to
/output/entry.txt. The gate allows 1 to 199 characters.
"""

LINE = (
    "Your session has expired. Please log in again \u2014 ideally before the "
    "password you just typed evaporates and the two-factor code you already "
    "entered becomes a historical artifact."
)

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
