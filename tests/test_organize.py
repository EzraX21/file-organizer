"""file-organizer 的行为测试：只用 tmp_path，不碰真实目录。"""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import main  # noqa: E402  (脚本没有包结构，直接按路径导入)


@pytest.fixture
def demo_root(tmp_path: Path) -> Path:
    downloads = tmp_path / "downloads"
    downloads.mkdir()
    for name in ("a.png", "b.jpg", "c.pdf", "d.mp3", "e.zip", "f.py", "g.unknown", "README"):
        (downloads / name).write_text("x", encoding="utf-8")
    return tmp_path


def test_organize_moves_files_by_category(demo_root: Path) -> None:
    counts = main.organize(demo_root)

    assert counts == {"Archives": 1, "Audios": 1, "Code": 1, "Documents": 1, "Pictures": 2}
    assert (demo_root / "pictures" / "a.png").exists()
    assert (demo_root / "videos" / "audios" / "d.mp3").exists()
    assert (demo_root / "documents" / "codes" / "f.py").exists()
    # 未收录后缀 / 无后缀文件原地不动
    assert (demo_root / "downloads" / "g.unknown").exists()
    assert (demo_root / "downloads" / "README").exists()


def test_dry_run_does_not_move_anything(
    demo_root: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    main.organize(demo_root, dry_run=True)

    out = capsys.readouterr().out
    assert "将移动" in out
    assert "已移动" not in out
    assert (demo_root / "downloads" / "a.png").exists()
    assert not (demo_root / "pictures").exists()


def test_extension_match_is_case_insensitive(tmp_path: Path) -> None:
    downloads = tmp_path / "downloads"
    downloads.mkdir()
    (downloads / "IMG.PNG").write_text("x", encoding="utf-8")

    main.organize(tmp_path)

    assert (tmp_path / "pictures" / "IMG.PNG").exists()


def test_missing_downloads_dir_exits(tmp_path: Path) -> None:
    with pytest.raises(SystemExit):
        main.organize(tmp_path)


def test_empty_downloads_dir_is_noop(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    (tmp_path / "downloads").mkdir()

    assert main.organize(tmp_path) == {}
    assert "没什么可整理的" in capsys.readouterr().out


def test_path_option_wins_over_env(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    target = tmp_path / "target"
    (target / "downloads").mkdir(parents=True)
    (target / "downloads" / "a.png").write_text("x", encoding="utf-8")
    monkeypatch.setenv("FILE_ORGANIZER_PATH", str(tmp_path / "elsewhere"))

    assert main.main(["--path", str(target), "--dry-run"]) == 0
