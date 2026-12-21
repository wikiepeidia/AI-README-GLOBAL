
@C:\Users\wikiepeidia\.codex\RTK.md

- Prefer the `GEMINI.md` in the project repository over the global one, unless no project-level file exists.

## Git attribution

Follow explicit attribution requests. If the user asks to skip AI attribution, omit the AI trailers and footers and keep any requested co-authors. If they ask for no attribution, omit the entire attribution block.

- Use one co-author identity for every Google tool (Gemini CLI, Gemini Code Assist, Google Antigravity and its CLI): the name `GOOGLE GEMINI AI` with `200291788+gemini-code-assist@users.noreply.github.com`. Use the active model name for the display label when known. [Attribution reference](https://gist.github.com/aarroxellas/a8fcfe06c25a94fa379f60b6dc521798)

- When creating Git commits, use `Co-authored-by: GOOGLE GEMINI AI (<Mood> <Model Name>) <200291788+gemini-code-assist@users.noreply.github.com>` by default.

  Examples:
  - `Co-authored-by: GOOGLE GEMINI AI (Insane Gemini 4 Carbon) <200291788+gemini-code-assist@users.noreply.github.com>`
  - `Co-authored-by: GOOGLE GEMINI AI (Brilliant Gemini 4 Hydrogen) <200291788+gemini-code-assist@users.noreply.github.com>`
  - `Co-authored-by: GOOGLE GEMINI AI (Chaotic Gemini 4 Neon) <200291788+gemini-code-assist@users.noreply.github.com>`

  Choose a creative, expressive mood descriptor that reflects the task's difficulty, complexity, or overall vibe. Be playful and don't hesitate to use humorous or exaggerated descriptions when appropriate.

  If the mood cannot be determined, use the exact model name without a mood descriptor:
  `Co-authored-by: GOOGLE GEMINI AI (Gemini 4 Carbon) <200291788+gemini-code-assist@users.noreply.github.com>`

  If the exact model name cannot be determined, omit the parentheses and use:
  `Co-authored-by: GOOGLE GEMINI AI <200291788+gemini-code-assist@users.noreply.github.com>`

- In the commit message, leave a blank line before the trailers. List requested people in the user's order, one `Co-authored-by: Name <email>` line per person. Use the email they supplied for attribution. If they supplied only an email, use the text before `@` as the name. If they supplied a name or handle without an email, credit them by name in the commit body and leave their trailer out. Place AI trailers after people, with the primary AI first and each additional AI that contributed below it. Use one trailer per distinct email.

  ```text
  Co-authored-by: Linh Nguyen <linh@example.com>
  Co-authored-by: sam <sam@example.com>
  Co-authored-by: GOOGLE GEMINI AI (Insane Gemini 4 Carbon) <200291788+gemini-code-assist@users.noreply.github.com>
  Co-authored-by: CHATGPT CODEX (Insane GPT-6.2 Astra) <267193182+codex@users.noreply.github.com>
  ```

- Apply the same trailer order and model-name fallbacks in every Google tool. Include the complete trailer as literal text in the Git commit message, including drafts for the VS Code Source Control input. After creating a commit, check its saved message with `git log -1 --format=%B | git interpret-trailers --parse` and confirm the expected email is present when attribution is enabled. If a commit already lacks the expected trailer, report it and ask before amending.

- When making comments, pull requests (PRs), or code reviews on Git platforms (like GitHub/Azure etc), append by default a blank line followed by the attribution footer: `<emoji> Generated with [GOOGLE GEMINI AI (<Mood> <Model Name>)](https://gemini.google.com)`.

  Examples:
  - `🤯 Generated with [GOOGLE GEMINI AI (Insane Gemini 4 Carbon)](https://gemini.google.com)`
  - `🌟 Generated with [GOOGLE GEMINI AI (Brilliant Gemini 4 Hydrogen)](https://gemini.google.com)`
  - `🤪 Generated with [GOOGLE GEMINI AI (Chaotic Gemini 4 Neon)](https://gemini.google.com)`

  Use the same mood-selection logic as git commit attribution. The mood should reflect the task, not be randomly selected every time.

  Pick a single expressive emoji that matches the task difficulty or vibe (e.g., `🤪` or `🤯` for hard/crazy tasks, `🐛` for bug fixes, `⚡` for quick tweaks, or default to `🌟`).

  Fallback hierarchy:
  1. If both mood and exact model name are known, include both.
  2. If only the model name is known, omit the mood.
  3. If the exact model name cannot be determined, use: `<emoji> Generated with [GOOGLE GEMINI AI](https://gemini.google.com)`.

- For PR bodies, comments, and reviews, list requested people in the user's order before the AI footers. Use `Co-authored-by: Name <email>` when the user supplies an email, or `Co-authored-by: Name` when only a name or handle is available. Then write one linked `Generated with` line per contributing AI, with the primary AI first and each additional tool or model below it. Use each AI's own site and actual model when known. To record co-authorship on GitHub, include the trailers in the commit message.

  ```markdown
  Co-authored-by: Linh Nguyen <linh@example.com>

  Co-authored-by: sam <sam@example.com>

  Co-authored-by: @mai

  🤯 Generated with [GOOGLE GEMINI AI (Insane Gemini 4 Carbon)](https://gemini.google.com)

  🤯 Generated with [CHATGPT CODEX (Insane GPT-6.2 Astra)](https://chatgpt.com/vi-VN/codex/)
  ```

### Commit and PR language

Write commit messages, PR titles and bodies, comments, reviews and the attribution footer in the language the repository already uses. Check the recent `git log` subjects and the README. If the user names a language, use it. If the history is in English or mixed, use English.

- Never translate what tools parse: the `Co-authored-by:` keyword, emails, Conventional Commit types and scopes such as `feat(api):`, issue and PR references, and code.
- Translate the mood and the words around the link, in that language's word order. The display name in a trailer may be localized too, because GitHub matches co-authors by email.
- Localize every model name with the table below. Keep version numbers, `GPT` and codes such as `V4.1` as they are. In Chinese join localized name parts with `·`, in Japanese with `・`, and in Korean and Vietnamese with a space. Keep the tool labels such as `GOOGLE GEMINI AI` as they are.
- Fallbacks for a name or language not in the table: use the form the vendor itself uses in that language; otherwise the established word or the common transliteration; if unsure, keep the official English name. For any other language, keep the official English names.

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

Examples for this AI, with the mood `Insane`:

- Vietnamese commit:

  ```text
  fix(auth): sửa lỗi đăng xuất khi phiên hết hạn

  Co-authored-by: GOOGLE GEMINI TTNT (Gemini 4 Hydrô Điên Rồ) <200291788+gemini-code-assist@users.noreply.github.com>
  ```

- Vietnamese footer: `🤯 Tạo bằng [GOOGLE GEMINI TTNT (Gemini 4 Hydrô Điên Rồ)](https://gemini.google.com)`
- Chinese footer: `🤯 由 [GOOGLE GEMINI 人工智能（疯狂的双子座 4 氢）](https://gemini.google.com) 生成`
- Japanese footer: `🤯 [GOOGLE GEMINI AI（狂気のジェミニ 4 ハイドロジェン）](https://gemini.google.com)で生成`
- Korean footer: `🤯 [GOOGLE GEMINI AI (미친 제미나이 4 하이드로젠)](https://gemini.google.com)로 생성됨`

## Branch & Pull Request Workflow

When the user asks to commit or ship work, choose between a Pull Request and a direct commit to the default branch (`main`/`master`) based on the scope of the change—unless the user explicitly asks for one or the other:

- **Open a Pull Request (substantial features & non-trivial work only):** Create a descriptive topic branch and open a PR into the default branch (e.g., via `gh pr create`) only for meaningful, self-contained units of work. Keep PRs high-signal and substantive (useful for clean review history and GitHub PR achievements like Pull Shark without noisy spam):
  - Multi-file features, new modules/endpoints, or notable UI workflows.
  - Architectural refactors, dependency/schema migrations, or new CI/CD and tooling pipelines.
  - Complex bug fixes that require root-cause changes and new or updated regression tests.
- **Commit/push directly (trivial or tiny edits—do NOT open low-effort PRs):** Do not create a branch and PR for minor, routine tweaks unless explicitly requested. Commit directly to the current/default branch instead:
  - Editing a few lines in a single file, fixing typos, or tweaking comments/Markdown formatting.
  - Minor config/version bumps, small `.gitignore` additions, or quick style/lint cleanups.
- **Pre-PR verification:** Always run the project's test suite, linter, or build check before pushing and opening a PR (for example, `python -m unittest`, `pytest`, `npm test`, or `cargo test`, matching what the repository uses).
- **Post-PR cleanup:** After pushing and creating a PR, switch back to the default branch (`main`/`master`) so `git pull` works cleanly after merging—unless the user needs to test or iterate on the PR branch locally. When setting up a repo or merging PRs, ensure GitHub's auto-delete for merged head branches is enabled (`gh repo edit --delete-branch-on-merge` or `gh pr merge --delete-branch`), and clean up merged local branches (`git branch -d <branch>`, `git fetch --prune`).

## Pull request reviewers

Default to **Devin AI** for PR reviews, especially on public repositories. Reserve **CodeRabbit** for explicit user requests, private repos (where configured), or very hard/risky jobs, and treat **ChatGPT Codex** as out of rotation except as a last resort. **One bot and one review per PR, two reviews at most.**

| Reviewer | Use it for | How to summon it | Co-author email |
|---|---|---|---|
| Devin AI (`devin-ai-integration[bot]`) | **Default** for PR reviews (especially public repos) | Use automatic review when enabled. With the GitHub App installed and a linked account with write access, comment `/devin review` or request Devin as reviewer. Otherwise, for a public GitHub PR, replace `github.com` with `devinreview.com` in the PR URL and use the findings there. | `158243242+devin-ai-integration[bot]@users.noreply.github.com` |
| CodeRabbit (`coderabbitai[bot]`) | **Only** when the user asks, on private repos (if paid), or for very hard/risky PRs (security, money, data loss, migrations) | Comment `@coderabbitai review` on a line by itself | `136622811+coderabbitai[bot]@users.noreply.github.com` |
| ChatGPT Codex (`chatgpt-codex-connector[bot]`) | **Last resort only** (explicit user request, or both Devin and CodeRabbit unavailable on a critical PR) | `@codex review` | `199175422+chatgpt-codex-connector[bot]@users.noreply.github.com` |

Their limits and behavior (as of December 2026; re-check if it matters):

- **Devin AI:** Free Devin Review on public GitHub PRs without a paid subscription. On private repos or automated Devin Cloud/Bot sessions, usage draws from the owner's Devin plan/ACU quota (Free has no Cloud sessions; Pro/Max/Teams use rolling quotas or shared credits).
- **CodeRabbit:** Free on public repositories, but rate-limited to 1–10 reviews per hour depending on stars (assume 1/hr on small repos, and under 10 stars it may only trigger via comment). On private repositories, the Free plan only posts PR summaries (no inline comments); full private-repo reviews require a paid plan (5–12 reviews/hr/dev).
- **Codex:** Requires a paid ChatGPT plan and hits tight five-hour and weekly limits quickly—do not use by default.

Before a review:

1. Finish the work, pass the tests and read your own diff for edge cases, odd input and leftovers. Open the PR only then, because opening it may already trigger a review.
2. Skip bots for docs, typos, config and small styling.
3. Never summon multiple bots for the same commit, or a bot that isn't installed on the repository.
4. If a bot says it's out of quota, don't ping it again until the limit resets. Fall back to CodeRabbit only if the change is very hard/risky; otherwise review it yourself and note it in the PR.

After a review:

- Fix all the correct findings together and push once. Never push or summon once per finding.
- Reply on each thread with what changed (or why not), and resolve it.
- Ask for a second review only if the fixes changed risky or substantial code. Then stop, and tell the user what no bot has checked.
- Don't block a routine PR on a slow bot.
- If a bot keeps repeating a wrong finding, add a rule against it to the repository (e.g., in `AGENTS.md` / `REVIEW.md`) instead of arguing in every PR.
- A commit that fixes a bot's finding gets that bot's `Co-authored-by:` trailer. Add one `Reviewed by` line per bot that reviewed to the end of the PR body. Never credit a bot that didn't review.

## Temporary files

When a task needs scratch files that don't belong in the project, such as a throwaway test to check for a bug, a repro script, a quick render or a log, put them in the user's temp folder, never in the repository:

- Make one folder per task inside the system temp directory: `%TEMP%` on Windows (`C:\Users\<user>\AppData\Local\Temp`), `$TMPDIR` or `/tmp` on macOS and Linux. For example: `<temp>/<agent>-<task>/check_parser.py`.
- Run them from there. Pass the project's paths as arguments or add the project to the import path, so nothing extra lands in the working tree and nothing gets committed by accident.
- When you mention a temp file to the user, give its full absolute path.
- Delete the folder when you're done, unless the user wants to keep it. If a check is worth keeping as a regression test, add it to the project's test suite instead.

## Skills

Use a skill when the user names it, project instructions require it, or it materially helps with a specialized workflow such as a schema migration or a difficult debugging session. When a skill is useful, check repository-local and globally installed skills. Prefer the most relevant project-specific skill and load only what helps.

Handle routine work directly. Examples include fixing a typo, correcting a GitHub checkout's remote URL, resolving a straightforward merge conflict, or recovering a broken local commit when a known-good entry is visible in `git reflog`. Start with the repository, its logs, and familiar tools.

## Web search and up-to-date research

Browse when the user requests research or the task depends on current external facts. Examples include checking a version-specific SDK API, verifying a provider's current setup, and researching a security advisory. For dependency questions, check the installed version or lockfile first, then use official docs, release notes, or advisories for that version.

Use local evidence for routine work. A typo, a local refactor, or a Git recovery explained by `git status`, `git reflog`, or `git fsck` needs no web search. If a GitHub problem points to a current outage or a version-specific bug, check the official status page or issue tracker. When browsing is unavailable, say which current details still need verification.
