"""prompt-version-manager.py 的单元测试。

通过 subprocess 在临时目录中端到端测试脚本的 CLI 行为，
覆盖 init / save / list / show / diff / revert 六个子命令。
"""

import os
import subprocess
import sys
from pathlib import Path

# 脚本位于仓库根的 dsh-vibe-coding-skills/vibe-prompt-templates/scripts/ 下
SCRIPT = (
    Path(__file__).resolve().parents[1]
    / "dsh-vibe-coding-skills"
    / "vibe-prompt-templates"
    / "scripts"
    / "prompt-version-manager.py"
)


def run_script(cwd: Path, *args: str) -> subprocess.CompletedProcess:
    """在指定工作目录下运行脚本，返回 CompletedProcess。"""
    # 强制子进程用 UTF-8 输出，避免 Windows 上中文按 GBK 编码导致解码失败
    env = os.environ.copy()
    env["PYTHONUTF8"] = "1"
    env["PYTHONIOENCODING"] = "utf-8"
    return subprocess.run(
        [sys.executable, str(SCRIPT), *args],
        cwd=cwd,
        capture_output=True,
        text=True,
        encoding="utf-8",
        env=env,
    )


def test_init_creates_repo(tmp_path):
    r = run_script(tmp_path, "init")
    assert r.returncode == 0, r.stderr
    assert (tmp_path / ".prompt-versions" / "index.json").exists()


def test_save_and_list(tmp_path):
    (tmp_path / "a.md").write_text("line1\nline2\n", encoding="utf-8")

    r_init = run_script(tmp_path, "init")
    assert r_init.returncode == 0, r_init.stderr

    r_save = run_script(tmp_path, "save", "v1 test")
    assert r_save.returncode == 0, r_save.stderr
    assert "v1" in r_save.stdout

    r_list = run_script(tmp_path, "list")
    assert r_list.returncode == 0, r_list.stderr
    assert "v1" in r_list.stdout
    assert "v1 test" in r_list.stdout


def test_diff_shows_changes(tmp_path):
    """回归测试：save 必须持久化文件内容，diff 才能显示差异。"""
    (tmp_path / "a.md").write_text("line1\nline2\n", encoding="utf-8")
    run_script(tmp_path, "init")
    run_script(tmp_path, "save", "v1")

    (tmp_path / "a.md").write_text("line1\nline2-changed\n", encoding="utf-8")
    run_script(tmp_path, "save", "v2")

    r = run_script(tmp_path, "diff", "v1", "v2")
    assert r.returncode == 0, r.stderr
    assert "-line2" in r.stdout
    assert "+line2-changed" in r.stdout


def test_revert_restores_files(tmp_path):
    """回归测试：revert 必须从 manifest 恢复文件内容。"""
    (tmp_path / "a.md").write_text("original\n", encoding="utf-8")
    run_script(tmp_path, "init")
    run_script(tmp_path, "save", "v1")

    (tmp_path / "a.md").write_text("changed\n", encoding="utf-8")

    r = run_script(tmp_path, "revert", "v1")
    assert r.returncode == 0, r.stderr
    assert (tmp_path / "a.md").read_text(encoding="utf-8") == "original\n"


def test_show_displays_content(tmp_path):
    (tmp_path / "a.md").write_text("hello content\n", encoding="utf-8")
    run_script(tmp_path, "init")
    run_script(tmp_path, "save", "v1")

    r = run_script(tmp_path, "show", "v1")
    assert r.returncode == 0, r.stderr
    assert "hello content" in r.stdout


def test_save_excludes_version_dir(tmp_path):
    """.prompt-versions 目录自身不应被快照（避免递归自包含）。"""
    (tmp_path / "a.md").write_text("content\n", encoding="utf-8")
    run_script(tmp_path, "init")
    (tmp_path / ".prompt-versions" / "ignore.md").write_text(
        "ignored\n", encoding="utf-8"
    )

    r = run_script(tmp_path, "save", "v1")
    assert r.returncode == 0, r.stderr
    assert not (tmp_path / ".prompt-versions" / "v1" / ".prompt-versions").exists()


def test_unknown_version_fails_gracefully(tmp_path):
    """不存在的版本应报错而非崩溃。"""
    run_script(tmp_path, "init")
    r = run_script(tmp_path, "show", "v999")
    assert r.returncode == 0  # 脚本打印提示后正常退出
    assert "不存在" in r.stdout
