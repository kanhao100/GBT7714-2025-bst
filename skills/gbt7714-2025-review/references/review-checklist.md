# GB/T 7714-2025 BST 审查清单

本文件在 skill 触发后按需读取。审查时优先使用仓库内真实文件和编译产物，不凭印象下结论。

## 范围

- 默认范围：GB/T 7714-2025 顺序编码制、BibTeX `.bst`、`natbib` 数字引用。
- 默认不审查：著者-出版年制、CSL、biblatex、学校或期刊的二次细则。用户明确要求时再处理。

## 必要证据

- `.bib`：确认条目类型和字段输入。
- `.bbl`：确认 BibTeX 的真实输出。
- PDF 参考文献页：确认视觉间距、长 URL 换行、CJK 标点和编号效果。
- LaTeX/BibTeX 日志：确认 fatal、undefined citation、missing field、overfull/underfull 等信息。

## 逐项检查表

| 维度 | 2025 审查要求 | 常见问题 |
| --- | --- | --- |
| 西文姓名 | 不再强制姓氏全大写。 | `EINSTEIN A`、`WILLIAMS-ELLIS A`、`DE MORGAN A`。 |
| 拼音姓名 | 拼音姓氏不应全大写。 | `LI Jiangning` 未改为 `Li Jiangning`。 |
| `EB` 语义 | 2025 中 `EB` 主要对应网站、网页。 | 把所有在线资源都输出为 `[EB/OL]`。 |
| 在线资源 | 优先保留本体类型并加 `/OL`。 | 数据集、预印本、报告、专利等被降级为 `[EB/OL]`。 |
| 档案 | 输出 `[A]` 或 `[A/OL]`。 | `archive_no`、`holder` 等字段丢失。 |
| 地图 | 输出 `[CM]` 或 `[CM/OL]`。 | 比例尺、尺寸、在线标识丢失。 |
| 数据集 | 输出 `[DS/OL]`。 | 平台、版本、日期、URL、PID 丢失或顺序错误。 |
| 预印本 | 输出 `[PP/OL]`。 | 被误作期刊论文、网页或普通电子资源。 |
| 标准 | 标准号和标准题名按 2025 要求输出。 | 走通用 `misc` 格式，或标准号、题名顺序不符合 2025 要求。 |
| 报告/学位论文/专利 | 使用 2025 对应类型要求。 | 报告号、学校/机构、专利权人、专利号、日期顺序不符合 2025 要求。 |
| PID | DOI、CSTR、URN、PID 统一按永久标识符处理。 | 只处理 DOI，或 URL 中已有标识符仍重复打印。 |
| URL | 长 URL 应完整且 PDF 中可读。 | URL 截断、重复、换行严重溢出。 |

## 推荐命令

```sh
bash tests/2025/bst-2025-appendix-test.sh
python skills/gbt7714-2025-review/scripts/audit_bbl.py build/2025/bst-2025-appendix-test.bbl --project-fixture
```

如果构建目录不同，用 `rg --files build -g "*.bbl"` 查找 `.bbl`。

## 报告模板

```text
问题
- 高 - path:line - 数据集被输出为 [EB/OL]。
  标准要求：数据集使用 [DS/OL]。
  当前输出：...
  偏差：...
  修复方式：让 @dataset 进入 dataset 分支并保留 /OL。

残余风险
- 仅检查了附录风格样例，混合语种和特殊字段组合仍需补测。

验证
- 写明运行命令、日志结果和 PDF 抽查结果。
```
