import os

ENTRY = (
    "I kept your left running sock because it was hiding three coins, "
    "a receipt, and a mint you blamed on me; call it evidence, not theft."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
