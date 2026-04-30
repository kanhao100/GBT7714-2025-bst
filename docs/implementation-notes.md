# GB/T 7714-2025 BST Issue Checklist

This checklist records each visible gap as `standard requirement / current output / difference / fix`.

## Round 1: Global Behavior

- Standard requirement: western names use title case surnames, e.g. `Kinchy A`, not `KINCHY A`.
  Current output: `Kinchy A`, `Einstein A`, `Williams-Ellis A`, `De Morgan A`.
  Difference: resolved for normal western BibTeX names.
  Fix: set `uppercase.name = #0` in `gbt7714-2025.bst`.

- Standard requirement: online books, articles, reports, standards, patents, maps, datasets, and preprints keep their own type mark plus `/OL`.
  Current output: fixture includes `[M/OL]`, `[J/OL]`, `[C/OL]`, `[D/OL]`, `[R/OL]`, `[S/OL]`, `[P/OL]`, `[A/OL]`, `[CM/OL]`, `[DS/OL]`, `[PP/OL]`.
  Difference: resolved for the tested type branches.
  Fix: use type-specific functions and `check.electronic` rather than falling back to `[EB/OL]`.

- Standard requirement: permanent identifiers include DOI, CSTR, URN, and PID; identifiers already present in URL should not be repeated.
  Current output: DOI/CSTR/URN print with labels; DOI/CSTR embedded in URL is not repeated in the tested cases.
  Difference: resolved for exact substring matches in URL.
  Fix: add `doi`, `cstr`, `urn`, and `pid` handling through `format.pid`.

## Round 2: New 2025 Types

- Standard requirement: website/webpage entries use `[EB/OL]`.
  Current output: all website/webpage fixture entries use `[EB/OL]`.
  Difference: resolved.
  Fix: add `online`, `website`, and `webpage` branches.

- Standard requirement: archive entries use `[A]` or `[A/OL]`.
  Current output: archive fixture entries use `[A]` and `[A/OL]`, including `archive_no` and `holder`.
  Difference: resolved for the sampled fields.
  Fix: add an `archive` branch with `archive_no` and `holder`.

- Standard requirement: maps use `[CM]` or `[CM/OL]`, with optional `scale` and `size`.
  Current output: map fixture entries use `[CM]` and `[CM/OL]`, including `scale` and `size`.
  Difference: resolved for standalone maps and a map-in-book sample.
  Fix: add a `map` branch with `scale` and `size`.

- Standard requirement: datasets use `[DS/OL]` and include version, platform date, URL, and optional PID.
  Current output: dataset fixture entries use `[DS/OL]`, version, platform date, URL, and DOI/CSTR handling.
  Difference: resolved for appendix-style samples.
  Fix: add a `dataset` branch with `platform`, `version`, and PID fields.

- Standard requirement: preprints use `[PP/OL]` and include version, platform date, URL, and optional PID.
  Current output: preprint fixture entries use `[PP/OL]`, version, platform date, URL, and CSTR/URN/DOI handling.
  Difference: resolved for appendix-style samples.
  Fix: add a `preprint` branch with `platform`, `version`, and PID fields.

## Round 3: Existing Type Differences

- Standard requirement: standards are written as `标准编号 标准名称[S/OL]`.
  Current output: `GB/T 3792--2021 信息与文献 资源描述[S]` and online standard samples match that order.
  Difference: resolved.
  Fix: add a 2025 `standard` branch instead of the 2015 `misc` fallback.

- Standard requirement: reports, theses, and patents put report/patent numbers and cited pages in 2025 order.
  Current output: reports, theses, and patents compile in the 2025 order, with online marks retained.
  Difference: resolved for the fixture; more edge examples can be added later for unusual date/page combinations.
  Fix: add dedicated `techreport`, `mastersthesis`, and `patent` formatting.

## Verification

- `bibtex bst-2025-appendix-test`: 0 warnings, 0 missing fields.
- `xelatex -> bibtex -> xelatex -> xelatex`: completed and generated `bst-2025-appendix-test.pdf`.
- Final LaTeX log: no undefined citations and no `Overfull \hbox`.
- Residual non-fatal messages: local Fandol fontspec script warnings and several `Underfull \hbox` messages from long bibliography lines/URLs.

## PDF Spot Check, 2026-04-30

- Fixed after visual audit: journal issue/page spacing now renders like `2013 (1): 56-75`; the first page number is no longer swallowed by TeX's `\penalty` integer parsing.
- Fixed after visual audit: online dates now render as `(YYYY-MM-DD) [YYYY-MM-DD]` instead of `(YYYY-MM-DD)[YYYY-MM-DD]`.
- Fixed after visual audit: archive entries keep full dates such as `1931-11-07`.
- Fixed after visual audit: standard fixture titles preserve required CJK word spacing by using explicit TeX spaces in the `.bib`.
- Remaining limitation: fully justified bibliography paragraphs with long URLs or long report numbers can still produce visible loose spacing and `Underfull \hbox`; content is correct, but a production thesis may want local bibliography ragged-right/sloppy settings for nicer line breaking.
