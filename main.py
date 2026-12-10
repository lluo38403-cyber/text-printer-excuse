"""Entry generator: The Printer Excuse Open.

Writes one excuse line for a printer that dies the moment a deadline
is on the line — it smelled the fear, chose violence, and is now
printing the wrong document in a language nobody speaks — to
/output/entry.txt and prints it.
"""

import os

ENTRY = """The printer saw my deadline, smelled my fear, and chose violence — it's now printing the wrong document in a language I don't speak."""

LIMIT = 160


def main():
    text = ENTRY.strip()
    if not 1 <= len(text) <= LIMIT:
        raise SystemExit(f"entry is {len(text)} chars, outside 1-{LIMIT}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)
    print(text)
    print(f"[{len(text)} chars]")


if __name__ == "__main__":
    main()
