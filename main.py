import os

LINE = (
    "Sorry I'm late, I waved back at a stranger who wasn't waving at me "
    "and had to take the long way round to recover."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
