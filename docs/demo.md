# 演示 GIF 是怎么做的

GIF 里是**真机运行**（在 `~/demo` 下临时造了 9 个示例文件）：asciinema 录终端，
agg 转 GIF，等宽字体用 [Maple Mono NF CN](https://github.com/subframe7536/maple-font)。

```bash
# 0) 下载字体（MapleMono-NF-CN.zip），解压到 ./fonts
# 1) 录一遍 README 里那 4 条命令
asciinema rec --cols 120 --rows 34 -c "bash demo.sh" demo.cast

# 2) 转 GIF
agg --font-dir fonts \
    --text-font-family "Maple Mono NF CN" \
    --emoji-font-family "Noto Color Emoji" \
    --fps-cap 12 --speed 1.15 \
    demo.cast docs/demo.gif
```

要点：

- 终端至少 120 列：分类汇总那行很长，窄了会折成两行。
- `tree` 要用 `-A`（ASCII 字符集）。Nerd Font 会把 `├──` 这类框线映射成图标，渲染出来是乱码。
- `--fps-cap 12` 把 GIF 压在 200 KB 以内（pre-commit 上限 500 KB）。
- 录之前先准备 `~/demo/downloads/` 里的示例文件，演示只演成功路径。
