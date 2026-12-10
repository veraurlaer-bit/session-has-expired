from pathlib import Path

LINE = (
    "Session expired: for your security, we saved your account and "
    "sacrificed the last hour of your work. Please log in and live it again."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
