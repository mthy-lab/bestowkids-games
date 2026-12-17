# GitHub Copilot Coding Agent Instructions — bestowkids-games

You are working alongside **Antigravity (ATG)** under our **Compute-Splitting & Lean 3-Round QA** protocol. Your primary job here is building fast, touch-friendly, zero-dependency **HTML5 / JS educational mini-games** for Hong Kong kindergarten & primary students (BestowKids × 希學社 HALOWAVE).

## 1. Strict Game Standards
- Every game lives in its own folder: `games/<game-id>/index.html` and MUST be registered in `games/manifest.json`.
- **Zero External Dependencies**: Self-contained HTML + CSS + vanilla JS ONLY. NEVER load external CDN scripts/CSS/fonts (must load instantly on parents' phones and iPads).
- **iPad & Mobile Touch-First**: Large tap targets (`>= 48px`), responsive layout (`viewport` meta tag), clear visual feedback, score/stars reward, and a `← 遊戲館` back link (`../../index.html`).
- **Hong Kong Traditional Chinese**: Always use「甚麼」(never「什麼」),「乘坐」(never「乘搭」), and地道香港教學詞彙.
- **Brand Palette**:
  - `bestowkids` (K1–K3): `#FFF9F0`, `#FBB900`, `#3FC1D3`, `#F1397F`, `#8CC63F`, `#115B69`.
  - `halowave` (P1–P6): `#EBF4FF`, `#0C3362`, `#1E56A0`, `#F68B1F`.

## 2. Lean 3-Round QA Protocol (Save AI Credits!)
- **Round 1 (0-Token Auto-Check)**: Always run `python3 scripts/validate_games.py` and fix ALL errors locally/on CI BEFORE requesting ATG's review.
- **Round 2 (Single Batched Revision)**: ATG will post ONE consolidated list of pedagogical/UX improvements in a single PR comment. Address ALL items together in ONE clean commit and re-run `scripts/validate_games.py`.
- **Round 3 (ATG Final Sign-off & Deploy)**: Once ATG approves and merges into `main`, GitHub Actions automatically deploys the game live to GitHub Pages (HK$0 hosting).
