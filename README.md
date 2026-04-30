# GB/T 7714-2025 BibTeX Style

这是一个面向 GB/T 7714-2025 的 BibTeX `.bst` 样式项目，当前优先交付顺序编码制（numeric / unsrt）版本，并保留 `natbib` 数字引用兼容。

核心文件是 `gbt7714-2025.bst`。仓库同时保留 `gbt7714-2015.bst` 作为对照基线，2015 文件不作为本项目的改动目标。

## 状态

- `gbt7714-2025.bst`：GB/T 7714-2025 顺序编码制样式，已覆盖附录 B 回归测试样例。
- `gbt7714-2015.bst`：来自 CTeX `gbt7714-bibtex-style` 的 2015 基线文件，用于回归对照。
- `tests/2025/`：2025 附录 B 抽样回归测试。
- `tests/2015/`：2015 基线回归测试，防止整理过程影响旧样式。
- `docs/`：规则差异、实现记录和 OCR 参考资料。

## 使用方式

把 `gbt7714-2025.bst` 放在论文主 `.tex` 同目录，或放到 TeX 能搜索到的路径中：

```tex
\usepackage[numbers,sort&compress]{natbib}
\usepackage{xurl}

\bibliographystyle{gbt7714-2025}
\bibliography{refs}
```

推荐在长 URL 较多的论文中启用 `xurl`。`.bst` 负责条目内容，URL 断行主要由 LaTeX 宏包处理。

## 2025 扩展字段

除常见 BibTeX 字段外，2025 样式增加了以下兼容字段：

```bibtex
pid        = {...},
cstr       = {...},
urn        = {...},
platform   = {...},
scale      = {...},
size       = {...},
archive_no = {...},
holder     = {...},
eventtitle = {...},
eventyear  = {...},
```

`doi`、`cstr`、`urn`、`pid` 会按永久标识符逻辑处理；当标识符已经出现在 URL 中时，测试样例会避免重复输出。

## 支持的新增类型

当前 2025 文件重点支持这些类型分支：

- `@online`、`@website`、`@webpage` -> `[EB/OL]`
- `@archive` -> `[A]` / `[A/OL]`
- `@map` -> `[CM]` / `[CM/OL]`
- `@dataset` -> `[DS/OL]`
- `@preprint` -> `[PP/OL]`

同时补齐了 `@standard`、`@techreport`、`@patent`、`@mastersthesis`、`@phdthesis` 等 2025 格式差异。

## 测试

需要本机安装 XeLaTeX、BibTeX、`ctex`、`natbib`、`hyperref` 和 `xurl`。

```sh
bash tests/2025/bst-2025-appendix-test.sh
bash tests/2015/bst-appendix-test.sh
bash tests/2015/bst-natbib-check.sh
```

测试产物输出到 `build/`，该目录不会进入版本库。

## GitHub Pages 发布

仓库已经包含 GitHub Actions 工作流：

```text
.github/workflows/pages.yml
```

推送到 `main` 或 `master` 后，工作流会运行 `scripts/build-site.sh`，把 `site/` 作为网页入口，并把 `.bst`、README、Markdown 文档、测试源文件和脚本索引复制到 Pages 产物中。`build/`、标准 PDF、页图和裁剪图不会发布。

如果仓库使用自定义域名，添加 `CNAME` 或在 GitHub 仓库变量中设置 `SITE_URL`；否则脚本会按 `https://<owner>.github.io/<repo>/` 生成 canonical、robots.txt 和 sitemap.xml。

## 项目结构

```text
.
├── gbt7714-2025.bst
├── gbt7714-2015.bst
├── docs/
├── tests/
├── scripts/
├── site/
└── build/
```

`docs/` 下的标准 PDF、页图和 OCR 中间图片属于本地复核资料，默认由 `.gitignore` 排除，避免把大体积或版权状态不清晰的参考文件发布到开源仓库。

## 许可证

本项目的 `.bst` 文件继承上游 CTeX `gbt7714-bibtex-style` 的 LPPL 授权，见 `LICENSE` 和文件头部说明。
