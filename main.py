import os

LINE = "1%, flickering, fan screaming — I see the Recycle Bin. Your deleted files want a word."


def main() -> None:
    path = os.environ.get("OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
