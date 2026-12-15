"""One-line entry for make.fun: bathroom mirror note."""
import os

LINE = "Day 3 without the toothpaste cap. I've named the tube Gary. Gary is thriving. You owe me a cap, an apology, and a kiss."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
