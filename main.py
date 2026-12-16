"""The Funniest 2030 Prediction in One Line - make.fun entry."""

import os

LINE = (
    "By 2030, AI will write my excuse for being late, "
    "my boss's AI will reject it, "
    "and I'll still have to oversleep in person."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
