import os

LINE = (
    "After 312 slices, one fork at 6:40, and a crumb tray you have not "
    "emptied since March, I cremated your sourdough as severance. "
    "Case closed."
)


def validate(text):
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line without newline")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    return text


def main():
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    final_path = os.path.join(out_dir, "entry.txt")
    tmp_path = os.path.join(out_dir, ".entry.txt.tmp")
    with open(tmp_path, "w", encoding="utf-8", newline="") as f:
        f.write(validate(LINE))
    os.replace(tmp_path, final_path)


if __name__ == "__main__":
    main()
