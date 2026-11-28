<div align="center">

# GB/T 7714-2025 BibTeX Style

面向 GB/T 7714-2025 的 BibTeX `.bst` 参考文献样式，顺序编码制（numeric / unsrt）优先，兼容 `natbib` 数字引用。

<p align="center"><a href="https://github.com/kanhao100/GBT7714-2025-bst/actions/workflows/pages.yml"><img src="https://img.shields.io/github/actions/workflow/status/kanhao100/GBT7714-2025-bst/pages.yml?branch=main&amp;label=pages" alt="Pages 部署状态"></a> <a href="https://kanhao100.github.io/GBT7714-2025-bst/standards/gbt7714-2025.html"><img src="https://img.shields.io/badge/standard-GB%2FT_7714--2025-blue" alt="标准 GB/T 7714-2025"></a> <a href="https://kanhao100.github.io/GBT7714-2025-bst/gbt7714-2025.bst"><img src="https://img.shields.io/badge/style-numeric_%2F_unsrt-brightgreen" alt="顺序编码制 numeric / unsrt"></a> <a href="https://ctan.org/pkg/natbib"><img src="https://img.shields.io/badge/BibTeX-natbib_compatible-orange" alt="兼容 natbib"></a> <a href="https://github.com/kanhao100/GBT7714-2025-bst/blob/main/LICENSE"><img src="https://img.shields.io/badge/license-LPPL--1.3c-lightgrey" alt="许可证 LPPL 1.3c"></a> <a href="https://github.com/kanhao100/GBT7714-2025-bst/commits/main"><img src="https://img.shields.io/github/last-commit/kanhao100/GBT7714-2025-bst" alt="最近提交"></a> <a href="https://github.com/kanhao100/GBT7714-2025-bst/stargazers"><img src="https://img.shields.io/github/stars/kanhao100/GBT7714-2025-bst?style=social" alt="GitHub Stars"></a></p>

<p align="center"><a href="https://kanhao100.github.io/GBT7714-2025-bst/"><b>打开站点</b></a> · <a href="https://kanhao100.github.io/GBT7714-2025-bst/gbt7714-2025.bst">下载 .bst</a> · <a href="https://kanhao100.github.io/GBT7714-2025-bst/standards/gbt7714-2025.html">2025 标准</a> · <a href="https://kanhao100.github.io/GBT7714-2025-bst/standards/gbt7714-2015.html">2015 标准</a> · <a href="https://kanhao100.github.io/GBT7714-2025-bst/docs/2015-vs-2025.html">差异说明</a> · <a href="https://kanhao100.github.io/GBT7714-2025-bst/skills/gbt7714-2025-review/SKILL.html">审查 Skill</a> · <a href="https://github.com/kanhao100/GBT7714-2025-bst">GitHub</a></p>

</div>

## 使用方式

下载 [gbt7714-2025.bst](https://kanhao100.github.io/GBT7714-2025-bst/gbt7714-2025.bst)，放在论文主 `.tex` 同目录，或放到 TeX 能搜索到的路径中：

```tex
\usepackage[numbers,sort&compress]{natbib}
\usepackage{xurl}

\bibliographystyle{gbt7714-2025}
\bibliography{refs}
```

依赖的宏包：[natbib](https://ctan.org/pkg/natbib)、[xurl](https://ctan.org/pkg/xurl)。推荐在长 URL 较多的论文中启用 `xurl`。`.bst` 负责条目内容，URL 断行主要由 LaTeX 宏包处理。

想看一份完整的输入输出示例，可以参考 2025 附录 B 回归测试用的 [tests/2025/bst-2025-appendix-test.tex](tests/2025/bst-2025-appendix-test.tex) 和 [tests/2025/bst-2025-appendix-test.bib](tests/2025/bst-2025-appendix-test.bib)。

## 支持的新增类型

当前 2025 文件重点支持这些类型分支：

- `@online`、`@website`、`@webpage` -> `[EB/OL]`
- `@archive` -> `[A]` / `[A/OL]`
- `@map` -> `[CM]` / `[CM/OL]`
- `@dataset` -> `[DS/OL]`
- `@preprint` -> `[PP/OL]`

同时补齐了 `@standard`、`@techreport`、`@patent`、`@mastersthesis`、`@phdthesis` 等 2025 格式差异。具体规则对照见 [docs/2015-vs-2025.md](docs/2015-vs-2025.md)。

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

## 仓库内容

- [gbt7714-2025.bst](gbt7714-2025.bst)：GB/T 7714-2025 顺序编码制样式，已覆盖附录 B 回归测试样例。
- [gbt7714-2015.bst](gbt7714-2015.bst)：来自 CTeX [gbt7714-bibtex-style](https://github.com/CTeX-org/gbt7714-bibtex-style) 的 2015 基线文件，用于回归对照，不作为本项目的改动目标。
- [tests/README.md](tests/README.md)：回归测试说明。其中 `tests/2025/` 是 2025 附录 B 抽样回归测试，`tests/2015/` 是 2015 基线回归测试，防止整理过程影响旧样式。
- [standards/README.md](standards/README.md)：2015 与 2025 两版标准资料，Pages 发布时会渲染为可阅读 HTML。
- [docs/README.md](docs/README.md)：规则差异、审查清单、实现记录和标准参考资料的索引，包括 [2015 与 2025 差异](docs/2015-vs-2025.md)、[实现记录](docs/implementation-notes.md)、[审查 skill 说明](docs/review-skill.md)。
- [skills/gbt7714-2025-review/SKILL.md](skills/gbt7714-2025-review/SKILL.md)：中文审查 skill，用于判断参考文献输出是否整体符合 GB/T 7714-2025，配套 [审查清单](skills/gbt7714-2025-review/references/review-checklist.md)。

## 测试

需要本机安装 XeLaTeX、BibTeX、`ctex`、`natbib`、`hyperref` 和 `xurl`。

```sh
bash tests/2025/bst-2025-appendix-test.sh
bash tests/2015/bst-appendix-test.sh
bash tests/2015/bst-natbib-check.sh
```

对应脚本：[tests/2025/bst-2025-appendix-test.sh](tests/2025/bst-2025-appendix-test.sh)、[tests/2015/bst-appendix-test.sh](tests/2015/bst-appendix-test.sh)、[tests/2015/bst-natbib-check.sh](tests/2015/bst-natbib-check.sh)。

测试产物输出到 `build/`，该目录不会进入版本库。

## 维护者：GitHub Pages 发布

在线站点由 GitHub Actions 工作流 [.github/workflows/pages.yml](https://github.com/kanhao100/GBT7714-2025-bst/blob/main/.github/workflows/pages.yml) 自动发布，部署结果可在 [Actions 页面](https://github.com/kanhao100/GBT7714-2025-bst/actions/workflows/pages.yml) 查看。

推送到 `main` 或 `master` 后，工作流会运行 [scripts/build-site.sh](https://github.com/kanhao100/GBT7714-2025-bst/blob/main/scripts/build-site.sh)，把 `site/` 作为网页入口，并把 `.bst`、README、标准资料、Markdown 文档和测试源文件复制到 Pages 产物中。Markdown 文件会由 [scripts/render-standards.py](https://github.com/kanhao100/GBT7714-2025-bst/blob/main/scripts/render-standards.py) 生成对应的 HTML 阅读页和目录，旧的 `.md` 访问路径会跳转到 HTML 页面。`build/`、标准 PDF 和中间图片不会发布。

如果仓库使用自定义域名，添加 `CNAME` 或在 [GitHub 仓库变量](https://github.com/kanhao100/GBT7714-2025-bst/settings/variables/actions) 中设置 `SITE_URL`；否则脚本会按 `https://<owner>.github.io/<repo>/` 生成 canonical、robots.txt 和 sitemap.xml。

访问统计采用轻量方式：页面始终显示公开访问量徽章；若需要查看最近几天访问、来源页面和来源地区，可在上述仓库变量中设置 `GOATCOUNTER_CODE`，构建脚本会自动注入 [GoatCounter](https://www.goatcounter.com/) 统计脚本和面板入口。

`GOATCOUNTER_CODE` 对应 GoatCounter 站点子域名，例如统计面板为 `https://example.goatcounter.com` 时，变量值填写 `example`。

## 项目结构

```text
.
├── gbt7714-2025.bst
├── gbt7714-2015.bst
├── docs/
├── standards/
├── skills/
├── tests/
├── scripts/
├── site/
└── build/
```

`docs/` 下的标准 PDF 和中间图片属于本地复核资料，默认由 `.gitignore` 排除，避免把大体积或版权状态不清晰的参考文件发布到开源仓库。

## 许可证

本项目的 `.bst` 文件继承上游 CTeX [gbt7714-bibtex-style](https://github.com/CTeX-org/gbt7714-bibtex-style) 的 [LPPL](https://www.latex-project.org/lppl/) 授权，见 [LICENSE](LICENSE) 和文件头部说明。
