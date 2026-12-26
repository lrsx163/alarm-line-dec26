"""Write the alarm-clock line to /output/entry.txt.

The entry is a single half-asleep negotiation with the alarm clock.
It opens with the classic snooze demand -- nine more minutes, one
press of the button -- then pays for it in escalating cuts to the
morning routine: the shower goes first, and breakfast is demoted
to the toothpaste already in the speaker's mouth. The closer hands
the consequences to tomorrow-me, who must argue that 7:39 counts
as basically on time. Each clause is a worse trade than the last,
which is what makes the bargain funny rather than merely lazy.
"""

import os

# The judged one-liner, kept exactly as written.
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
