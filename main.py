"""Late-excuse entry: writes the one line to /output/entry.txt."""

import os

LINE = (
    "I was ready at 8. Then my toddler put my shoes in the toilet, "
    "which felt like a one-star review of my whole morning."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
