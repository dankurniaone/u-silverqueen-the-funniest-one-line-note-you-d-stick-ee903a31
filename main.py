import os

NOTE = (
    "Morning, love. I hid the last banana in your bag so the kids "
    "think we ran out. We're criminals now, eat it in the car."
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(NOTE)


if __name__ == "__main__":
    main()
