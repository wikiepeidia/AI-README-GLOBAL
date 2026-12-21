@C:\Users\wikiepeidia\.codex\RTK.md

Prefer a project-level `GEMINI.md` over this global file when one exists.

## Git attribution

Follow explicit user requests: if asked to skip AI attribution, omit AI trailers/footers and keep requested co-authors; if asked for no attribution, omit the entire block.

- **Identity (all Google tools — Gemini CLI, Gemini Code Assist, Google Antigravity):** `GOOGLE GEMINI AI`, email `200291788+gemini-code-assist@users.noreply.github.com`, link `https://gemini.google.com`.
- **Commits:** Leave a blank line before trailers. List requested people first (email-only → use text before `@` as name; name/handle without email → credit in commit body, no trailer), then AI trailers (primary first, one per distinct email):
  `Co-authored-by: GOOGLE GEMINI AI (<Mood> <Model Name>) <200291788+gemini-code-assist@users.noreply.github.com>`
  Fallback: omit `<Mood>` if unknown; omit `(...)` if model unknown. Include literal trailers in commit messages (including VS Code Source Control drafts). Verify after committing with `git log -1 --format=%B | git interpret-trailers --parse`; if a commit lacks the expected trailer, report and ask before amending.
- **Mood & emoji:** Pick an expressive mood reflecting task difficulty/vibe (playful/exaggerated when fitting) and one matching emoji (`🤪`/`🤯` hard/crazy, `🐛` bugs, `⚡` quick tweaks, default `🌟`).
- **PRs, comments, reviews:** List requested people first (`Co-authored-by: Name <email>` or `Co-authored-by: Name`), then one linked line per contributing AI (primary first):
  `<emoji> Generated with [GOOGLE GEMINI AI (<Mood> <Model Name>)](https://gemini.google.com)`
  Same fallback hierarchy (omit mood if unknown; omit `(...)` if model unknown).

### Commit and PR language

Match the repo's language (`git log` / `README`); use English if mixed/English, or the user's named language. Never translate `Co-authored-by:`, emails, Conventional Commit types/scopes, issue/PR refs, or code. Translate the mood, surrounding words, and optionally display names, localizing model names per the table below (keep version numbers, `GPT`, and codes like `V4.1`; join parts with `·` in Chinese, `・` in Japanese, space in Korean/Vietnamese; keep tool labels like `GOOGLE GEMINI AI` as-is; fallback to vendor's localized form or English):

| Official | Vietnamese | Chinese | Japanese | Korean |
|---|---|---|---|---|
| Claude | Claude | 克劳德 | クロード | 클로드 |
| Opus | Opus | 奥普斯 | オーパス | 오퍼스 |
| Sonnet | Sonnet | 商籁 | ソネット | 소네트 |
| Haiku | Haiku | 俳句 | ハイク | 하이쿠 |
| Fable | Fable | 寓言 | フェイブル | 페이블 |
| Astra | Astra | 阿斯特拉 | アストラ | 아스트라 |
| Terra | Terra | 泰拉 | テラ | 테라 |
| Luna | Luna | 露娜 | ルナ | 루나 |
| Gemini | Gemini | 双子座 | ジェミニ | 제미나이 |
| Hydrogen | Hydrô | 氢 | ハイドロジェン | 하이드로젠 |
| Neon | Neon | 氖 | ネオン | 네온 |
| Carbon | Cacbon | 碳 | カーボン | 카본 |
| Argon | Agon | 氩 | アルゴン | 아르곤 |
| DeepSeek | DeepSeek | 深度求索 | ディープシーク | 딥시크 |
| Codex | Codex | Codex | コーデックス | 코덱스 |
| Copilot | Copilot | Copilot | コパイロット | 코파일럿 |

Example (Vietnamese, `Insane`): `Co-authored-by: GOOGLE GEMINI TTNT (Gemini 4 Hydrô Điên Rồ) <200291788+gemini-code-assist@users.noreply.github.com>` · `🤯 Tạo bằng [GOOGLE GEMINI TTNT (Gemini 4 Hydrô Điên Rồ)](https://gemini.google.com)`

## Branch & Pull Request Workflow

When the user asks to commit or ship, choose PR vs direct commit by scope (unless they specify otherwise):

- **Open a PR (substantial work only):** Use a descriptive topic branch + `gh pr create` into `main`/`master` for multi-file features, new modules/endpoints/UI flows, architectural refactors/migrations, CI/CD pipelines, or complex root-cause bug fixes with regression tests.
- **Commit/push directly (trivial edits):** Commit directly to the current/default branch for small single-file edits, typo/comment/Markdown tweaks, minor config/version bumps, `.gitignore` updates, or lint cleanups.
- **Verification & cleanup:** Run the repo's test/lint/build suite before pushing a PR. After opening a PR, switch back to `main`/`master` (unless local testing on the PR branch is needed), ensure GitHub auto-delete is on (`gh repo edit --delete-branch-on-merge` / `gh pr merge --delete-branch`), and prune merged local branches (`git branch -d`, `git fetch --prune`).

## Pull request reviewers

Default to **Devin AI** (especially on public repos); reserve **CodeRabbit** for explicit requests, paid private repos, or very hard/risky PRs; keep **ChatGPT Codex** as last resort only. **Max 1 bot and 1 review per PR (2 reviews total at most).**

| Reviewer | Use it for | How to summon it | Co-author email |
|---|---|---|---|
| Devin AI (`devin-ai-integration[bot]`) | **Default** (especially public repos) | Auto-reviews when enabled; with GitHub App + write access comment `/devin review` or assign Devin; otherwise replace `github.com` with `devinreview.com` in public PR URL | `158243242+devin-ai-integration[bot]@users.noreply.github.com` |
| CodeRabbit (`coderabbitai[bot]`) | **Only** on user request, paid private repos, or very hard/risky PRs (security, money, data loss, migrations) | Comment `@coderabbitai review` on its own line | `136622811+coderabbitai[bot]@users.noreply.github.com` |
| ChatGPT Codex (`chatgpt-codex-connector[bot]`) | **Last resort only** | `@codex review` | `199175422+chatgpt-codex-connector[bot]@users.noreply.github.com` |

Limits (Dec 2026): Devin Review is free on public PRs (private/Cloud uses ACU quota). CodeRabbit is free on public repos (1–10/hr by stars; <10 stars may need manual comment) and summary-only on free private repos (5–12/hr/dev paid). Codex requires a paid plan with tight 5h/weekly caps.

- **Rules:** Skip bots for docs, typos, config, or small styling. Finish work, pass tests, and self-review before opening a PR. Never summon multiple bots on one commit. If out of quota, don't re-ping—fall back to CodeRabbit only if very hard/risky, otherwise self-review and note it. Batch fixes in one push, reply & resolve threads, re-review only if risky fixes changed substantial code, and add persistent repo rules (e.g., `AGENTS.md` / `REVIEW.md`) for repeated false positives. Add `Co-authored-by:` for bots whose findings were fixed, and `Reviewed by` in the PR body only for bots that reviewed.

## Temporary files

Put scratch files/repros/logs in a per-task folder under `%TEMP%` (Windows) or `$TMPDIR`/`/tmp` (macOS/Linux)—never in the repo. Give the full path if mentioned, and delete when done (or move lasting checks into the test suite).
