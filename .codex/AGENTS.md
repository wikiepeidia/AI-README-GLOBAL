`@C:\Users\wikiepeidia\.codex\RTK.md`

- After utilizing any MD files listed above in `@` symbol to get the skill, prefer the `AGENTS.md` in the project repository over the global one, unless no project-level file exists.

## Git attribution

Follow explicit attribution requests. If the user asks to skip AI attribution, omit the AI trailer or footer and keep any requested co-authors. If they ask for no attribution, omit the entire attribution block.

- When creating git commits, append by default a blank line followed by `Co-authored-by: CHATGPT CODEX (<Mood> <Exact Model Name>) <noreply@openai.com>` to the end of the commit message

  Examples:
  - `Co-authored-by: CHATGPT CODEX (Insane GPT-6.2 Astra) <noreply@openai.com>`
  - `Co-authored-by: CHATGPT CODEX (Brilliant GPT-6.1 Terra) <noreply@openai.com>`
  - `Co-authored-by: CHATGPT CODEX (Chaotic GPT-5.6 Luna) <noreply@openai.com>`

  Choose a creative, expressive mood descriptor that reflects the task's difficulty, complexity, or overall vibe. Be playful and don't hesitate to use humorous or exaggerated descriptions when appropriate.

  **Commit attribution fallback hierarchy:**
  1. If both the mood and exact model name are known, include both.
  2. If the exact model name is known but the mood cannot be determined, use the exact model name without a mood descriptor: `Co-authored-by: CHATGPT CODEX (<Exact Model Name>) <noreply@openai.com>`.
  3. If the exact model name cannot be determined, omit the parentheses entirely: `Co-authored-by: CHATGPT CODEX <noreply@openai.com>`.

- After the blank line in a commit message, list requested co-authors in the user's order, one `Co-authored-by: Name <email>` trailer per person. Use their supplied name and email. When they supply only an email, use the text before `@` as the display name. Put these trailers above the AI trailer when it is included.

  ```text
  Co-authored-by: Linh Nguyen <linh@example.com>
  Co-authored-by: sam <sam@example.com>
  Co-authored-by: CHATGPT CODEX (Insane GPT-6.2 Astra) <noreply@openai.com>
  ```

- When making comments, pull requests (PRs), or code reviews on Git platforms (like GitHub/Azure etc), append by default a blank line followed by the attribution footer: `<emoji> Generated with [CHATGPT CODEX (<Mood> <Exact Model Name>)](https://chatgpt.com/vi-VN/codex/)`.

  Examples:
  - `🤯 Generated with [CHATGPT CODEX (Insane GPT-6.2 Astra)](https://chatgpt.com/vi-VN/codex/)`
  - `🌟 Generated with [CHATGPT CODEX (Brilliant GPT-6.1 Terra)](https://chatgpt.com/vi-VN/codex/)`
  - `🤪 Generated with [CHATGPT CODEX (Chaotic GPT-5.6 Luna)](https://chatgpt.com/vi-VN/codex/)`

  Use the same mood-selection logic as git commit attribution. The mood should reflect the task, not be randomly selected every time.

  Pick a single expressive emoji that matches the task difficulty, vibe, or model (e.g., `🤪` or `🤯` for hard/crazy tasks, `🐛` for bug fixes, `⚡` for quick tweaks, or default to `🧠`).

  **PR/comment attribution fallback hierarchy:**
  1. If both mood and exact model name are known, include both.
  2. If only the exact model name is known, omit the mood: `<emoji> Generated with [CHATGPT CODEX (<Exact Model Name>)](https://chatgpt.com/vi-VN/codex/)`.
  3. If the exact model name cannot be determined, omit the parentheses entirely: `<emoji> Generated with [CHATGPT CODEX](https://chatgpt.com/vi-VN/codex/)`.

- For pull request bodies, issue and PR comments, and code reviews, put requested co-author credits in the user's order above the AI footer. Use the supplied name, handle, or email.

  ```markdown
  - Co-authored by @linh
  - Co-authored by sam@example.com

  🤯 Generated with [CHATGPT CODEX (Insane GPT-6.2 Astra)](https://chatgpt.com/vi-VN/codex/)
  ```

## Skills

Use a skill when the user names it, project instructions require it, or it materially helps with a specialized workflow such as a schema migration or a difficult debugging session. When a skill is useful, check repository-local and globally installed skills. Prefer the most relevant project-specific skill and load only what helps.

Handle routine work directly. Examples include fixing a typo, correcting a GitHub checkout's remote URL, resolving a straightforward merge conflict, or recovering a broken local commit when a known-good entry is visible in `git reflog`. Start with the repository, its logs, and familiar tools.

## Web search and up-to-date research

Browse when the user requests research or the task depends on current external facts. Examples include checking a version-specific SDK API, verifying a provider's current setup, and researching a security advisory. For dependency questions, check the installed version or lockfile first, then use official docs, release notes, or advisories for that version.

Use local evidence for routine work. A typo, a local refactor, or a Git recovery explained by `git status`, `git reflog`, or `git fsck` needs no web search. If a GitHub problem points to a current outage or a version-specific bug, check the official status page or issue tracker. When browsing is unavailable, say which current details still need verification.
