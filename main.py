import os

ENTRY = "5:00. Your gym bag has sat packed by the door for 23 days. I promise it every morning. Don't make me lie to a bag for the 24th time."


def main():
    out_dir = os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
