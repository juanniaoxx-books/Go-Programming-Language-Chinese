#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""检查译文的章节、练习、图、代码围栏和版本附录是否完整。"""
from __future__ import annotations

import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
# (H2 sections, H3 subsections, largest exercise number, image count)
EXPECTED = {
    1: (8, 0, 12, 4),
    2: (7, 8, 5, 0),
    3: (6, 7, 13, 5),
    4: (6, 5, 14, 7),
    5: (10, 3, 19, 0),
    6: (6, 1, 5, 0),
    7: (15, 1, 18, 7),
    8: (10, 4, 15, 5),
    9: (8, 4, 6, 0),
    10: (7, 6, 4, 1),
    11: (6, 6, 7, 4),
    12: (9, 0, 13, 0),
    13: (5, 0, 4, 1),
}
VERSION_NOTE_COUNT = 38


def main() -> int:
    errors: list[str] = []
    book = yaml.safe_load((ROOT / "book.yml").read_text(encoding="utf-8"))
    for c, ch in enumerate(book["chapters"][:13], 1):
        p = ROOT / ch["src"]
        text = p.read_text(encoding="utf-8")
        h2 = [line for line in text.splitlines() if line.startswith("## ")]
        h3 = [line for line in text.splitlines() if line.startswith("### ")]
        exercises = sorted(
            set(map(int, re.findall(r"\*\*练习\s*" + str(c) + r"\.(\d+)", text)))
        )
        images = re.findall(r"^!\[[^\]]*\]\(([^)]+)\)$", text, re.M)
        want_h2, want_h3, want_ex, want_images = EXPECTED[c]
        context = f"第 {c} 章"
        if len(h2) != want_h2:
            errors.append(f"{context}：二级小节 {len(h2)}，应为 {want_h2}")
        if len(h3) != want_h3:
            errors.append(f"{context}：三级小节 {len(h3)}，应为 {want_h3}")
        if exercises != list(range(1, want_ex + 1)):
            errors.append(f"{context}：练习编号不连续：{exercises}")
        if len(images) != want_images:
            errors.append(f"{context}：图片 {len(images)}，应为 {want_images}")
        if text.count("```") % 2:
            errors.append(f"{context}：代码围栏数量为奇数")
        for src in images:
            if not (ROOT / src).is_file():
                errors.append(f"{context}：图片不存在：{src}")
        if f"](appendix-a.md)" not in text:
            errors.append(f"{context}：缺少指向附录 A 的版本说明链接")
        if "版本说明：正文以 Go 1.5 为基准" not in text:
            errors.append(f"{context}：缺少版本基准说明")

    app = ROOT / "a1.md"
    if not app.is_file():
        errors.append("缺少附录 a1.md")
    else:
        text = app.read_text(encoding="utf-8")
        versions = re.findall(r"^### A\.2\.(\d+) (Go 1\.(\d+))$", text, re.M)
        got = [int(v[2]) for v in versions]
        if got != list(range(6, 28)):
            errors.append(f"附录版本小节不完整：{got}")
        for v in range(6, 28):
            if f"https://go.dev/doc/go1.{v}" not in text:
                errors.append(f"附录缺少 Go 1.{v} 官方来源链接")
        if "Go 1.28" in text and "不含 Go 1.28 RC" not in text:
            errors.append("附录出现 Go 1.28 内容但没有排除声明")
        if text.count("```") % 2:
            errors.append("附录：代码围栏数量为奇数")
        if len(re.findall(r"^### A\.5\.1 ", text, re.M)) != 1:
            errors.append("附录缺少随文注记索引")

    notes = sum(
        (ROOT / f"c{i}.md").read_text(encoding="utf-8").count("\n!!! note \"")
        for i in range(1, 14)
    )
    if notes != VERSION_NOTE_COUNT:
        errors.append(f"版本注记 {notes} 条，应为 {VERSION_NOTE_COUNT}")

    if errors:
        print("内容检查失败：")
        for e in errors:
            print("  -", e)
        return 1
    print("内容检查通过：13 章、103 个二级小节、135 道练习、34 张图、22 个版本小节、38 条版本注记。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
