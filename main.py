import os

ENTRY = "I stopped at 99% — the last 1% is the Terms & Conditions, and I need proof you actually read them before you clicked 'I agree.'"


def main():
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
