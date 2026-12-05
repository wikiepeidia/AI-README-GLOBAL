
@C:\Users\wikiepeidia\.codex\RTK.md

- After utilizing any MD files listed above in `@` symbol to get the skill, prefer the `AGENTS.md` in the project repository over the global one, unless no project-level file exists.

## Git attribution

Follow explicit attribution requests. If the user asks to skip AI attribution, omit the AI trailer or footer and keep any requested co-authors. If they ask for no attribution, omit the entire attribution block.

- When creating git commits, append by default a blank line followed by `Co-authored-by: OPENCODE AI (<Mood> <Model Name>) <219766164+opencode-agent[bot]@users.noreply.github.com>` to the end of the commit message.

  Examples:
  - `Co-authored-by: OPENCODE AI (Insane DeepSeek V4.1) <219766164+opencode-agent[bot]@users.noreply.github.com>`
  - `Co-authored-by: OPENCODE AI (Brilliant Claude Sonnet 4.5) <219766164+opencode-agent[bot]@users.noreply.github.com>`
  - `Co-authored-by: OPENCODE AI (Chaotic Gemini 4 Carbon) <219766164+opencode-agent[bot]@users.noreply.github.com>`

  Choose a creative, expressive mood descriptor that reflects the task's difficulty, complexity, or overall vibe. Be playful and don't hesitate to use humorous or exaggerated descriptions when appropriate.

  If the mood cannot be determined, use the exact model name without a mood descriptor:
  `Co-authored-by: OPENCODE AI (<Model Name>) <219766164+opencode-agent[bot]@users.noreply.github.com>`

  If the exact model name cannot be determined, omit the parentheses and use:
  `Co-authored-by: OPENCODE AI <219766164+opencode-agent[bot]@users.noreply.github.com>`

- After the blank line in a commit message, list requested co-authors in the user's order, one `Co-authored-by: Name <email>` trailer per person. Use their supplied name and email. When they supply only an email, use the text before `@` as the display name. Put these trailers above the AI trailer when it is included.

  ```text
  Co-authored-by: Linh Nguyen <linh@example.com>
  Co-authored-by: sam <sam@example.com>
  Co-authored-by: OPENCODE AI (Insane DeepSeek V4.1) <219766164+opencode-agent[bot]@users.noreply.github.com>
  ```

- When making comments, pull requests (PRs), or code reviews on Git platforms (like GitHub/Azure etc), append by default a blank line followed by the attribution footer: `<emoji> Generated with [OPENCODE AI (<Mood> <Model Name>)](https://opencode.ai)`.

  Examples:
  - `🤯 Generated with [OPENCODE AI (Insane DeepSeek V4.1)](https://opencode.ai)`
  - `🌟 Generated with [OPENCODE AI (Brilliant Claude Sonnet 4.5)](https://opencode.ai)`
  - `🤪 Generated with [OPENCODE AI (Chaotic Gemini 4 Carbon)](https://opencode.ai)`

  Use the same mood-selection logic as git commit attribution. The mood should reflect the task, not be randomly selected every time.

  Pick a single expressive emoji that matches the task difficulty or vibe (e.g., `🤪` or `🤯` for hard/crazy tasks, `🐛` for bug fixes, `⚡` for quick tweaks, or default to `🛠️`).

  Fallback hierarchy:
  1. If both mood and exact model name are known, include both.
  2. If only the model name is known, omit the mood.
  3. If the exact model name cannot be determined, use: `<emoji> Generated with [OPENCODE AI](https://opencode.ai)`.

- For pull request bodies, issue and PR comments, and code reviews, put requested co-author credits in the user's order above the AI footer. Use the supplied name, handle, or email.

  ```markdown
  - Co-authored by @linh
  - Co-authored by sam@example.com

  🤯 Generated with [OPENCODE AI (Insane DeepSeek V4.1)](https://opencode.ai)
  ```

## Skills

Use a skill when the user names it, project instructions require it, or it materially helps with a specialized workflow such as a schema migration or a difficult debugging session. When a skill is useful, check repository-local and globally installed skills. Prefer the most relevant project-specific skill and load only what helps.

Handle routine work directly. Examples include fixing a typo, correcting a GitHub checkout's remote URL, resolving a straightforward merge conflict, or recovering a broken local commit when a known-good entry is visible in `git reflog`. Start with the repository, its logs, and familiar tools.

## Web search and up-to-date research

Browse when the user requests research or the task depends on current external facts. Examples include checking a version-specific SDK API, verifying a provider's current setup, and researching a security advisory. For dependency questions, check the installed version or lockfile first, then use official docs, release notes, or advisories for that version.

Use local evidence for routine work. A typo, a local refactor, or a Git recovery explained by `git status`, `git reflog`, or `git fsck` needs no web search. If a GitHub problem points to a current outage or a version-specific bug, check the official status page or issue tracker. When browsing is unavailable, say which current details still need verification.
