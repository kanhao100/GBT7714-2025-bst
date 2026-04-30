# GB/T 7714-2025 BST 审查 Skill

本项目提供一个中文审查 skill，用于检查 BibTeX `.bst`、`.bib`、`.bbl`、LaTeX 日志和 PDF 参考文献页是否符合 GB/T 7714-2025 顺序编码制的主要规则。

## 文件位置

| 用途 | 路径 |
| --- | --- |
| Codex skill | [`skills/gbt7714-2025-review/SKILL.md`](../skills/gbt7714-2025-review/SKILL.md) |
| 审查清单 | [`skills/gbt7714-2025-review/references/review-checklist.md`](../skills/gbt7714-2025-review/references/review-checklist.md) |
| `.bbl` 自动风险检查 | `skills/gbt7714-2025-review/scripts/audit_bbl.py` |
| Claude Code 项目命令 | [`.claude/commands/gbt7714-review.md`](__REPO_URL__/blob/main/.claude/commands/gbt7714-review.md) |
| Claude Code 项目记忆 | [`CLAUDE.md`](__REPO_URL__/blob/main/CLAUDE.md) |

## Codex 调用方式

在支持 Codex skills 的环境中，可使用：

```text
Use $gbt7714-2025-review to audit build/2025/bst-2025-appendix-test.bbl and the generated PDF against GB/T 7714-2025.
```

如果需要安装到本机 Codex 自动发现目录，可复制整个目录：

```sh
cp -r skills/gbt7714-2025-review ~/.codex/skills/
```

## Claude Code 调用方式

仓库提供项目级 Claude Code slash command。进入仓库后可使用：

```text
/gbt7714-review build/2025/bst-2025-appendix-test.bbl
```

命令会要求 Claude Code 读取本仓库的中文 skill、审查清单、2025 标准资料和实现记录，然后按“标准要求 / 当前输出 / 偏差 / 修复方式”的格式输出审查结果。

## 审查对象

- `gbt7714-2025.bst`
- `tests/2025/bst-2025-appendix-test.bib`
- `tests/2025/bst-2025-appendix-test.tex`
- `build/2025/bst-2025-appendix-test.bbl`
- `build/2025/bst-2025-appendix-test.pdf`
- BibTeX/LaTeX 编译日志

## 核心检查项

| 维度 | 检查重点 |
| --- | --- |
| 姓名规则 | 西文姓名不应继续全大写，拼音姓名应输出为 `Li Jiangning` 一类形式。 |
| 文献类型 | 图书、期刊、报告、标准、专利、档案、地图、数据集、预印本应保留本体类型。 |
| 在线资源 | 在线资源优先输出本体类型加 `/OL`，网站和网页使用 `[EB/OL]`。 |
| 新增类型 | `@archive`、`@map`、`@dataset`、`@preprint` 应分别输出 `[A/OL]`、`[CM/OL]`、`[DS/OL]`、`[PP/OL]`。 |
| 永久标识符 | `doi`、`cstr`、`urn`、`pid` 应按 PID 逻辑输出；URL 中已有标识符时不应重复。 |
| 日期与 URL | 发布日期、引用日期、URL、长标识符在 `.bbl` 和 PDF 中应完整可读。 |
| 编译日志 | 不应出现 BibTeX fatal、未定义引用、明显字段缺失或不可解释的 overfull。 |

## 推荐命令

```sh
bash tests/2025/bst-2025-appendix-test.sh
python skills/gbt7714-2025-review/scripts/audit_bbl.py build/2025/bst-2025-appendix-test.bbl --project-fixture
```

## 输出记录格式

| 字段 | 内容 |
| --- | --- |
| 标准要求 | 写明对应规则或示例要求。 |
| 当前输出 | 摘录 `.bbl` 或 PDF 中的实际结果。 |
| 偏差 | 说明问题是类型、标点、大小写、日期、URL 还是 PID。 |
| 修复方式 | 写明修改的函数、字段或测试样例。 |

已完成的问题清单和 PDF 抽查记录见 [实现审查记录](implementation-notes.html)。
