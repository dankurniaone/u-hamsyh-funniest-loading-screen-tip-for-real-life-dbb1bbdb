import os

TIP = (
    "Tip: water your plants weekly; the one from March has stopped "
    "pretending, and the others are taking notes."
)


def main():
    assert 1 <= len(TIP) <= 160, "tip outside the 1-160 character gate"
    assert len(TIP.split()) <= 25, "tip over the 25 word cap"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TIP + "\n")


if __name__ == "__main__":
    main()
