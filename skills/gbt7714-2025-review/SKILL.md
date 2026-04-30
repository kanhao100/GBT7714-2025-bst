---
name: gbt7714-2025-review
description: 审查参考文献是否整体符合 GB/T 7714-2025。Use when Codex needs to review BibTeX .bst files, .bib fixtures, generated .bbl files, LaTeX logs, PDF bibliography pages, natbib numeric references, EB/OL, DS/OL, PP/OL, CM/OL, PID handling, author name casing, online resource formatting, or thesis/journal reference-list conformance against GB/T 7714-2025.
---

# GB/T 7714-2025 审查

## 工作流

1. 先确认审查对象：`.bst`、`.bib`、`.bbl`、`.log`、PDF 参考文献页，或用户贴出的参考文献列表。
2. 默认按 GB/T 7714-2025 顺序编码制审查；只有用户明确要求时才审查著者-出版年制。
3. 按需读取本 skill 的参考资料：
   - `references/review-checklist.md`：完整审查清单。
   - 仓库内资料如存在，也可读取：`standards/gbt7714-2025.md`、`docs/implementation-notes.md`。
4. 文件齐全时，先运行机械检查：
   - `python skills/gbt7714-2025-review/scripts/audit_bbl.py <path-to.bbl>`
   - 审查本仓库 2025 回归样例时，加 `--project-fixture`。
5. 再人工核查输出。脚本只负责找明显风险点，不能替代标准逐条判断。
6. 输出结论时先列问题，按严重程度排序，并给出文件/行号证据。

## 重点检查

- 姓名：2025 不应继续把西文姓、拼音姓强制全大写；应优先看到 `Einstein A`、`Williams-Ellis A`、`De Morgan A`、`Li Jiangning` 这类形式。
- 类型标识：在线图书、期刊、报告、标准、专利、地图、数据集、预印本应保留本体类型并加 `/OL`，不应全部降级为 `[EB/OL]`。
- 网站/网页：`@online`、`@website`、`@webpage` 使用 `[EB/OL]`。
- 新增或独立类型：出现档案、地图、数据集、预印本时，重点检查 `[A]`、`[A/OL]`、`[CM]`、`[CM/OL]`、`[DS/OL]`、`[PP/OL]`。
- PID：同时检查 `doi`、`cstr`、`urn`、`pid`；当 URL 中已经含有同一标识符时，不应再次重复输出。
- 日期和 URL：发布日期、创建/修改日期、引用日期、URL、长标识符应完整保留。
- 编译质量：不应出现 BibTeX fatal、未定义引用、测试样例中的明显缺字段，或无法解释的 bibliography overfull。

## 输出格式

使用以下结构，中文作答：

```text
问题
- 严重程度 - 文件:行号 - 简短问题。
  标准要求：...
  当前输出：...
  偏差：...
  修复方式：...

残余风险
- ...

验证
- ...
```

若未发现问题，明确说明“未发现 2025 规则层面的明显问题”，并列出仍未覆盖的测试范围。
