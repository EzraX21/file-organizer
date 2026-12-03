# File Organizer

[![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![uv](https://img.shields.io/badge/managed%20with-uv-DE5FE9)](https://docs.astral.sh/uv/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

一个用 Python 写的极简文件自动整理脚本。扫描指定目录（默认是 `downloads/`），按文件后缀把它归类，并移动到对应的分类文件夹里——让杂乱的下载目录一键变得井井有条。

只依赖 Python 标准库，没有第三方包，随取随用。

## 🎬 演示

![file-organizer 终端演示](docs/demo.gif)

4 步都是真机运行：

1. `ls ~/demo/downloads/`：先看一眼混乱的下载目录（图片、视频、文档、压缩包、代码混在一起）。
2. `python3 main.py --path ~/demo --dry-run`：**只预览**要移动到哪，不动文件。
3. `python3 main.py --path ~/demo`：真正执行，逐个报告移动结果并给出分类汇总。
4. `cd ~/demo && tree -L 2`：看整理后的目录结构。

## 目录

- [演示](#-演示)
- [功能特性](#功能特性)
- [工作原理](#工作原理)
- [项目结构](#项目结构)
- [快速开始](#快速开始)
- [输出示例](#输出示例)
- [分类规则](#分类规则)
- [自定义配置](#自定义配置)
- [注意事项](#注意事项)
- [技术栈](#技术栈)
- [贡献](#贡献)
- [许可证](#许可证)

## 功能特性

- **按后缀自动分类**：内置图片、视频、音频、文档、压缩包、代码、可执行文件 7 大类。
- **目录自动创建**：目标文件夹不存在时自动 `mkdir -p`，无需手动准备。
- **保留原始文件名**：只移动位置，不重命名文件。
- **先预览再动手**：`--dry-run` 只打印计划，不移动任何文件。
- **规则集中管理**：分类和后缀都写在两个字典里，增删分类不用改核心逻辑。
- **零外部依赖**：仅使用标准库 `pathlib` 与 `shutil`。

## 工作原理

```mermaid
flowchart LR
    A[扫描 downloads/] --> B[收集文件后缀<br/>统一转小写]
    B --> C{后缀在哪一类?}
    C -->|命中| D[创建目标文件夹]
    D --> E[移动文件并打印日志]
    C -->|未命中| F[跳过并汇总提示]
```

脚本只扫描 `downloads/` 的**第一层**文件，不会递归子目录；无后缀的文件会被忽略。

## 项目结构

```
file-organizer/
├── main.py            # 分类规则 + 整理逻辑 + 命令行参数
├── pyproject.toml     # 项目元数据与依赖声明
├── uv.lock            # uv 锁文件
├── .python-version    # 开发用的 Python 版本
├── docs/demo.gif      # 演示 GIF
├── LICENSE            # MIT 许可证
├── .gitignore
├── README.md
│
├── example_downloads/ # 示例：下载目录及其归档子目录
│   ├── archives/      # 压缩包归档目录示例
│   └── executables/   # 可执行文件归档目录示例
├── example_documents/ # 示例：文档目标目录
│   └── codes/         # 代码文件目标目录示例
├── example_pictures/  # 示例：图片目标目录
└── example_videos/    # 示例：视频目标目录
    └── audios/        # 音频目标目录示例
```

> `example_*` 目录是提交在仓库里的**示例数据**，只用于展示整理后的目录结构与文件名，可以随时删除，不参与脚本运行。
>
> 脚本实际读写的 `downloads/`、`documents/`、`pictures/`、`videos/` 等目录在运行时才会生成，已在 `.gitignore` 中排除。

## 快速开始

### 环境要求

- Python **3.9+**
- [uv](https://docs.astral.sh/uv/getting-started/installation/)（可选）

### 1. 获取代码

```bash
git clone https://github.com/EzraX21/file-organizer.git
cd file-organizer
```

### 2. 准备待整理的文件

默认整理**脚本所在目录**下的 `downloads/`，所以直接建一个：

```bash
mkdir -p downloads
# 把要整理的文件丢进 downloads/
```

想整理别的目录，用 `--path` 或环境变量指定，脚本不用改：

```bash
# 换一个根目录：脚本会读 <根目录>/downloads/，结果也写到这个根目录下
python main.py --path ~/整理区

# 等价的环境变量写法
FILE_ORGANIZER_PATH=~/整理区 python main.py
```

### 3. 先预览，再执行

```bash
python main.py --dry-run   # 只打印「将移动: xxx -> yyy/」，不动文件
python main.py             # 确认无误后真正执行
```

## 输出示例

先列出扫描到的后缀，再逐个文件报告移动结果，最后给分类汇总；不在规则里的后缀会单独提示：

```text
$ python3 main.py --path ~/demo
发现的后缀: ['.exe', '.jpg', '.mp4', '.mp3', '.pdf', '.png', '.py', '.xlsx', '.zip']
已移动: 备份.zip -> downloads/archives/
已移动: 播客.mp3 -> videos/audios/
已移动: 项目源码.py -> documents/codes/
已移动: 合同.pdf -> documents/
已移动: 周报.xlsx -> documents/
已移动: 安装包.exe -> downloads/executables/
已移动: 头像.jpg -> pictures/
已移动: 微信截图.png -> pictures/
已移动: 旅行.mp4 -> videos/

完成：移动 9 个文件（Archives 1 / Audios 1 / Code 1 / Documents 2 / Executables 1 / Pictures 2 / Videos 1）
跳过未知后缀: ['.unknown']（不在分类规则里）
```

## 分类规则

内置 7 个分类，定义在 `main.py` 的 `FILE_CATEGORIES` 字典中：

| 分类 | 目标文件夹 | 包含后缀 |
| --- | --- | --- |
| **Pictures** | `pictures/` | `.jpg` `.jpeg` `.png` `.gif` `.webp` `.bmp` `.heic` `.heif` `.svg` `.ico` `.tiff` `.tif` |
| **Videos** | `videos/` | `.mp4` `.mkv` `.avi` `.mov` `.wmv` `.flv` `.webm` `.m4v` `.3gp` `.mpeg` `.mpg` |
| **Audios** | `videos/audios/` | `.mp3` `.wav` `.flac` `.aac` `.ogg` `.m4a` `.wma` `.opus` `.aiff` |
| **Documents** | `documents/` | `.pdf` `.doc` `.docx` `.xls` `.xlsx` `.ppt` `.pptx` `.txt` `.md` `.csv` `.rtf` `.odt` `.epub` `.pages` `.numbers` `.key` |
| **Archives** | `downloads/archives/` | `.zip` `.rar` `.7z` `.tar` `.gz` `.bz2` `.xz` `.iso` |
| **Code** | `documents/codes/` | `.py` `.js` `.ts` `.html` `.css` `.java` `.c` `.cpp` `.h` `.go` `.rs` `.json` `.xml` `.yml` `.yaml` `.sh` `.bat` `.ipynb` |
| **Executables** | `downloads/executables/` | `.exe` `.msi` `.dmg` `.pkg` `.deb` `.rpm` `.apk` |

分类与目标路径是解耦的：后缀归哪一类由 `FILE_CATEGORIES` 决定，文件最终放到哪由 `DESTINATIONS` 决定，两者可以独立调整。

## 自定义配置

### 添加一个新分类

在 `FILE_CATEGORIES` 中加一组后缀，再在 `DESTINATIONS` 中为它指定目标目录（相对根目录）：

```python
FILE_CATEGORIES = {
    # ... 已有分类
    "Fonts": {".ttf", ".otf", ".woff", ".woff2"},
}

DESTINATIONS = {
    # ... 已有映射
    "Fonts": "fonts",
}
```

### 给已有分类补充后缀

直接把后缀加进对应的集合即可，例如让 `Documents` 也接收 `.tex`：

```python
"Documents": {".pdf", ".doc", ".docx", ..., ".tex"},
```

### 改变整理入口目录

不需要改代码，运行时指定即可：

```bash
python main.py --path /data/整理区
# 或
FILE_ORGANIZER_PATH=/data/整理区 python main.py
```

## 注意事项

- **只扫描一层**：`downloads/` 下的子目录不会被处理，需要整理嵌套结构请自行改为 `rglob`。
- **后缀大小写不敏感**：`.PNG` 和 `.png` 会归到同一类。
- **同名文件会被覆盖**：`shutil.move` 移动到已存在的同名文件时会直接覆盖，首次使用建议先备份重要文件，或先用 `--dry-run` 看一眼。
- **无后缀文件不处理**：如 `Makefile`、`README` 这类文件会被跳过。
- **未收录的后缀不处理**：若某个后缀不在 `FILE_CATEGORIES` 中，对应文件会留在原处，运行结束时会列出来。

## 技术栈

| 组件 | 用途 |
| --- | --- |
| Python 3.9+ | 运行环境 |
| `pathlib` | 路径遍历、后缀提取与目录构造 |
| `shutil` | 文件移动 |
| `argparse` | `--path` / `--dry-run` 命令行参数 |

## 贡献

欢迎提交 Issue 或 Pull Request

## 许可证

本项目采用 [MIT License](LICENSE) 授权。

```
Copyright (c) 2026 ezrax21
```

你可以自由使用、修改、分发本项目，包括商业用途，但需保留版权声明与许可声明。完整条款见 [LICENSE](LICENSE) 文件。
