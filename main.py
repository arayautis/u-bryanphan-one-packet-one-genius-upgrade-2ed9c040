import os

ENTRY = (
    "Stir a tablespoon of chili crisp through hot instant noodles: garlicky, "
    "smoky oil slicks every strand, crunchy flakes sparking a slow tingle in each slurp."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
