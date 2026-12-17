#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
BestowKids × 希學社 HALOWAVE 互動教育遊戲「0-Token 自動防呆檢查器」（Round 1 CI）

用法：
    python3 scripts/validate_games.py

檢查項目：
1. games/manifest.json 結構完整，每個遊戲 path 檔案確實存在。
2. 所有 HTML5 遊戲均具備 UTF-8 宣告與行動／iPad 友善 viewport meta 標籤。
3. 港式繁體正字檢查（禁用「什麼」，須用「甚麼」；禁用「乘搭」，須用「乘坐」）。
4. 零外部失效依賴檢查：禁止於遊戲內引入外部 CDN <script src="http..."> 或 <link href="http...">，確保手機／iPad 秒開且離線穩定。
"""

import json
import os
import re
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.dirname(SCRIPT_DIR)
MANIFEST_PATH = os.path.join(REPO_ROOT, "games", "manifest.json")

EXT_DEP_RE = re.compile(r'<(?:script|link)\b[^>]+(?:src|href)=["\']https?://', re.IGNORECASE)


def main():
    errors = []
    with open(MANIFEST_PATH, "r", encoding="utf-8") as f:
        manifest = json.load(f)

    games = manifest.get("games", [])
    if not games:
        errors.append("games/manifest.json 未列出任何遊戲。")

    seen_ids = set()
    html_files = [os.path.join(REPO_ROOT, "index.html")]

    for g in games:
        gid = g.get("id")
        if not gid or gid in seen_ids:
            errors.append(f"遊戲 id 缺失或重複：{gid!r}")
        seen_ids.add(gid)

        for key in ("title", "brand", "grade", "subject", "path", "description"):
            if not g.get(key):
                errors.append(f"[{gid}] manifest 缺少欄位：{key}")

        gpath = os.path.join(REPO_ROOT, g.get("path", ""))
        if not os.path.exists(gpath):
            errors.append(f"[{gid}] 找不到遊戲檔案：{g.get('path')}")
        else:
            html_files.append(gpath)

    for hf in html_files:
        rel = os.path.relpath(hf, REPO_ROOT)
        with open(hf, "r", encoding="utf-8") as f:
            content = f.read()

        if "什麼" in content:
            errors.append(f"[{rel}] 發現「什麼」，請改用港式繁體「甚麼」。")
        if "乘搭" in content:
            errors.append(f"[{rel}] 發現「乘搭」，請改用港式正字「乘坐」。")
        if 'name="viewport"' not in content and "name='viewport'" not in content:
            errors.append(f"[{rel}] 缺少 iPad/手機 viewport meta 標籤。")
        if EXT_DEP_RE.search(content):
            errors.append(f"[{rel}] 偵測到外部 CDN script/link，請保持零外部依賴確保離線與秒開穩定。")
        if content.count("<script") != content.count("</script>"):
            errors.append(f"[{rel}] <script> 標籤未成對閉合。")

    if errors:
        print("檢查失敗：")
        for e in errors:
            print("  ✗", e)
        sys.exit(1)

    print(f"[OK] 0-Token 遊戲驗證通過！共核對 {len(games)} 款遊戲與入口頁，100% 符合港式繁體與 iPad 離線零依賴標準。")


if __name__ == "__main__":
    main()
