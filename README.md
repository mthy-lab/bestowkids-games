# BestowKids × 希學社 HALOWAVE｜互動教學小遊戲倉庫（免費 GitHub Pages）

本倉庫專為**「GitHub Copilot 批量開發 HTML5 教學小遊戲 ＋ GitHub Pages 免費零伺服器費上線」**而設：
- 每個遊戲均為零外部依賴單頁 HTML5（`games/<id>/index.html`），家長用手機或 iPad 掃 QR Code 即開即玩！
- 每次開 PR 自動跑 **0-Token 驗證器**（`python3 scripts/validate_games.py`），合併入 `main` 自動發布至 GitHub Pages。

## 本地快速預覽與驗證
```bash
python3 scripts/validate_games.py
open index.html
```
