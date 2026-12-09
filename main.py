import os

def review_line():
    """A dog's Yelp voice: smells, snacks and betrayal drive the verdict."""
    parts = [
        "1 star, The Vet: smells like fear and betrayal,",
        "they took my temperature somewhere I cannot discuss,",
        "and offered zero apology treats;",
        "only redeeming feature was the cold floor.",
    ]
    return " ".join(parts)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(review_line())


if __name__ == "__main__":
    main()
