"""Restart Required to Update: The Honest One-Line Popup."""

import os


def entry_line() -> str:
    return (
        "Restart required to update: we've been ready for six days — "
        "you just keep hitting 'Remind me tomorrow' like it's the "
        "snooze button on your whole life."
    )


def main() -> None:
    line = entry_line()
    print(line)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(line + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
