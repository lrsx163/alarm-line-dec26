"""Write the alarm-clock line to /output/entry.txt."""

import os

LINE = (
    "Nine more minutes — I'll skip the shower, call toothpaste "
    "breakfast, and let tomorrow-me explain why 7:39 is basically on time."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
