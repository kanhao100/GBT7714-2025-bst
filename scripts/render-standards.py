#!/usr/bin/env python3
from __future__ import annotations

import html
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
RENDER_DIRS = ("standards", "docs", "tests", "skills")
# README 头部使用的居中 HTML（标题、徽章、链接行）。仅放行单独成行的 <div> 标签
# 和 <p align="center">...</p> 行，其余 HTML 仍然被转义。
RAW_HTML_LINE = re.compile(r'^(?:</?div\b[^>]*>|<p\s+align="center">.*</p>)$')


def slugify(text: str, used: set[str]) -> str:
    slug = re.sub(r"\s+", "-", text.strip().lower())
    slug = re.sub(r"[^\w\-\u4e00-\u9fff]+", "", slug)
    slug = slug.strip("-") or "section"
    base = slug
    i = 2
    while slug in used:
        slug = f"{base}-{i}"
        i += 1
    used.add(slug)
    return slug


def strip_frontmatter(md: str) -> str:
    if not md.startswith("---"):
        return md
    match = re.match(r"^---\s*\n.*?\n---\s*\n?", md, flags=re.DOTALL)
    if not match:
        return md
    return md[match.end() :]


def rewrite_href(href: str) -> str:
    if href.startswith(("#", "http://", "https://", "mailto:", "__")):
        return href
    if "#" in href:
        path, anchor = href.split("#", 1)
        suffix = f"#{anchor}"
    else:
        path, suffix = href, ""
    if path.endswith(".md"):
        return f"{path[:-3]}.html{suffix}"
    return href


def inline_markup(text: str) -> str:
    escaped = html.escape(text)
    escaped = re.sub(r"`([^`]+)`", r"<code>\1</code>", escaped)

    def link_repl(match: re.Match[str]) -> str:
        label = match.group(1)
        href = html.escape(rewrite_href(match.group(2)), quote=True)
        return f'<a href="{href}">{label}</a>'

    return re.sub(r"\[([^\]]+)\]\(([^)]+)\)", link_repl, escaped)


def meta_description(md: str) -> str:
    body = strip_frontmatter(md)
    body = re.sub(r"```.*?```", " ", body, flags=re.DOTALL)
    body = re.sub(r"<!--.*?-->", " ", body, flags=re.DOTALL)
    body = re.sub(r'^<p\s+align="center">.*</p>$', " ", body, flags=re.MULTILINE)
    body = re.sub(r"</?div\b[^>]*>", " ", body)
    body = re.sub(r"^#+\s+", "", body, flags=re.MULTILINE)
    body = re.sub(r"`([^`]+)`", r"\1", body)
    body = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", body)
    body = re.sub(r"[|*_>#-]+", " ", body)
    body = re.sub(r"\s+", " ", body).strip()
    if len(body) <= 150:
        return body or "GB/T 7714-2025 BibTeX 样式项目文档。"
    return body[:147].rstrip() + "..."


def split_table_row(row: str) -> list[str]:
    return [cell.strip() for cell in row.strip().strip("|").split("|")]


def looks_like_table_row(row: str) -> bool:
    stripped = row.strip()
    if not stripped:
        return False
    if "|" not in stripped:
        return False
    return len(split_table_row(stripped)) >= 2


def is_table_separator(row: str) -> bool:
    cells = split_table_row(row)
    return bool(cells) and all(re.fullmatch(r":?-{3,}:?", cell) for cell in cells)


def auto_heading_level(line: str, in_contents: bool, standard_text: bool = False) -> int | None:
    stripped = line.strip()
    if not stripped or in_contents:
        return None
    if stripped in {"前言", "参考文献"}:
        return 2
    if stripped.startswith("附录 "):
        return 2
    if standard_text and not standard_heading_title(stripped):
        return None
    if re.match(r"^\d+\s+\S", stripped):
        return 2
    if re.match(r"^\d+\.\d+\s+\S", stripped):
        return 3
    if re.match(r"^\d+\.\d+\.\d+\s+\S", stripped):
        return 4
    if re.match(r"^[A-Z]\.\d+\s+\S", stripped):
        return 3
    if re.match(r"^[A-Z]\.\d+\.\d+\s+\S", stripped):
        return 4
    return None


def standard_heading_title(line: str) -> bool:
    stripped = line.strip()
    if stripped in {"前言", "参考文献"}:
        return True
    if stripped.startswith("附录 "):
        return True
    if re.match(r"^[A-Z]\.\d+(\.\d+)?\s+\S", stripped):
        return "。" not in stripped and len(stripped) <= 48
    if re.match(r"^\d+(\.\d+){0,2}\s+\S", stripped):
        return "。" not in stripped and len(stripped) <= 48
    return False


def format_standard_line(stripped: str) -> str:
    if stripped.startswith("表"):
        return f'<p class="standard-caption">{inline_markup(stripped)}</p>'
    if stripped.startswith("示例"):
        return f'<p class="standard-example">{inline_markup(stripped)}</p>'
    if stripped.startswith("注"):
        return f'<p class="standard-note">{inline_markup(stripped)}</p>'
    dash_match = re.match(r"^(——)(.+)$", stripped)
    if dash_match:
        return f'<p class="standard-dash"><span>{dash_match.group(1)}</span>{inline_markup(dash_match.group(2))}</p>'
    alpha_match = re.match(r"^([a-z]\))\s*(.+)$", stripped)
    if alpha_match:
        return f'<p class="standard-alpha"><span>{alpha_match.group(1)}</span>{inline_markup(alpha_match.group(2))}</p>'
    clause_match = re.match(r"^(\d+(?:\.\d+)+)\s+(.+)$", stripped)
    if clause_match and not standard_heading_title(stripped):
        return f'<p class="standard-clause"><strong>{html.escape(clause_match.group(1))}</strong>{inline_markup(clause_match.group(2))}</p>'
    return f'<p class="standard-text-line">{inline_markup(stripped)}</p>'


def render_markdown(
    md: str,
    auto_numbered_headings: bool = False,
    standard_text: bool = False,
) -> tuple[str, list[tuple[int, str, str]]]:
    used: set[str] = set()
    toc: list[tuple[int, str, str]] = []
    out: list[str] = []
    paragraph: list[str] = []
    table_rows: list[str] = []
    pending_anchor: str | None = None
    in_code = False
    list_type: str | None = None
    in_contents = False

    def flush_paragraph() -> None:
        nonlocal paragraph
        if paragraph:
            if standard_text:
                for part in paragraph:
                    stripped_part = part.strip()
                    if stripped_part:
                        out.append(format_standard_line(stripped_part))
            else:
                text = " ".join(part.strip() for part in paragraph if part.strip())
                out.append(f"<p>{inline_markup(text)}</p>")
            paragraph = []

    def flush_table() -> None:
        nonlocal table_rows
        if not table_rows:
            return
        rows = [row for row in table_rows if row.strip()]
        table_rows = []
        if len(rows) >= 2 and is_table_separator(rows[1]):
            header = split_table_row(rows[0])
            body_rows = [split_table_row(row) for row in rows[2:] if not is_table_separator(row)]
            out.append("<table>")
            out.append("<thead><tr>")
            for cell in header:
                out.append(f"<th>{inline_markup(cell)}</th>")
            out.append("</tr></thead>")
            out.append("<tbody>")
            for row in body_rows:
                out.append("<tr>")
                for cell in row:
                    out.append(f"<td>{inline_markup(cell)}</td>")
                out.append("</tr>")
            out.append("</tbody></table>")
            return
        for row in rows:
            out.append(f"<p>{inline_markup(row)}</p>")

    def close_list() -> None:
        nonlocal list_type
        if list_type:
            out.append(f"</{list_type}>")
            list_type = None

    def open_list(kind: str) -> None:
        nonlocal list_type
        if list_type == kind:
            return
        close_list()
        out.append(f"<{kind}>")
        list_type = kind

    for raw in md.splitlines():
        line = raw.rstrip()
        stripped = line.strip()

        page_match = re.match(r"^<!--\s*(page-\d+)\s*-->$", stripped)
        if page_match:
            flush_paragraph()
            flush_table()
            close_list()
            out.append(f'<div class="page-marker">{page_match.group(1)}</div>')
            continue

        anchor_match = re.match(r'^<a\s+id="([^"]+)"></a>$', stripped)
        if anchor_match:
            pending_anchor = anchor_match.group(1)
            continue

        if stripped.startswith("```"):
            flush_paragraph()
            flush_table()
            close_list()
            if not in_code:
                out.append("<pre><code>")
                in_code = True
            else:
                out.append("</code></pre>")
                in_code = False
            continue

        if in_code:
            out.append(html.escape(line))
            continue

        if not standard_text and RAW_HTML_LINE.match(stripped):
            flush_paragraph()
            flush_table()
            close_list()
            out.append(stripped)
            continue

        if not stripped:
            flush_paragraph()
            flush_table()
            close_list()
            continue

        if stripped == "---":
            flush_paragraph()
            flush_table()
            close_list()
            out.append("<hr>")
            continue

        if looks_like_table_row(stripped):
            flush_paragraph()
            close_list()
            table_rows.append(stripped)
            continue

        md_heading = re.match(r"^(#{1,6})\s+(.+)$", stripped)
        if md_heading:
            flush_paragraph()
            flush_table()
            close_list()
            level = len(md_heading.group(1))
            title = md_heading.group(2).strip()
            if title == "目录":
                in_contents = True
            heading_id = pending_anchor or slugify(title, used)
            pending_anchor = None
            out.append(f'<h{level} id="{heading_id}">{inline_markup(title)}</h{level}>')
            if 2 <= level <= 3:
                toc.append((level, title, heading_id))
            continue

        if stripped == "目  次":
            flush_paragraph()
            flush_table()
            close_list()
            in_contents = True
            heading_id = slugify("目录", used)
            out.append(f'<h2 id="{heading_id}">目录</h2>')
            toc.append((2, "目录", heading_id))
            continue

        if stripped == "前言":
            in_contents = False

        if in_contents:
            flush_paragraph()
            flush_table()
            close_list()
            out.append(f'<p class="standard-line">{inline_markup(stripped)}</p>')
            continue

        level = auto_heading_level(stripped, in_contents, standard_text) if auto_numbered_headings else None
        if level:
            flush_paragraph()
            flush_table()
            close_list()
            heading_id = pending_anchor or slugify(stripped, used)
            pending_anchor = None
            out.append(f'<h{level} id="{heading_id}">{inline_markup(stripped)}</h{level}>')
            if level <= 3:
                toc.append((level, stripped, heading_id))
            continue

        bullet_match = re.match(r"^[-*]\s+(.+)$", stripped)
        ordered_match = re.match(r"^\d+\.\s+(.+)$", stripped)
        if bullet_match or ordered_match:
            flush_paragraph()
            flush_table()
            kind = "ol" if ordered_match else "ul"
            item = ordered_match.group(1) if ordered_match else bullet_match.group(1)
            open_list(kind)
            out.append(f"<li>{inline_markup(item)}</li>")
            continue

        if standard_text:
            paragraph.append(stripped)
            flush_paragraph()
        else:
            paragraph.append(stripped)

    flush_paragraph()
    flush_table()
    close_list()
    if in_code:
        out.append("</code></pre>")
    return "\n".join(out), toc


def title_for(md_path: Path, md: str) -> str:
    md = strip_frontmatter(md)
    first_heading = re.search(r"^#\s+(.+)$", md, flags=re.MULTILINE)
    if first_heading:
        return first_heading.group(1).strip()
    return md_path.stem.replace("-", " ")


def source_path_for(md_path: Path, out_root: Path) -> str:
    return md_path.relative_to(out_root).as_posix()


def render_page(title: str, md_path: Path, out_root: Path) -> str:
    md = strip_frontmatter(md_path.read_text(encoding="utf-8"))
    parts = md_path.relative_to(out_root).parts
    is_standard_page = "standards" in parts and md_path.name.startswith("gbt7714-")
    body, toc = render_markdown(
        md,
        auto_numbered_headings="standards" in parts,
        standard_text=is_standard_page,
    )
    toc_links = "\n".join(
        f'<a class="level-{level}" href="#{heading_id}">{html.escape(label)}</a>'
        for level, label, heading_id in toc
    )
    depth = len(md_path.relative_to(out_root).parent.parts)
    prefix = "../" * depth
    if not prefix:
        prefix = "./"
    if "standards" in parts:
        nav_label = "标准资料导航"
        toc_label = "标准目录"
        page_type = "article"
    elif "tests" in parts:
        nav_label = "测试文档导航"
        toc_label = "测试文档目录"
        page_type = "article"
    elif "skills" in parts:
        nav_label = "审查 Skill 导航"
        toc_label = "Skill 目录"
        page_type = "article"
    else:
        nav_label = "文档导航"
        toc_label = "文档目录"
        page_type = "article"
    source_path = html.escape(source_path_for(md_path, out_root), quote=True)
    html_rel = md_path.with_suffix(".html").relative_to(out_root).as_posix()
    canonical_url = f"__SITE_URL__{html.escape(html_rel, quote=True)}"
    description = html.escape(meta_description(md), quote=True)
    has_h1 = re.search(r"^#\s+.+$", md, flags=re.MULTILINE) is not None
    article_title = "" if has_h1 else f"<h1>{html.escape(title)}</h1>"
    empty_toc = '<span class="muted-note">本文档没有可用标题目录。</span>'
    return f"""<!doctype html>
<html lang="zh-CN">
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>{html.escape(title)}</title>
    <meta name="description" content="{description}">
    <meta name="robots" content="index,follow">
    <link rel="canonical" href="{canonical_url}">
    <meta property="og:type" content="{page_type}">
    <meta property="og:locale" content="zh_CN">
    <meta property="og:title" content="{html.escape(title, quote=True)}">
    <meta property="og:description" content="{description}">
    <meta property="og:url" content="{canonical_url}">
    <link rel="stylesheet" href="{prefix}site.css">
  </head>
  <body class="standard-page{' standard-text-page' if is_standard_page else ''}">
    <header class="site-header">
      <div class="wrap topbar">
        <a class="brand" href="{prefix}index.html">GB/T 7714-2025 BST</a>
        <nav aria-label="{nav_label}">
          <a href="{prefix}index.html">首页</a>
          <a href="__REPO_URL__/blob/main/{source_path}">源文件</a>
        </nav>
      </div>
    </header>
    <main class="wrap standard-layout">
      <aside class="standard-toc" aria-label="{toc_label}">
        <p>目录</p>
        {toc_links or empty_toc}
      </aside>
      <article class="standard-document">
        {article_title}
        {body}
      </article>
    </main>
  </body>
</html>
"""


def render_md_alias(alias_dir: Path, target_html: Path, title: str) -> None:
    alias_dir.mkdir(parents=True, exist_ok=True)
    target = html.escape(f"../{target_html.name}", quote=True)
    alias_title = html.escape(title)
    (alias_dir / "index.html").write_text(
        f"""<!doctype html>
<html lang="zh-CN">
  <head>
    <meta charset="utf-8">
    <meta name="robots" content="noindex">
    <meta http-equiv="refresh" content="0; url={target}">
    <title>{alias_title}</title>
    <link rel="canonical" href="{target}">
    <script>location.replace("{target}" + location.hash);</script>
  </head>
  <body>
    <p><a href="{target}">打开已渲染页面</a></p>
  </body>
</html>
""",
        encoding="utf-8",
    )


def render_404(out: Path) -> None:
    (out / "404.html").write_text(
        """<!doctype html>
<html lang="zh-CN">
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>页面跳转</title>
    <script>
      const next = location.pathname.endsWith(".md")
        ? location.pathname.slice(0, -3) + ".html" + location.search + location.hash
        : null;
      if (next) location.replace(next);
    </script>
  </head>
  <body>
    <p>页面不存在。Markdown 文档请访问对应的 HTML 阅读页。</p>
  </body>
</html>
""",
        encoding="utf-8",
    )


def rewrite_html_links(out: Path) -> None:
    href_re = re.compile(r'href=(["\'])([^"\']+)(\1)')
    for html_path in sorted(out.rglob("*.html")):
        content = html_path.read_text(encoding="utf-8")

        def repl(match: re.Match[str]) -> str:
            quote = match.group(1)
            href = rewrite_href(match.group(2))
            return f'href={quote}{href}{quote}'

        updated = href_re.sub(repl, content)
        if updated != content:
            html_path.write_text(updated, encoding="utf-8")


def render_one(md_path: Path, out: Path) -> Path:
    md = md_path.read_text(encoding="utf-8")
    html_path = md_path.with_suffix(".html")
    title = title_for(md_path, md)
    html_path.write_text(render_page(title, md_path, out), encoding="utf-8")
    md_path.unlink()
    render_md_alias(md_path, html_path, title)
    return html_path


def render_all(out: Path) -> int:
    rendered = 0
    readme = out / "README.md"
    if readme.is_file():
        html_path = render_one(readme, out)
        rendered += 1
        print(f"Rendered {html_path}")
    for directory in RENDER_DIRS:
        root = out / directory
        if not root.exists():
            continue
        for md_path in sorted(path for path in root.rglob("*.md") if path.is_file()):
            html_path = render_one(md_path, out)
            rendered += 1
            print(f"Rendered {html_path}")
    if rendered == 0:
        print("No Markdown files found to render", file=sys.stderr)
        return 1
    rewrite_html_links(out)
    render_404(out)
    return 0


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: render-standards.py <site-output-dir>", file=sys.stderr)
        return 2
    out = Path(sys.argv[1]).resolve()
    return render_all(out)


if __name__ == "__main__":
    raise SystemExit(main())
