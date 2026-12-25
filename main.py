import os

LINE = (
    "In 2030, Grandma will teach her kitchen AI every recipe "
    "except the pinch, so on Sundays it has to call her, "
    "and she always answers on the third ring."
)


def validate(line):
    if not 1 <= len(line) <= 180:
        raise ValueError("entry must be 1 to 180 characters")
    if "\n" in line or line.strip() != line or not line.strip():
        raise ValueError("entry must be one non-blank line")
    if len(line.encode("utf-8")) > 180:
        raise ValueError("entry must fit 180 bytes")


def main():
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
