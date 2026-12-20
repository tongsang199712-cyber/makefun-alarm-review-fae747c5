import os

LINE = (
    "Five stars: at 6:30 it evicts me from sleep like a landlord "
    "with a megaphone; snooze just rents me nine minutes back."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
