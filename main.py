import os

LINE = (
    "In 2030, siblings will split Mom's furniture in an afternoon, "
    "then fight for a year over her AI: it knows every birthday "
    "and who started it."
)


def validate(line):
    if not 1 <= len(line) <= 180:
        raise ValueError("entry must be 1 to 180 characters")
    if "\n" in line or line.strip() != line or not line.strip():
        raise ValueError("entry must be one non-blank line")


def main():
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
