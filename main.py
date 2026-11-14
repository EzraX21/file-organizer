import shutil
from pathlib import Path

# 1. 基础路径定义
path_ = Path("/home/ezrax21/Projects/file-organizer/")
downloads_path = path_ / "downloads"

# 2. 文件分类字典
file_categories = {
    "Pictures": {".jpg", ".jpeg", ".png", ".gif", ".webp", ".bmp", ".heic", ".heif", ".svg", ".ico", ".tiff", ".tif"},
    "Videos": {".mp4", ".mkv", ".avi", ".mov", ".wmv", ".flv", ".webm", ".m4v", ".3gp", ".mpeg", ".mpg"},
    "Audios": {".mp3", ".wav", ".flac", ".aac", ".ogg", ".m4a", ".wma", ".opus", ".aiff"},
    "Documents": {".pdf", ".doc", ".docx", ".xls", ".xlsx", ".ppt", ".pptx", ".txt", ".md", ".csv", ".rtf", ".odt", ".epub", ".pages", ".numbers", ".key"},
    "Archives": {".zip", ".rar", ".7z", ".tar", ".gz", ".bz2", ".xz", ".iso"},
    "Code": {".py", ".js", ".ts", ".html", ".css", ".java", ".c", ".cpp", ".h", ".go", ".rs", ".json", ".xml", ".yml", ".yaml", ".sh", ".bat", ".ipynb"},
    "Executables": {".exe", ".msi", ".dmg", ".pkg", ".deb", ".rpm", ".apk"}
}

# 3. 定义每个分类对应的目标文件夹
category_destinations = {
    "Pictures": path_ / "pictures",
    "Videos": path_ / "videos",
    "Documents": path_ / "documents",
    "Archives": downloads_path / "archives",
    "Audios": path_ / "videos" / "audios",
    "Code": path_ / "documents" / "codes",
    "Executables": downloads_path / "executables",
}

def get_formats(dir_path):
    """获取目录下所有文件的后缀集合"""
    b = set()
    # 使用 pathlib 遍历文件
    for item in dir_path.iterdir():
        if item.is_file() and item.suffix: # 确保是文件且有后缀
            b.add(item.suffix.lower())     # 统一转小写
    return b

def move_file(ext, dest_dir):
    """将指定后缀的文件移动到目标目录"""
    # 确保目标目录存在（绝对路径，不会乱建文件夹）
    dest_dir.mkdir(parents=True, exist_ok=True)

    # 遍历下载目录，寻找匹配的文件
    for file_path in downloads_path.glob(f"*{ext}"):
        if file_path.is_file():
            shutil.move(str(file_path), str(dest_dir / file_path.name))
            print(f"已移动: {file_path.name} -> {dest_dir.name}/")

if __name__ == "__main__":
    # 获取当前下载目录里的所有后缀
    c = get_formats(downloads_path)
    print(f"发现的后缀: {c}")

    # 遍历找到的后缀）
    for i in c:
        # 找到这个后缀属于哪个分类
        for category_name, exts in file_categories.items():
            if i in exts:
                # 获取对应的绝对路径
                target_path = category_destinations[category_name]
                # 移动文件
                move_file(i, target_path)
                break
