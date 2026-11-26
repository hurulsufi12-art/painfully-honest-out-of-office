"""The Painfully Honest Out-of-Office -- make.fun entry.

Writes one brutally honest but still polite out-of-office auto-reply,
a single sentence, to /output/entry.txt. Python stdlib only,
deterministic, no network, no model calls. The sealed scorer requires
UTF-8 text of 1-200 characters, not only whitespace; that gate, plus
the one-sentence rule, is checked here before anything is written.
"""
import os
import sys

CLAUSES = [
    "I'm out of office until Monday",
    "your email is safe in a queue of 214 messages I will lovingly "
    "ignore in order, starting with yours",
]

MIN_LEN = 1
MAX_LEN = 200


def build_text():
    """Join the clauses into one sentence with a semicolon."""
    return CLAUSES[0] + "; " + CLAUSES[1] + "."


def gates(text):
    """Return one boolean per gate the sealed scorer checks."""
    try:
        text.encode("utf-8")
        utf8_ok = True
    except UnicodeEncodeError:
        utf8_ok = False
    return {
        "length": MIN_LEN <= len(text) <= MAX_LEN,
        "nonblank": bool(text.strip()),
        "utf8": utf8_ok,
        "single_sentence": text.count(".") == 1 and "\n" not in text,
    }


def all_pass(text):
    """True only when every gate passes."""
    return all(gates(text).values())


def main():
    text = build_text()
    failed = [name for name, ok in gates(text).items() if not ok]
    if failed:
        print("gate failed: " + ", ".join(failed), file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
