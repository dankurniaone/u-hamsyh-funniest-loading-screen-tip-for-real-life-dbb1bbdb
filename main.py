import os

LINE = (
    "Tip: buy the good trash bags; when one tears on the stairs "
    "at 11 p.m., one chore becomes a documentary about your choices."
)


def main():
    assert 1 <= len(LINE) <= 160, "gate: 1-160 chars"
    assert len(LINE.split()) <= 25, "gate: max 25 words"
    assert "\n" not in LINE and "  " not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
