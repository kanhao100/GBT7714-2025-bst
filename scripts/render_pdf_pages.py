from __future__ import annotations

import argparse
import json
from pathlib import Path

import fitz


def render_pages(pdf_path: Path, output_dir: Path, scale: float, overwrite: bool) -> int:
    output_dir.mkdir(parents=True, exist_ok=True)
    manifest = []

    with fitz.open(pdf_path) as doc:
        for index in range(doc.page_count):
            image_path = output_dir / f"page-{index + 1:03d}.png"
            if overwrite or not image_path.exists():
                page = doc.load_page(index)
                pix = page.get_pixmap(matrix=fitz.Matrix(scale, scale), alpha=False)
                pix.save(image_path)
            manifest.append(
                {
                    "page": index + 1,
                    "image": image_path.name,
                }
            )

    manifest_path = output_dir / "manifest.json"
    manifest_path.write_text(
        json.dumps(
            {
                "source_pdf": str(pdf_path),
                "scale": scale,
                "pages": manifest,
            },
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )
    return len(manifest)


def main() -> None:
    parser = argparse.ArgumentParser(description="Render each PDF page to a PNG image.")
    parser.add_argument("pdf_path", type=Path)
    parser.add_argument("output_dir", type=Path)
    parser.add_argument("--scale", type=float, default=3.0)
    parser.add_argument("--overwrite", action="store_true")
    args = parser.parse_args()

    page_count = render_pages(args.pdf_path, args.output_dir, args.scale, args.overwrite)
    print(f"Rendered {page_count} pages to {args.output_dir}")


if __name__ == "__main__":
    main()
