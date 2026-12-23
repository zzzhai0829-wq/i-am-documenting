import os

ENTRY = (
    "Rating: 2/5. Watered with leftover tea in March, hidden behind "
    "the TV for a party, introduced as 'the green one.' "
    "I am not angry. I am documenting."
)


MAX_CHARS = 200


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
