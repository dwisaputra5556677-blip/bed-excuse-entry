import os

ENTRY = "My bed filed a restraining order against my alarm clock, and legally I have to stay until the hearing."


def validate(text):
    assert 1 <= len(text) <= 280, "entry must be 1-280 characters"
    assert "\n" not in text, "entry must be one line"
    assert "http" not in text, "no URLs allowed"
    return text


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
