import os

LINE = "Sorry I'm late, I fed one pigeon, thirty elected me mayor; quitting means war."


def main() -> None:
    assert len(LINE) <= 200, "entry exceeds 200 characters"
    assert LINE.isascii(), "entry must be ASCII"
    assert "\n" not in LINE, "entry must be one line"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")

    print(LINE)


if __name__ == "__main__":
    main()
