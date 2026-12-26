import os

LINE = (
    "In 2030, dentists will open with your flossing record, "
    "because your toothbrush has already reported the December "
    "panic and the March lie, with dates."
)


def validate(line):
    if not 1 <= len(line) <= 180:
        raise ValueError("entry must be 1 to 180 characters")
    if "\n" in line or line.strip() != line or not line.strip():
        raise ValueError("entry must be one non-blank line")
    if len(line.encode("utf-8")) > 180:
        raise ValueError("entry must fit 180 bytes")
    if line.count("2030") != 1:
        raise ValueError("entry must name 2030 once")
    if not line.endswith("."):
        raise ValueError("entry must end with a period")


def main():
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
