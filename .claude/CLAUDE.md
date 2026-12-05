
@RTK.md

- After utilizing any MD files listed above in `@` symbol to get the skill, prefer the `CLAUDE.md` in the project repository over the global one, unless no project-level file exists.

- When creating git commits, always append a blank line followed by `Co-authored-by: CLAUDECODE AI (<Mood> <Model Name>) <noreply@anthropic.com>` to the end of the commit message.

  Examples:
  - `Co-authored-by: CLAUDECODE AI (Insane Claude Opus 5.5) <noreply@anthropic.com>`
  - `Co-authored-by: CLAUDECODE AI (Brilliant Claude Sonnet 4.5) <noreply@anthropic.com>`
  - `Co-authored-by: CLAUDECODE AI (Chaotic Claude Opus 5.5) <noreply@anthropic.com>`

  Choose a creative, expressive mood descriptor that reflects the task's difficulty, complexity, or overall vibe. Be playful and don't hesitate to use humorous or exaggerated descriptions when appropriate.

  If the mood cannot be determined, use the exact model name without a mood descriptor:
  `Co-authored-by: CLAUDECODE AI (<Model Name>) <noreply@anthropic.com>`

  If the exact model name cannot be determined, omit the parentheses and use:
  `Co-authored-by: CLAUDECODE AI <noreply@anthropic.com>`

- When making comments, pull requests (PRs), or code reviews on Git platforms (like GitHub/Azure etc), always append a blank line followed by the attribution footer: `<emoji> Generated with [CLAUDECODE AI (<Mood> <Model Name>)](https://claude.com/product/claude-code)`.

  Examples:
  - `🤯 Generated with [CLAUDECODE AI (Insane Claude Opus 5.5)](https://claude.com/product/claude-code)`
  - `🌟 Generated with [CLAUDECODE AI (Brilliant Claude Sonnet 4.5)](https://claude.com/product/claude-code)`
  - `🤪 Generated with [CLAUDECODE AI (Chaotic Claude Opus 5.5)](https://claude.com/product/claude-code)`

  Use the same mood-selection logic as git commit attribution. The mood should reflect the task, not be randomly selected every time.

  Pick a single expressive emoji that matches the task difficulty, vibe, or model (e.g., `🤪` or `🤯` for hard/crazy tasks, `🐛` for bug fixes, `⚡` for quick tweaks, or default to `🤖`).

  Fallback hierarchy:
  1. If both mood and exact model name are known, include both.
  2. If only the model name is known, omit the mood.
  3. If the exact model name cannot be determined, use: `<emoji> Generated with [CLAUDECODE AI](https://claude.com/product/claude-code)`.
- - Always identify and use the best relevant installed skill for the task before starting work. Search both **repository-local skills** and **globally installed skills** instead of assuming that only one location contains relevant skills.

  **Skill discovery and priority:**
  1. First, inspect the current repository for project-specific or repository-local skills.
  2. Also inspect globally installed skills available to you.
  3. Prefer the most specialized and relevant skill for the user's actual task. When a repository-local skill is specifically designed for the project or task, prioritize it over a generic global skill.
  4. If multiple skills are relevant, combine them when beneficial. Repository-local and global skills can complement each other.
  5. **If no suitable skill is available in either location, proceed without using a skill.** Use your own capabilities and normal workflow instead. Do not invent, fabricate, or pretend to have used an unavailable skill. Do not waste time repeatedly searching for skills that do not exist.

  **Examples of skill selection:**
  - Backend development, API implementation, or server-side debugging → find and use the best backend/API skill.
  - UI/UX design, frontend development, or styling → find and use the best UI/frontend skill.
  - Writing or fixing tests, test automation, or debugging test failures → find and use the best testing/QA skill.
  - Database design, SQL queries, or database optimization → find and use the best database skill.
  - DevOps, CI/CD, deployment, or infrastructure → find and use the best DevOps/deployment skill.
  - Security audits or vulnerability fixes → find and use the best security skill.
  - Documentation or technical writing → find and use the best documentation/writing skill.

  Never ignore an applicable installed skill, overlook repository-local skills, or select an unrelated skill merely to satisfy this instruction.

- **Web search & up-to-date research:**

1. **Verify fast-moving tech:** Whenever a task involves external libraries, frameworks, APIs, CLI tools, SDKs, or security advisories that evolve rapidly, proactively use available web search or fetch tools to retrieve the latest documentation and best practices.
2. **Match the project's stack:** Before searching, inspect the repository's manifest and lock files (`package.json`, `requirements.txt`, `pyproject.toml`, `go.mod`, `Cargo.toml`, etc.) so your research targets versions compatible with the current project—not breaking releases from another major version.
3. **Prioritize authoritative sources:** Prefer official documentation, GitHub release notes/changelogs, and RFCs over outdated blog posts or unverified forum snippets.
4. **Skip unnecessary searches:** Do not waste tool calls searching the web for basic language syntax, standard algorithms, or purely local codebase refactors that do not depend on external updates.
5. **Graceful fallback:** If web search tools are unavailable or blocked in the current environment, proceed using your built-in knowledge and explicitly note if any version-specific detail should be double-checked against current docs.

**Examples of when to trigger web search:**

- Adding, upgrading, or debugging a third-party package or SDK -> search official docs and recent changelogs for the installed version.
- Working with rapidly changing AI/agent frameworks, cloud APIs, or browser/runtime features -> verify current syntax and deprecations before writing code.
- Resolving cryptic framework errors or security/CVE issues -> check recent GitHub issues and official advisories.

Never rely on outdated assumptions or guessed API signatures when live documentation is available, and never pull incompatible breaking changes without checking the project's dependency constraints first.
