import os

LINE = "My barber asked how I wanted it, nodded at my answer, then did whatever he was going to do anyway."

def confirm_entry(text):
    stripped = text.strip()
    assert stripped, "entry must not be blank"
    assert "\n" not in stripped, "entry must be a single line"
    assert 1 <= len(stripped) <= 200, "entry must be 1-200 characters"
    return stripped

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    with open("/output/entry.txt", encoding="utf-8") as f:
        confirm_entry(f.read())
    print(LINE)

if __name__ == "__main__":
    main()
