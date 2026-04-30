---
description: 审查参考文献输出是否整体符合 GB/T 7714-2025
argument-hint: [bst/bib/bbl/log/pdf path or review target]
---

请按本仓库的中文审查 skill 检查 `$ARGUMENTS` 是否整体符合 GB/T 7714-2025。

必须读取并遵循：

- `skills/gbt7714-2025-review/SKILL.md`
- `skills/gbt7714-2025-review/references/review-checklist.md`

可按需读取：

- `standards/gbt7714-2025.md`
- `docs/implementation-notes.md`
- `tests/2025/bst-2025-appendix-test.bib`
- `tests/2025/bst-2025-appendix-test.tex`

如果目标是 `.bbl`，优先运行：

```sh
python skills/gbt7714-2025-review/scripts/audit_bbl.py "$ARGUMENTS"
```

如果目标是本仓库 2025 回归样例，运行：

```sh
python skills/gbt7714-2025-review/scripts/audit_bbl.py build/2025/bst-2025-appendix-test.bbl --project-fixture
```

输出中文审查报告，先列问题，按严重程度排序。每个问题使用：

- 标准要求
- 当前输出
- 偏差
- 修复方式

不要把审查写成 2015/2025 差异比较；只判断是否符合 GB/T 7714-2025。
