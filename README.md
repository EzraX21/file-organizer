# File Organizer

[![Python](https://img.shields.io/badge/Python-3.15%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![uv](https://img.shields.io/badge/managed%20with-uv-DE5FE9)](https://docs.astral.sh/uv/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

一个用 Python 写的极简文件自动整理脚本。扫描指定目录（默认是 `downloads/`），按文件后缀把它归类，并移动到对应的分类文件夹里——让杂乱的下载目录一键变得井井有条。

只依赖 Python 标准库，没有第三方包，随取随用。

## 目录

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
- **规则集中管理**：分类和后缀都写在两个字典里，增删分类不用改核心逻辑。
- **零外部依赖**：仅使用标准库 `pathlib` 与 `shutil`。
- **现代工具链**：使用 [uv](https://docs.astral.sh/uv/) 管理 Python 版本与虚拟环境。

## 工作原理

```mermaid
flowchart LR
    A[扫描 downloads/] --> B[收集文件后缀<br/>统一转小写]
    B --> C{后缀在哪一类?}
    C -->|命中| D[创建目标文件夹]
    D --> E[移动文件并打印日志]
    C -->|未命中| F[跳过该文件]
```

脚本只扫描 `downloads/` 的**第一层**文件，不会递归子目录；无后缀的文件会被忽略。

## 项目结构

```
file-organizer/
├── main.py            # 全部逻辑：路径配置 + 分类字典 + 移动函数
├── pyproject.toml     # 项目元数据与依赖声明
├── uv.lock            # uv 锁文件
├── .python-version    # Python 版本声明（3.15）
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

- Python **3.15+**
- [uv](https://docs.astral.sh/uv/getting-started/installation/)（推荐）

### 1. 获取代码

```bash
git clone https://github.com/EzraX21/file-organizer.git
cd file-organizer
```

### 2. 配置路径

打开 `main.py`，修改文件顶部的 `path_`：

```python
# main.py
path_ = Path("/home/ezrax21/Projects/file-organizer/")
```

把 `path_` 改成**你希望存放分类结果的根目录**。脚本会：

- 从 `path_ / "downloads"` 读取待整理文件；
- 把结果写入 `path_` 下的 `pictures/`、`videos/`、`documents/` 等目录。

> 仓库自带的 `example_*` 目录只是示例数据，脚本不会读写它们。想直接试跑的话，把 `example_pictures/`、`example_documents/` 等目录里的示例文件复制到 `downloads/`，再运行脚本即可看到整理效果。

### 3. 运行

使用 uv（会自动准备符合 `.python-version` 的环境）：

```bash
uv run main.py
```

或不使用 uv，直接用本地 Python：

```bash
python main.py
```

## 输出示例

脚本会先打印扫描到的全部后缀，再逐个文件报告移动结果：

```text
发现的后缀: {'.mp4', '.txt', '.png', '.pdf'}
已移动: sample.png -> pictures/
已移动: sample.mp4 -> videos/
已移动: sample.txt -> documents/
已移动: sample.pdf -> documents/
```

## 分类规则

内置 7 个分类，定义在 `main.py` 的 `file_categories` 字典中：

| 分类 | 目标文件夹 | 包含后缀 |
| --- | --- | --- |
| **Pictures** | `pictures/` | `.jpg` `.jpeg` `.png` `.gif` `.webp` `.bmp` `.heic` `.heif` `.svg` `.ico` `.tiff` `.tif` |
| **Videos** | `videos/` | `.mp4` `.mkv` `.avi` `.mov` `.wmv` `.flv` `.webm` `.m4v` `.3gp` `.mpeg` `.mpg` |
| **Audios** | `videos/audios/` | `.mp3` `.wav` `.flac` `.aac` `.ogg` `.m4a` `.wma` `.opus` `.aiff` |
| **Documents** | `documents/` | `.pdf` `.doc` `.docx` `.xls` `.xlsx` `.ppt` `.pptx` `.txt` `.md` `.csv` `.rtf` `.odt` `.epub` `.pages` `.numbers` `.key` |
| **Archives** | `downloads/archives/` | `.zip` `.rar` `.7z` `.tar` `.gz` `.bz2` `.xz` `.iso` |
| **Code** | `documents/codes/` | `.py` `.js` `.ts` `.html` `.css` `.java` `.c` `.cpp` `.h` `.go` `.rs` `.json` `.xml` `.yml` `.yaml` `.sh` `.bat` `.ipynb` |
| **Executables** | `downloads/executables/` | `.exe` `.msi` `.dmg` `.pkg` `.deb` `.rpm` `.apk` |

分类与目标路径是解耦的：后缀归哪一类由 `file_categories` 决定，文件最终放到哪由 `category_destinations` 决定，两者可以独立调整。

## 自定义配置

### 添加一个新分类

在 `file_categories` 中加一组后缀，再在 `category_destinations` 中为它指定目标目录：

```python
file_categories = {
    # ... 已有分类
    "Fonts": {".ttf", ".otf", ".woff", ".woff2"},
}

category_destinations = {
    # ... 已有映射
    "Fonts": path_ / "fonts",
}
```

### 给已有分类补充后缀

直接把后缀加进对应的集合即可，例如让 `Documents` 也接收 `.tex`：

```python
"Documents": {".pdf", ".doc", ".docx", ..., ".tex"},
```

### 改变整理入口目录

若不想使用 `path_ / "downloads"`，修改这一行：

```python
downloads_path = path_ / "downloads"
```

## 注意事项

- **只扫描一层**：`downloads/` 下的子目录不会被处理，需要整理嵌套结构请自行改为 `rglob`。
- **区分大小写**：后缀在扫描时会统一转小写，但实际移动依赖文件系统匹配，因此在大小写敏感的平台上，`.PNG` 这类大写后缀可能匹配不到，建议整理前先统一后缀大小写。
- **同名文件会被覆盖**：`shutil.move` 移动到已存在的同名文件时会直接覆盖，首次使用建议先备份重要文件。
- **无后缀文件不处理**：如 `Makefile`、`README` 这类文件会被跳过。
- **未收录的后缀不处理**：若某个后缀不在 `file_categories` 中，对应文件会留在原处，不会报错。

## 技术栈

| 组件 | 用途 |
| --- | --- |
| Python 3.15 | 运行环境 |
| `pathlib` | 路径遍历、后缀提取与目录构造 |
| `shutil` | 文件移动 |
| uv | 虚拟环境与依赖管理 |

## 贡献

欢迎提交 Issue 或 Pull Request

## 许可证

本项目采用 [MIT License](LICENSE) 授权。

```
Copyright (c) 2026 ezrax21
```

你可以自由使用、修改、分发本项目，包括商业用途，但需保留版权声明与许可声明。完整条款见 [LICENSE](LICENSE) 文件。
