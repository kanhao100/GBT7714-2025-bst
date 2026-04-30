# Task List

## 本轮目标

- [x] 确认 `docs/gbt7714-2025-ocr/raw` 已清空，避免 OCR 残留干扰
- [x] 从 `page-019` 开始，严格以页图为唯一依据，逐页目视转写为独立 `.md`
- [x] 同步维护一个长 Markdown 文件；每完成一页，就立即追加一页
- [x] 每次追加后，复查新增页与上一页的衔接，检查断行、续句、标题延续、条目跨页等问题
- [x] 仅在确实无法判定时，写入 `UNCERTAIN.md`

## 输出文件

- 单页文件目录：`docs/gbt7714-2025-ocr/pages/`
- 本轮长文件：`docs/gbt7714-2025-ocr/GBT7714-2025-merged-from-page019.md`
- 全量长文件：`docs/gbt7714-2025-ocr/GBT7714-2025-merged.md`
- 难辨位置记录：`docs/gbt7714-2025-ocr/UNCERTAIN.md`

## 执行规则

- [x] 不参考 OCR 文本，只看 `images/page-XXX.png`
- [x] 每页先生成对应 `pages/page-XXX.md`
- [x] 然后把该页内容追加到长文件
- [x] 追加时检查与前一页的边界是否有拼接冲突
- [x] 发现明显冲突时，优先回看前一页和当前页页图后再落盘

## 页面进度

- [x] `page-019`
- [x] `page-020`
- [x] `page-021`
- [x] `page-022`
- [x] `page-023`
- [x] `page-024`
- [x] `page-025`
- [x] `page-026`
- [x] `page-027`
- [x] `page-028`
- [x] `page-029`
- [x] `page-030`
- [x] `page-031`
- [x] `page-032`
- [x] `page-033`
- [x] `page-034`
- [x] `page-035`
- [x] `page-036`
- [x] `page-037`
- [x] `page-038`
- [x] `page-039`
- [x] `page-040`
- [x] `page-041`
- [x] `page-042`
- [x] `page-043`
- [x] `page-044`
- [x] `page-045`

## 备注

- 已确认：`raw` 目录为空。
- 旧的 `GBT7714-2025-merged.md` 不作为本轮拼接依据。
- 本轮以增量拼接形成的新长文件作为后续复核基础。
- 已复查附录 B（`page-035` 至 `page-043`），并修正若干 URL、括号与跨页衔接细节。
- 已回看 `page-009`、`page-017` 页图，修正了责任者示例与连续出版物规则示例中的结构标点。
- 已从最新单页文件重建 `GBT7714-2025-merged-from-page019.md` 与 `GBT7714-2025-merged.md`。
