"""把一个下载目录里的文件按后缀归到对应文件夹。

默认整理脚本所在目录下的 ``downloads/``；也可以用 ``--path`` 或环境变量
``FILE_ORGANIZER_PATH`` 指定别的根目录。
"""

from __future__ import annotations

import argparse
import os
import shutil
from pathlib import Path

# 默认根目录：脚本所在目录（不再写死某个人的绝对路径）
DEFAULT_ROOT = Path(__file__).resolve().parent

# 文件分类字典
FILE_CATEGORIES = {
    "Pictures": {
        ".jpg",
        ".jpeg",
        ".png",
        ".gif",
        ".webp",
        ".bmp",
        ".heic",
        ".heif",
        ".svg",
        ".ico",
        ".tiff",
        ".tif",
    },
    "Videos": {
        ".mp4",
        ".mkv",
        ".avi",
        ".mov",
        ".wmv",
        ".flv",
        ".webm",
        ".m4v",
        ".3gp",
        ".mpeg",
        ".mpg",
    },
    "Audios": {".mp3", ".wav", ".flac", ".aac", ".ogg", ".m4a", ".wma", ".opus", ".aiff"},
    "Documents": {
        ".pdf",
        ".doc",
        ".docx",
        ".xls",
        ".xlsx",
        ".ppt",
        ".pptx",
        ".txt",
        ".md",
        ".csv",
        ".rtf",
        ".odt",
        ".epub",
        ".pages",
        ".numbers",
        ".key",
    },
    "Archives": {".zip", ".rar", ".7z", ".tar", ".gz", ".bz2", ".xz", ".iso"},
    "Code": {
        ".py",
        ".js",
        ".ts",
        ".html",
        ".css",
        ".java",
        ".c",
        ".cpp",
        ".h",
        ".go",
        ".rs",
        ".json",
        ".xml",
        ".yml",
        ".yaml",
        ".sh",
        ".bat",
        ".ipynb",
    },
    "Executables": {".exe", ".msi", ".dmg", ".pkg", ".deb", ".rpm", ".apk"},
}

# 每个分类的目标子目录（相对根目录）
DESTINATIONS = {
    "Pictures": "pictures",
    "Videos": "videos",
    "Audios": "videos/audios",
    "Documents": "documents",
    "Code": "documents/codes",
    "Archives": "downloads/archives",
    "Executables": "downloads/executables",
}

# 后缀 -> 分类，启动时从 FILE_CATEGORIES 反查出来
EXT_TO_CATEGORY = {ext: category for category, exts in FILE_CATEGORIES.items() for ext in exts}


def organize(root: Path, dry_run: bool = False) -> dict[str, int]:
    """整理 root/downloads，返回各分类移动的文件数。"""
    downloads = root / "downloads"
    if not downloads.is_dir():
        raise SystemExit(f"找不到下载目录: {downloads}")

    files = [item for item in downloads.iterdir() if item.is_file() and item.suffix]
    if not files:
        print(f"{downloads} 里没有带后缀的文件，没什么可整理的。")
        return {}

    print(f"发现的后缀: {sorted({item.suffix.lower() for item in files})}")

    grouped: dict[str, list[Path]] = {}
    unknown: set[str] = set()
    for item in files:
        # 后缀统一小写，IMG.JPG 和 img.jpg 归到同一类
        ext = item.suffix.lower()
        category = EXT_TO_CATEGORY.get(ext)
        if category is None:
            unknown.add(ext)
            continue
        grouped.setdefault(category, []).append(item)

    counts: dict[str, int] = {}
    for category in sorted(grouped):
        dest_dir = root / DESTINATIONS[category]
        for item in sorted(grouped[category]):
            if dry_run:
                print(f"将移动: {item.name} -> {dest_dir.relative_to(root)}/")
            else:
                dest_dir.mkdir(parents=True, exist_ok=True)
                shutil.move(str(item), str(dest_dir / item.name))
                print(f"已移动: {item.name} -> {dest_dir.relative_to(root)}/")
        counts[category] = len(grouped[category])

    total = sum(counts.values())
    if total:
        detail = " / ".join(f"{name} {count}" for name, count in sorted(counts.items()))
        verb = "将移动" if dry_run else "移动"
        print(f"\n完成：{verb} {total} 个文件（{detail}）")
    if unknown:
        print(f"跳过未知后缀: {sorted(unknown)}（不在分类规则里）")
    return counts


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="按后缀把 downloads/ 里的文件归类到对应文件夹。")
    parser.add_argument(
        "-p",
        "--path",
        default=os.environ.get("FILE_ORGANIZER_PATH"),
        help="要整理的根目录（默认：脚本所在目录；也可用 FILE_ORGANIZER_PATH）",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="只预览要移动的文件，不真的移动",
    )
    args = parser.parse_args(argv)

    root = Path(args.path).expanduser().resolve() if args.path else DEFAULT_ROOT
    if args.dry_run:
        print("[dry-run] 只预览，不真的移动")
    organize(root, dry_run=args.dry_run)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
