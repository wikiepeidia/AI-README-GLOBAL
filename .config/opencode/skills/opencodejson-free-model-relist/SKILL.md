---
name: opencodejson-free-model-relist
description: Refresh the global OpenCode catalog of verified free chat models from OpenRouter, OpenCode, and Groq. Use when asked to rebuild the free list, restore a missing free model, or remove paid or unverified models from these providers.
---

# Refresh OpenCode's free model catalog

## Identify the configuration and catalog

1. Run `opencode --version`. Locate the active global `opencode.json` or `opencode.jsonc` in the OpenCode config directory, normally `~/.config/opencode` (`%USERPROFILE%\.config\opencode` on Windows). Account for config path overrides, both extensions being present, and project-level settings that can affect verification. Use the [configuration documentation](https://opencode.ai/docs/config/#locations) and [V1 migration guide](https://opencode.ai/docs/migrate-v1/#providers) to identify the syntax for the installed major version.
2. In V1, run `opencode models --refresh` once, then use `opencode models openrouter`, `opencode models opencode`, and `opencode models groq` to see the effective catalog. In V2, use the live `/models` selector or the installed CLI's documented catalog command. The effective catalog can already be filtered and may omit newly published models or disconnected providers. Check the upstream sources below for candidates hidden by existing filters. Treat a listing failure as a verification gap and preserve that provider's configuration until it can be verified.
3. Check exact IDs and chat availability for the configured account and endpoint. A listing or a model's name alone does not establish free use.

| Provider | Evidence to require |
| --- | --- |
| OpenRouter (`openrouter`) | Require a `:free` variant with zero applicable prices in the current [OpenRouter Models API](https://openrouter.ai/docs/api_reference/models). Preserve any `author/model` portion of the ID. |
| OpenCode (`opencode`) | Verify the exact ID against [OpenCode's current free models](https://opencode.ai/docs/console/models/#free-models). Check IDs with and without a `-free` suffix against the same source. |
| Groq (`groq`) | Check [Groq's Free Plan limits](https://console.groq.com/docs/rate-limits) and the organization plan in use. Include a model only when the configured account can use its free allowance without paid usage. |

## Apply the matching schema

Work only on the three named providers. Preserve provider settings, model overrides, credentials, plugins, MCP servers, permissions, agents, and commands. Use a JSONC-aware edit for commented files. Keep provider-local IDs in provider settings by removing only the first `provider/` prefix. For example, `openrouter/example/model:free` becomes `example/model:free` under `openrouter`.

- **OpenCode V1:** Set `provider.<id>.whitelist` to the verified model IDs. This allowlist excludes new IDs until a later refresh verifies them. Check `provider.<id>.blacklist` for conflicting entries. Preserve explicit blocks outside the requested change. See [V1's provider filtering implementation](https://github.com/anomalyco/opencode/blob/v1.19.6/packages/opencode/src/provider/provider.ts).
- **OpenCode V2:** Use `providers.<id>.models.<model-id>.disabled` for models in the current inventory. Set it to `true` for known paid or unverified models and remove a conflicting disable flag for verified models that the user wants re-enabled. Keep the other fields on each model. A per-model disable list covers the checked inventory and must be refreshed when new models appear. V2 ignores V1 model allowlists. See [V2 model configuration](https://opencode.ai/docs/models/) and the [migration guide](https://opencode.ai/docs/migrate-v1/).

Check `model`, V1 `small_model`, and agent or command model overrides for references that would become unavailable. Keep valid defaults. If a configured default would be excluded, identify an available verified free replacement or ask the user which free model to use. Report conflicting agent and command overrides within their existing scope.

## Back up, validate, and report

1. When applying a change, create a timestamped backup beside the active file. Stage the edit, validate it as JSON or JSONC and against the installed OpenCode configuration, and review the diff before replacing the file.
2. Recheck the effective catalog for all three providers and compare it with the verified set. Confirm that intended defaults are available. If the applied edit broke validation or exposed known paid models within scope, restore the backup and report the failure. When a provider or project override cannot be checked, report it as unverified. Catalog checks do not require inference requests.
3. Report the verified count per provider, what changed, any unavailable or unverified items, the backup path, and the validation result. After a successful change, ask the user to restart OpenCode to reload the settings. Leave the running session alone.
