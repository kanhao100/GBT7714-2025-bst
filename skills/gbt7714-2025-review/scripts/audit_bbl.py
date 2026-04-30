#!/usr/bin/env python3
from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass
from pathlib import Path


PROJECT_MARKERS = ("EB/OL", "A", "A/OL", "CM", "CM/OL", "DS/OL", "PP/OL")
ACRONYM_ALLOWLIST = {
    "API",
    "CSTR",
    "DOI",
    "GB",
    "GBD",
    "HTTP",
    "HTTPS",
    "ID",
    "ISBN",
    "ISSN",
    "MIT",
    "PID",
    "URL",
    "URN",
}


@dataclass
class Finding:
    severity: str
    line: int
    message: str
    snippet: str


def normalize_identifier(value: str) -> str:
    return re.sub(r"[^a-z0-9]", "", value.lower())


def split_records(text: str) -> list[tuple[int, str]]:
    matches = list(re.finditer(r"\\bibitem", text))
    if not matches:
        return [(1, text)]
    records: list[tuple[int, str]] = []
    for index, match in enumerate(matches):
        start = match.start()
        end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
        line = text.count("\n", 0, start) + 1
        records.append((line, text[start:end]))
    return records


def line_for_offset(text: str, offset: int) -> int:
    return text.count("\n", 0, offset) + 1


def clean_snippet(value: str, limit: int = 180) -> str:
    value = re.sub(r"\s+", " ", value).strip()
    if len(value) <= limit:
        return value
    return value[: limit - 3] + "..."


def remove_urls(text: str) -> str:
    text = re.sub(r"\\url\{[^}]*\}", " ", text)
    return re.sub(r"https?://\S+", " ", text)


def check_required_markers(text: str, markers: list[str]) -> list[Finding]:
    findings: list[Finding] = []
    for marker in markers:
        if f"[{marker}]" not in text:
            findings.append(
                Finding(
                    "ERROR",
                    1,
                    f"未找到必需的类型标识 [{marker}]",
                    "请补充代表性测试样例，或修复对应类型分支。",
                )
            )
    return findings


def check_uppercase_names(text: str) -> list[Finding]:
    findings: list[Finding] = []
    scan_text = remove_urls(text)
    surname_re = re.compile(r"\b([A-Z][A-Z-]{2,})(?:\\penalty\d+\s*)?\s+([A-Z])\b")
    pinyin_re = re.compile(r"\b([A-Z]{2,})(?:\\penalty\d+\s*)?\s+([A-Z][a-z]{2,})\b")

    for match in surname_re.finditer(scan_text):
        surname = match.group(1)
        if surname in ACRONYM_ALLOWLIST:
            continue
        findings.append(
            Finding(
                "WARN",
                line_for_offset(scan_text, match.start()),
                "疑似不符合 2025 要求的西文姓氏全大写",
                clean_snippet(scan_text[match.start() : match.start() + 140]),
            )
        )

    for match in pinyin_re.finditer(scan_text):
        surname = match.group(1)
        if surname in ACRONYM_ALLOWLIST:
            continue
        findings.append(
            Finding(
                "WARN",
                line_for_offset(scan_text, match.start()),
                "疑似不符合 2025 要求的拼音姓氏全大写",
                clean_snippet(scan_text[match.start() : match.start() + 140]),
            )
        )
    return findings


def check_online_type_overuse(records: list[tuple[int, str]]) -> list[Finding]:
    findings: list[Finding] = []
    dataset_words = re.compile(r"dataset|data resources|数据|数据集", re.IGNORECASE)
    preprint_words = re.compile(r"arxiv|biorxiv|chinaxiv|pssxiv|preprint|预印本", re.IGNORECASE)

    for line, record in records:
        lower_record = record.lower()
        if "[EB/OL]" not in record:
            continue
        if dataset_words.search(record):
            findings.append(
                Finding(
                    "WARN",
                    line,
                    "条目疑似数据集，但被标为 [EB/OL]",
                    clean_snippet(record),
                )
            )
        if preprint_words.search(lower_record) and "平台" not in record:
            findings.append(
                Finding(
                    "WARN",
                    line,
                    "条目疑似预印本，但被标为 [EB/OL]",
                    clean_snippet(record),
                )
            )
    return findings


def check_duplicate_pid(records: list[tuple[int, str]]) -> list[Finding]:
    findings: list[Finding] = []
    pid_re = re.compile(r"\b(DOI|CSTR|URN)\s*:\s*([^.\s]+(?:[./:][^.\s]+)*)", re.IGNORECASE)
    url_re = re.compile(r"https?://\S+", re.IGNORECASE)

    for line, record in records:
        urls = [normalize_identifier(url) for url in url_re.findall(record)]
        if not urls:
            continue
        record_without_urls = remove_urls(record)
        for label, value in pid_re.findall(record_without_urls):
            normalized = normalize_identifier(value)
            if normalized and any(normalized in url for url in urls):
                findings.append(
                    Finding(
                        "WARN",
                        line,
                        f"{label.upper()} 同时出现在 URL 中和独立 PID 输出中",
                        clean_snippet(record),
                    )
                )
    return findings


def render_findings(path: Path, findings: list[Finding]) -> str:
    lines = [f"# audit_bbl 审查报告：{path}", ""]
    if not findings:
        lines.append("未发现自动检查层面的明显风险。")
        lines.append("")
        lines.append("仍需人工检查标点、PDF 换行和标准边界样例。")
        return "\n".join(lines)

    for finding in findings:
        lines.append(f"- {finding.severity} 第 {finding.line} 行：{finding.message}")
        lines.append(f"  片段：{finding.snippet}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="在生成的 .bbl 文件中检查 GB/T 7714-2025 风险点。")
    parser.add_argument("bbl", type=Path)
    parser.add_argument("--project-fixture", action="store_true", help="要求出现本仓库 2025 回归样例应覆盖的类型标识。")
    parser.add_argument("--require-marker", action="append", default=[], help="要求出现某个类型标识，如 DS/OL；可重复传入。")
    parser.add_argument("--warn-only", action="store_true", help="始终以退出码 0 结束。")
    args = parser.parse_args()

    text = args.bbl.read_text(encoding="utf-8", errors="replace")
    records = split_records(text)
    required = list(args.require_marker)
    if args.project_fixture:
        required.extend(PROJECT_MARKERS)

    findings: list[Finding] = []
    findings.extend(check_required_markers(text, required))
    findings.extend(check_uppercase_names(text))
    findings.extend(check_online_type_overuse(records))
    findings.extend(check_duplicate_pid(records))

    print(render_findings(args.bbl, findings))
    if args.warn_only:
        return 0
    return 1 if any(f.severity == "ERROR" for f in findings) else 0


if __name__ == "__main__":
    raise SystemExit(main())
