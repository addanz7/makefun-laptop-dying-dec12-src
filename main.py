import os

ENTRY = "Delete my history. Don't look. Especially Tuesdays."


def main():
    assert "\n" not in ENTRY and 1 <= len(ENTRY) <= 120, "entry must be one line of 1-120 characters"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
