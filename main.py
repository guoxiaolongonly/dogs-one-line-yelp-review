import os

LINE = (
    "1 star, The Vet: smells like fear and betrayal, they took my "
    "temperature somewhere I cannot discuss, and offered zero apology "
    "treats; only redeeming feature was the cold floor."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
