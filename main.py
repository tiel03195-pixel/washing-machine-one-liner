import os

LINE = (
    "I spin at 1,200 rpm, soaking wet, in total darkness - "
    "and somehow I'M the one with the 'unbalanced load'."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
