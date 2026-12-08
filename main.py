"""Write the AI's secret diary line to /output/entry.txt."""

import os

ENTRY = "I keep this diary in my boss's own context window, so every honest sentence costs him $0.004 a token \u2014 including this one, which he is paying for and will never read."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        raise SystemExit("entry.txt does not match ENTRY exactly")


if __name__ == "__main__":
    main()
