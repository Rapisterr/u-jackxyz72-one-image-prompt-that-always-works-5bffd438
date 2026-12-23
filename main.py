import os

LINES = (
    "[subject], candid snapshot, frame slightly tilted, kitchen light, "
    "one price sticker half-peeled",
    "one half-peeled price sticker",
)
ENTRY = "\n".join(LINES)


def main():
    assert len(LINES) == 2 and 1 <= len(ENTRY) <= 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
