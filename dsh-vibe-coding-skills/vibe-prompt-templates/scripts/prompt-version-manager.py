#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Prompt 版本管理辅助脚本

用途：
  需求迭代时，Prompt 本身也需要版本控制（对应教程第0章）。
  本脚本用轻量方式为 Prompt 模板文件做版本快照，避免依赖 git。

用法：
  python prompt-version-manager.py init              # 初始化版本仓库
  python prompt-version-manager.py save "v1 初版"     # 保存当前版本（带描述）
  python prompt-version-manager.py list              # 列出历史版本
  python prompt-version-manager.py show v1           # 查看某版本内容
  python prompt-version-manager.py diff v1 v2        # 对比两个版本
  python prompt-version-manager.py revert v1         # 回滚到某版本

说明：
  - 版本仓库默认存放在当前目录下的 .prompt-versions/ 中；
  - 快照对象为 --file 指定的模板文件（默认 SKILL.md 所在目录下所有 .md 文件）；
  - 纯标准库实现，无第三方依赖。
"""

import argparse
import difflib
import json
import shutil
import sys
from datetime import datetime
from pathlib import Path

VERSION_DIR = Path(".prompt-versions")
INDEX_FILE = VERSION_DIR / "index.json"


def find_md_files():
    """默认管理当前目录下所有 .md 文件（排除 .prompt-versions）。"""
    root = Path.cwd()
    files = [p for p in root.rglob("*.md") if ".prompt-versions" not in p.parts]
    return sorted(files, key=lambda p: str(p.relative_to(root)))


def load_index():
    if not INDEX_FILE.exists():
        return {}
    with INDEX_FILE.open("r", encoding="utf-8") as f:
        return json.load(f)


def save_index(index):
    VERSION_DIR.mkdir(parents=True, exist_ok=True)
    with INDEX_FILE.open("w", encoding="utf-8") as f:
        json.dump(index, f, ensure_ascii=False, indent=2)


def cmd_init(args):
    if VERSION_DIR.exists() and any(VERSION_DIR.iterdir()):
        print(f"版本仓库已存在：{VERSION_DIR}")
        return
    VERSION_DIR.mkdir(parents=True, exist_ok=True)
    save_index({"versions": [], "next_id": 1})
    print(f"已初始化版本仓库：{VERSION_DIR}")


def _snapshot(files):
    snap = {}
    for f in files:
        if f.exists():
            snap[str(f)] = f.read_text(encoding="utf-8", errors="replace")
    return snap


def cmd_save(args):
    cmd_init(args)
    index = load_index()
    files = find_md_files()
    if not files:
        print("未找到任何 .md 文件，无法保存快照。")
        return

    version_id = f"v{index['next_id']}"
    snapshot_dir = VERSION_DIR / version_id
    snapshot_dir.mkdir(parents=True, exist_ok=True)

    # 保存文件清单与内容
    manifest = {"id": version_id,
                "desc": args.message,
                "time": datetime.now().isoformat(timespec="seconds"),
                "files": {}}
    for f in files:
        rel = str(f.relative_to(Path.cwd()))
        dest = snapshot_dir / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(f, dest)
        manifest["files"][rel] = f.read_text(encoding="utf-8", errors="replace")

    # 把 manifest 单独持久化到快照目录（供 show/diff/revert 读取）
    with (snapshot_dir / "manifest.json").open("w", encoding="utf-8") as mf:
        json.dump(manifest, mf, ensure_ascii=False, indent=2)

    index["versions"].append({
        "id": version_id,
        "desc": args.message,
        "time": manifest["time"],
        "file_count": len(files),
    })
    index["next_id"] += 1
    save_index(index)
    print(f"已保存版本 {version_id}：{args.message}（{len(files)} 个文件）")


def cmd_list(args):
    index = load_index()
    versions = index.get("versions", [])
    if not versions:
        print("暂无版本，请先 save。")
        return
    print(f"{'版本':<6} {'时间':<20} 文件数  描述")
    for v in versions:
        print(f"{v['id']:<6} {v['time']:<20} {v['file_count']:<7} {v['desc']}")


def _get_version(index, version_id):
    for v in index.get("versions", []):
        if v["id"] == version_id:
            return v
    return None


def _load_manifest(version_id):
    """从快照目录读取 manifest（含文件内容）。"""
    mf = VERSION_DIR / version_id / "manifest.json"
    if not mf.exists():
        return {}
    with mf.open("r", encoding="utf-8") as f:
        return json.load(f)


def cmd_show(args):
    index = load_index()
    v = _get_version(index, args.version)
    if v is None:
        print(f"版本不存在：{args.version}")
        return
    manifest = _load_manifest(v["id"])
    print(f"=== {v['id']}：{v['desc']}（{v['time']}）===")
    snapshot_dir = VERSION_DIR / v["id"]
    for rel in sorted(manifest.get("files", {}).keys()):
        f = snapshot_dir / rel
        print(f"\n--- {rel} ---")
        if f.exists():
            print(f.read_text(encoding="utf-8", errors="replace"))


def cmd_diff(args):
    index = load_index()
    v1 = _get_version(index, args.v1)
    v2 = _get_version(index, args.v2)
    if v1 is None or v2 is None:
        print("版本不存在，请先 list 确认。")
        return

    files1 = _load_manifest(v1["id"]).get("files", {})
    files2 = _load_manifest(v2["id"]).get("files", {})
    all_files = sorted(set(files1) | set(files2))

    for rel in all_files:
        text1 = files1.get(rel, "")
        text2 = files2.get(rel, "")
        if text1 == text2:
            continue
        print(f"\n=== diff: {rel}（{args.v1} → {args.v2}）===")
        diff = difflib.unified_diff(
            text1.splitlines(), text2.splitlines(),
            fromfile=f"{rel}@{args.v1}", tofile=f"{rel}@{args.v2}",
            lineterm="",
        )
        for line in diff:
            print(line)


def cmd_revert(args):
    index = load_index()
    v = _get_version(index, args.version)
    if v is None:
        print(f"版本不存在：{args.version}")
        return
    manifest = _load_manifest(v["id"])
    for rel, text in manifest.get("files", {}).items():
        dest = Path(rel)
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(text, encoding="utf-8")
    print(f"已回滚到 {args.version}（{v['desc']}）")


def main():
    parser = argparse.ArgumentParser(description="Prompt 版本管理辅助脚本")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("init", help="初始化版本仓库")
    sub.add_parser("list", help="列出历史版本")

    p_save = sub.add_parser("save", help="保存当前版本")
    p_save.add_argument("message", help="版本描述，如 'v1 初版'")

    p_show = sub.add_parser("show", help="查看某版本内容")
    p_show.add_argument("version", help="版本号，如 v1")

    p_diff = sub.add_parser("diff", help="对比两个版本")
    p_diff.add_argument("v1")
    p_diff.add_argument("v2")

    p_revert = sub.add_parser("revert", help="回滚到某版本")
    p_revert.add_argument("version", help="版本号，如 v1")

    args = parser.parse_args()

    handlers = {
        "init": cmd_init,
        "save": cmd_save,
        "list": cmd_list,
        "show": cmd_show,
        "diff": cmd_diff,
        "revert": cmd_revert,
    }
    try:
        handlers[args.command](args)
    except Exception as e:  # noqa: BLE001
        print(f"错误：{e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
