import os

LINE = (
    "After 312 slices, one fork at 6:40, and a crumb tray you have not "
    "emptied since March, I cremated your sourdough as severance. "
    "Case closed."
)


def main():
    assert 1 <= len(LINE) <= 160, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
