"""Write the winning word to /output/entry.txt (gate: exactly one word)."""

import os

TEXT = "defenestration"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
