from __future__ import annotations

import argparse
from pathlib import Path


def merge_pages(page_dir: Path, output_path: Path) -> int:
    page_files = sorted(page_dir.glob("page-*.md"))
    output_path.parent.mkdir(parents=True, exist_ok=True)

    chunks = [
        "# GB/T 7714-2025 信息与文献 参考文献著录规则",
        "",
        "> 来源：`docs/GBT+7714-2025信息文献+参考文献著录规则.pdf`",
        "> 说明：按原 PDF 页序合并，保留分页标记以便回查。",
        "",
    ]

    for page_file in page_files:
        page_no = page_file.stem.split("-")[-1]
        chunks.append(f"<!-- page {page_no} -->")
        chunks.append("")
        chunks.append(page_file.read_text(encoding="utf-8").rstrip())
        chunks.append("")

    output_path.write_text("\n".join(chunks).rstrip() + "\n", encoding="utf-8")
    return len(page_files)


def main() -> None:
    parser = argparse.ArgumentParser(description="Merge per-page Markdown files into one Markdown document.")
    parser.add_argument("page_dir", type=Path)
    parser.add_argument("output_path", type=Path)
    args = parser.parse_args()

    count = merge_pages(args.page_dir, args.output_path)
    print(f"Merged {count} page files into {args.output_path}")


if __name__ == "__main__":
    main()
