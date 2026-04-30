# Tests

测试集按标准版本拆分：

- `2025/`：GB/T 7714-2025 附录 B 抽样回归测试。
- `2015/`：GB/T 7714-2015 基线回归测试。

运行方式：

```sh
bash tests/2025/bst-2025-appendix-test.sh
bash tests/2015/bst-appendix-test.sh
bash tests/2015/bst-natbib-check.sh
```

脚本会把编译产物写入仓库根目录下的 `build/`，并通过 `BSTINPUTS`、`BIBINPUTS`、`TEXINPUTS` 指向根目录和测试目录，因此可以从任意当前目录调用。
