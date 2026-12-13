import os

LINE = "Morning, gorgeous — coffee's hot, keys by the door, and your hair has already started today's adventure without you."

assert 1 <= len(LINE) <= 140
assert LINE.strip()
assert "\n" not in LINE

def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
