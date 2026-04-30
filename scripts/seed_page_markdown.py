from __future__ import annotations

import argparse
import re
from pathlib import Path


CJK = r"\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff"
CJK_PUNCT = r"，。；：！？、））》】”’"
OPEN_PUNCT = r"（《【“‘"


def cleanup_text(text: str) -> str:
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    text = re.sub(r"[ \t]+\n", "\n", text)
    text = re.sub(r"(?<=[%s])[ \t]+(?=[%s])" % (CJK, CJK), "", text)
    text = re.sub(r"(?<=[%s])[ \t]+(?=[%s])" % (CJK, CJK_PUNCT), "", text)
    text = re.sub(r"(?<=[%s])[ \t]+(?=[%s])" % (OPEN_PUNCT, CJK), "", text)
    text = re.sub(r"(?<=[%s])[ \t]+(?=[%s])" % (OPEN_PUNCT, OPEN_PUNCT), "", text)
    text = re.sub(r"(?<=[A-Za-z0-9])[ \t]+(?=[%s])" % CJK_PUNCT, "", text)
    text = re.sub(r"GB/\s*T", "GB/T", text)
    text = re.sub(r"SAC\s*/\s*TC", "SAC/TC", text)
    text = re.sub(r"http\s*[:：]\s*/\s*/", "http://", text, flags=re.IGNORECASE)
    text = re.sub(r"https\s*[:：]\s*/\s*/", "https://", text, flags=re.IGNORECASE)
    text = re.sub(r"(?<=[A-Z])\s*[．。，,]\s*(?=\d)", ".", text)
    text = re.sub(r"(?<=\d)\s*[．。，,]\s*(?=\d)", ".", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip() + "\n"


def seed_pages(raw_dir: Path, output_dir: Path, overwrite: bool) -> int:
    output_dir.mkdir(parents=True, exist_ok=True)
    count = 0
    for raw_file in sorted(raw_dir.glob("page-*.txt")):
        target = output_dir / f"{raw_file.stem}.md"
        if target.exists() and not overwrite:
            continue
        target.write_text(cleanup_text(raw_file.read_text(encoding="utf-8")), encoding="utf-8")
        count += 1
    return count


def main() -> None:
    parser = argparse.ArgumentParser(description="Create editable per-page Markdown files from OCR text.")
    parser.add_argument("raw_dir", type=Path)
    parser.add_argument("output_dir", type=Path)
    parser.add_argument("--overwrite", action="store_true")
    args = parser.parse_args()

    count = seed_pages(args.raw_dir, args.output_dir, args.overwrite)
    print(f"Seeded {count} Markdown page files in {args.output_dir}")


if __name__ == "__main__":
    main()
