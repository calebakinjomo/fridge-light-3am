import os

LINE = "He opened me at 3 a.m., ate the cold lasagna with his hands, said 'no plate, no evidence,' and blamed the cat at breakfast. I am the evidence."
MAX_CHARS = 160


def main():
    # Gate: /output/entry.txt must be 1-160 chars of non-blank UTF-8 text,
    # exactly one line.
    assert 1 <= len(LINE) <= MAX_CHARS, "entry line outside the 1-160 char gate"
    assert LINE.strip(), "entry line must not be only whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "entry line must be a single line"
    LINE.encode("utf-8")  # raises if the line is not valid UTF-8 text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Round-trip check: what the grader reads back must be byte-identical.
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == LINE, "written entry.txt does not match the entry line"


if __name__ == "__main__":
    main()
