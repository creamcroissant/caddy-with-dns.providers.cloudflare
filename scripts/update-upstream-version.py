#!/usr/bin/env python3
"""把上游 Caddy 最新稳定版与本地构建状态写入 README。

由 .github/workflows/monthly-upstream-check.yml 调用；也可本地手动执行：
    python3 scripts/update-upstream-version.py --latest v2.11.9 --built yes
"""

from __future__ import annotations

import argparse
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

START = "<!-- upstream-check:start -->"
END = "<!-- upstream-check:end -->"


def build_block(latest: str, built: bool, checked_at: str) -> str:
    if built:
        state = f"已构建（`{latest}-custom`）"
    else:
        state = "待构建（下一定时构建会产出）"
    return (
        f"{START}\n"
        "| 项目 | 值 |\n"
        "| --- | --- |\n"
        f"| 上游最新稳定版 | `{latest}` |\n"
        f"| 本地构建状态 | {state} |\n"
        f"| 最后检查时间 | {checked_at} |\n"
        f"{END}\n"
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--latest", required=True, help="上游最新稳定版 tag，例如 v2.11.9")
    parser.add_argument("--built", choices=["yes", "no"], required=True, help="是否已存在 <latest>-custom 的 Release")
    parser.add_argument("--readme", default="README.md")
    parser.add_argument("--time", default=None, help="可选，覆盖检查时间（UTC）")
    args = parser.parse_args()

    if not re.fullmatch(r"v\d+\.\d+\.\d+", args.latest):
        print(f"❌ 版本号格式不合法: {args.latest}", file=sys.stderr)
        return 2

    checked_at = args.time or datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    block = build_block(args.latest, args.built == "yes", checked_at)

    path = Path(args.readme)
    text = path.read_text(encoding="utf-8")

    if START in text and END in text:
        new_text = re.sub(
            re.escape(START) + r".*?" + re.escape(END) + r"\n?",
            block,
            text,
            flags=re.S,
        )
    else:
        new_text = text.rstrip("\n") + "\n\n## 上游版本\n\n" + block

    if new_text == text:
        print("README 无变化")
        return 0

    path.write_text(new_text, encoding="utf-8")
    print(f"✅ README 已更新: {args.latest} / built={args.built}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
