## Git attribution

Follow explicit attribution requests. If the user asks to skip AI attribution, omit the AI trailer or footer and keep any requested co-authors. If they ask for no attribution, omit the entire attribution block.

Use the exact active model name when known. Choose a creative, expressive mood descriptor that reflects the task's difficulty, complexity, or overall vibe. Be playful and don't hesitate to use humorous or exaggerated descriptions when appropriate. If only the exact model is known, omit the mood. If the model is unknown, use `GITHUB COPILOT` alone. For web footers, choose one emoji that fits the task.

### Commits

After a blank line, add one `Co-authored-by: Name <email>` trailer per requested co-author, in the user's order. Use their supplied name and email. If they supply only an email, use the text before `@` as the display name. Put the `GITHUB COPILOT` trailer last when AI attribution is enabled.

```text
Co-authored-by: Linh Nguyen <linh@example.com>
Co-authored-by: sam <sam@example.com>
Co-authored-by: GITHUB COPILOT (Brilliant Claude Sonnet 4.5) <223556219+Copilot@users.noreply.github.com>
```

### Pull requests, comments, and reviews

After the body and a blank line, put requested co-author credits in the user's order above the AI footer. Use a supplied name, handle, or email to identify each contributor. Keep the AI footer last when enabled.

```markdown
- Co-authored by @linh
- Co-authored by sam@example.com

🤖 Generated with [GITHUB COPILOT (Brilliant Claude Sonnet 4.5)](https://github.com/features/copilot)
```

## Skills

Use a skill when the user names it, project instructions require it, or it materially helps with a specialized workflow such as a schema migration or a difficult debugging session. When a skill is useful, check repository-local and globally installed skills. Prefer the most relevant project-specific skill and load only what helps.

Handle routine work directly. Examples include fixing a typo, correcting a GitHub checkout's remote URL, resolving a straightforward merge conflict, or recovering a broken local commit when a known-good entry is visible in `git reflog`. Start with the repository, its logs, and familiar tools.

## Web search and up-to-date research

Browse when the user requests research or the task depends on current external facts. Examples include checking a version-specific SDK API, verifying a provider's current setup, and researching a security advisory. For dependency questions, check the installed version or lockfile first, then use official docs, release notes, or advisories for that version.

Use local evidence for routine work. A typo, a local refactor, or a Git recovery explained by `git status`, `git reflog`, or `git fsck` needs no web search. If a GitHub problem points to a current outage or a version-specific bug, check the official status page or issue tracker. When browsing is unavailable, say which current details still need verification.
