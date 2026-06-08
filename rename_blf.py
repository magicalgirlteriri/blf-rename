#!/usr/bin/env python3
"""将文件夹中的 X.blf 重命名为 F05F03_L3_EPS_X_515094518.blf（X 为数字）。"""

import argparse
import re
from pathlib import Path

PREFIX = "F05F03_L3_EPS"
SUFFIX = "515094518"
PATTERN = re.compile(r"^(\d+)\.blf$", re.IGNORECASE)


def main() -> None:
    parser = argparse.ArgumentParser(description="批量重命名脚本所在目录下的 .blf 文件")
    parser.add_argument(
        "-n",
        "--dry-run",
        action="store_true",
        help="仅预览，不实际重命名",
    )
    args = parser.parse_args()

    folder = Path(__file__).resolve().parent
    print(f"处理目录: {folder}")

    renamed = 0
    skipped = 0

    for path in sorted(folder.iterdir()):
        if not path.is_file():
            continue

        match = PATTERN.match(path.name)
        if not match:
            print(f"跳过（不匹配 X.blf 格式）: {path.name}")
            skipped += 1
            continue

        x = match.group(1)
        new_name = f"{PREFIX}_{x}_{SUFFIX}.blf"
        new_path = path.with_name(new_name)

        if path.name == new_name:
            print(f"跳过（已是目标名）: {path.name}")
            skipped += 1
            continue

        if new_path.exists():
            print(f"跳过（目标已存在）: {path.name} -> {new_name}")
            skipped += 1
            continue

        if args.dry_run:
            print(f"[预览] {path.name} -> {new_name}")
        else:
            path.rename(new_path)
            print(f"已重命名: {path.name} -> {new_name}")
        renamed += 1

    print()
    print(f"完成。重命名: {renamed}，跳过: {skipped}")


if __name__ == "__main__":
    main()
