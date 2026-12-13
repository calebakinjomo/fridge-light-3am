import os

LINE = "He opened me at 3 a.m., ate the cold lasagna with his hands, said 'no plate, no evidence,' and blamed the cat. I am the evidence. I glow."


def main():
    # Gate: /output/entry.txt must be 1-160 chars of non-blank UTF-8 text.
    assert 1 <= len(LINE) <= 160, "entry line outside the 1-160 char gate"
    assert LINE.strip(), "entry line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
