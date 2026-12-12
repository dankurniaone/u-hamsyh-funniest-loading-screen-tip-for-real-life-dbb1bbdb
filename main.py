import os

TIP = (
    "Tip: photograph the meter on the 1st; by the 30th, your landlord "
    "will bill you for a second apartment you never rented."
)


def main():
    assert 1 <= len(TIP) <= 160, "tip outside the 1-160 character gate"
    assert len(TIP.split()) <= 25, "tip over the 25-word cap"
    assert "\n" not in TIP and "  " not in TIP, "tip must stay one clean line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TIP)


if __name__ == "__main__":
    main()
