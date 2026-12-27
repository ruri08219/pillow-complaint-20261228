import os

LINE = (
    "You bought me to support your neck, then used me for nine years as a "
    "phone stand, a snack tray, and once — memorably — a step stool."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
