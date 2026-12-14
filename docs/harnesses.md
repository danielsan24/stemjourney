# How coding agents find the rules and skills in this repository

`AGENTS.md` at the root is the single source of the rules. `skills/` at the root holds the skills, one folder per skill with a `SKILL.md`. Every other harness file is a thin pointer to these two places; no rule is written twice.

All facts below come from the vendors' official pages, read on 2026-12-14. "Not documented" means the official page does not say; test before relying on it.

Note on Cursor: `cursor.com/docs/...` and `cursor.com/help/...` now redirect (HTTP 308) to `docs.grok.com/build/agents-window/...`. The pages there use Cursor's paths (`.cursor/rules`, `.cursor/skills`). We cite both the address we requested and the address that served the page.

## Sources

| Harness | Pages read (2026-12-14) |
|---|---|
| Agent Skills spec | https://agentskills.io/specification |
| Claude Code | https://code.claude.com/docs/en/memory ; https://code.claude.com/docs/en/skills |
| OpenAI Codex CLI | https://learn.chatgpt.com/docs/agent-configuration/agents-md (redirected from developers.openai.com/codex/guides/agents-md) ; https://learn.chatgpt.com/docs/build-skills (from developers.openai.com/codex/skills) ; https://learn.chatgpt.com/docs/config-file/config-advanced |
| Cursor | https://docs.grok.com/build/agents-window/rules (from cursor.com/docs/context/rules) ; https://docs.grok.com/build/agents-window/help/customization/rules (from cursor.com/help/customization/rules) ; https://docs.grok.com/build/agents-window/skills (from cursor.com/docs/context/skills) |
| GitHub Copilot coding (cloud) agent | https://docs.github.com/en/copilot/how-tos/configure-custom-instructions/add-repository-instructions ; https://docs.github.com/en/copilot/concepts/agents/about-agent-skills ; https://docs.github.com/en/copilot/how-tos/use-copilot-agents/cloud-agent/add-skills |
| Gemini CLI | https://geminicli.com/docs/cli/gemini-md/ ; https://geminicli.com/docs/reference/memport ; https://geminicli.com/docs/cli/skills/ ; https://geminicli.com/docs/cli/creating-skills/ |

## 1. Instruction files

| Harness | Files read | Sub-folders | Reads `AGENTS.md` natively? | Source |
|---|---|---|---|---|
| Claude Code | `CLAUDE.md`, `.claude/CLAUDE.md`, `CLAUDE.local.md`, `.claude/rules/**/*.md`, `~/.claude/CLAUDE.md` | Files above the working directory load at launch; sub-folder `CLAUDE.md` loads when Claude touches a file there | Yes from v2.1.277, but by default **only when there is no `CLAUDE.md`/`CLAUDE.local.md`** in the working directory or above. Some sessions cannot read it; the page says to import it from a `CLAUDE.md` there | [memory](https://code.claude.com/docs/en/memory) |
| Codex CLI | Per directory: `AGENTS.override.md`, else `AGENTS.md`, else names in `project_doc_fallback_filenames`; global `~/.codex/AGENTS.override.md` or `AGENTS.md` | Root (git root) down to the current directory, at most one file per directory, concatenated root first; closer files win | Yes (primary format) | [agents-md](https://learn.chatgpt.com/docs/agent-configuration/agents-md) |
| Cursor | `AGENTS.md`, `CLAUDE.md` (root, always applied), `.cursor/rules/**/*.mdc` (front matter `description`, `globs`, `alwaysApply`); `.cursorrules` is legacy | Nested `AGENTS.md` applies to its folder and children; more specific wins | Yes | [rules](https://docs.grok.com/build/agents-window/rules), [help/rules](https://docs.grok.com/build/agents-window/help/customization/rules) |
| Copilot coding agent | `.github/copilot-instructions.md`; `.github/instructions/**/*.instructions.md` (`applyTo`, `excludeAgent`); `AGENTS.md` anywhere; or a single root `CLAUDE.md` or `GEMINI.md` | Nearest `AGENTS.md` takes precedence | Yes | [repository instructions](https://docs.github.com/en/copilot/how-tos/configure-custom-instructions/add-repository-instructions) |
| Gemini CLI | `GEMINI.md` (global `~/.gemini/GEMINI.md`, workspace and parents, plus just-in-time scan when a tool touches a folder) | Yes, just-in-time up to a trusted root | **No by default.** Add it with `context.fileName` in `settings.json`, for example `["AGENTS.md", "GEMINI.md"]` | [gemini-md](https://geminicli.com/docs/cli/gemini-md/) |

## 2. Agent Skills

The open format ([spec](https://agentskills.io/specification)): a folder containing `SKILL.md`, YAML front matter then Markdown; optional `scripts/`, `references/`, `assets/`.

| Field | Required | Rule |
|---|---|---|
| `name` | yes | 1-64 chars, `a-z`, `0-9`, `-`; no leading/trailing or double hyphen; **must equal the folder name** |
| `description` | yes | 1-1024 chars; what it does and when to use it |
| `license` | no | licence name or bundled file |
| `compatibility` | no | 1-500 chars |
| `metadata` | no | map of string to string |
| `allowed-tools` | no | space-separated, experimental |

Spec guidance: `SKILL.md` under 500 lines (body under about 5000 tokens); file references relative to the skill root, one level deep.

| Harness | Supports the format | Project folders | User folders | Front matter read | Symlinks | Source |
|---|---|---|---|---|---|---|
| Claude Code | Yes | `.claude/skills/<name>/` from the start directory up to the repo root; `<subdir>/.claude/skills/` on demand. **Not `skills/`, not `.agents/skills/`** | `~/.claude/skills/` | all spec fields (`license`, `compatibility` accepted but not acted on) plus its own (`when_to_use`, `paths`, `disable-model-invocation`, `user-invocable`, `context`, ...); unknown keys ignored | Yes: a `<skill-name>` entry may be a symlink to a folder | [skills](https://code.claude.com/docs/en/skills) |
| Codex CLI | Yes | `.agents/skills` in every directory from cwd up to the repo root | `$HOME/.agents/skills`; admin `/etc/codex/skills` | `name`, `description` required; other options go in `agents/openai.yaml` | Yes, symlinked skill folders are followed | [build-skills](https://learn.chatgpt.com/docs/build-skills) |
| Cursor | Yes | `.agents/skills/`, `.cursor/skills/`; compatibility: `.claude/skills/`, `.codex/skills/`; nested ones scoped to their folder | `~/.agents/skills/`, `~/.cursor/skills/`, `~/.claude/skills/`, `~/.codex/skills/` | `name` (must match folder), `description`, `paths`, `disable-model-invocation`, `metadata`, `icon`, `color`, legacy `globs` | Not documented | [skills](https://docs.grok.com/build/agents-window/skills) |
| Copilot coding agent | Yes | `.github/skills`, `.claude/skills`, `.agents/skills` | `~/.copilot/skills`, `~/.agents/skills` (cloud sessions: dotfiles repo `.copilot/skills`) | `name`, `description` required; `license`, `allowed-tools` optional | Not documented | [about skills](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills), [add skills](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/cloud-agent/add-skills) |
| Gemini CLI | Yes | `.gemini/skills/` or alias `.agents/skills/` (alias wins on a name clash) | `~/.gemini/skills/` or `~/.agents/skills/` | `name`, `description` documented | Not documented (`gemini skills link` links a skill into the user folder) | [skills](https://geminicli.com/docs/cli/skills/), [creating](https://geminicli.com/docs/cli/creating-skills/) |

No harness documents reading skills from a bare `skills/` folder at the root (Claude Code does so only inside a plugin).

## 3. Imports, pointers and symlinks in instruction files

| Harness | Import syntax | Limits | Symlinks | Source |
|---|---|---|---|---|
| Claude Code | `@path` anywhere in `CLAUDE.md`/`AGENTS.md`; relative to the importing file; ignored in code spans | 4 hops deep | `.claude/rules/` symlinks supported; targets outside the working dir need approval; network paths not followed. `claude-md-and-agents-md` mode skips an `AGENTS.md` already loaded "through import or symlink" | [memory](https://code.claude.com/docs/en/memory) |
| Codex CLI | Not documented | — | Not documented for instruction files | [agents-md](https://learn.chatgpt.com/docs/agent-configuration/agents-md) |
| Cursor | `@file` in a rule is **not inlined**; the agent reads it with its tools when needed | — | Not documented | [rules](https://docs.grok.com/build/agents-window/rules) |
| Copilot coding agent | Not documented | — | Not documented | [repository instructions](https://docs.github.com/en/copilot/how-tos/configure-custom-instructions/add-repository-instructions) |
| Gemini CLI | `@./path.md` (relative or absolute); ignored in code blocks; circular imports detected; imports restricted to allowed directories | depth 5 by default | Not documented | [memport](https://geminicli.com/docs/reference/memport) |

## 4. Size limits

| Harness | Limit | Source |
|---|---|---|
| Claude Code | Guidance: `CLAUDE.md` under 200 lines; imports do not reduce context cost. Skill listing: `description` + `when_to_use` cut at 1,536 chars; `SKILL.md` under 500 lines | [memory](https://code.claude.com/docs/en/memory), [skills](https://code.claude.com/docs/en/skills) |
| Codex CLI | `project_doc_max_bytes`, default 32 KiB for the combined chain; files after the limit are not added. Skills list: 2% of context or 8,000 chars; descriptions shortened first | [agents-md](https://learn.chatgpt.com/docs/agent-configuration/agents-md), [build-skills](https://learn.chatgpt.com/docs/build-skills) |
| Cursor | Guidance only: rules under 500 lines | [rules](https://docs.grok.com/build/agents-window/rules) |
| Copilot coding agent | Not documented | — |
| Gemini CLI | Not documented | — |

Practical rule: keep `AGENTS.md` well under 32 KiB, since Codex stops there.

## 5. What this repository does

Files (exact content):

1. `AGENTS.md` - the rules. Nothing else holds rules.
2. `CLAUDE.md` - one line:
   ```
   @AGENTS.md
   ```
   Claude Code imports it on every version and in sessions where native `AGENTS.md` reading is off. Because `CLAUDE.md` exists, Claude Code would otherwise ignore `AGENTS.md`. Cursor and Copilot also read a root `CLAUDE.md`; for them it is one harmless line and they read `AGENTS.md` directly.
3. `.gemini/settings.json`:
   ```json
   { "context": { "fileName": ["AGENTS.md"] } }
   ```
4. `.agents/skills/<name>` - one relative symlink per skill, `-> ../../skills/<name>`. Found by Codex, Cursor, Copilot and Gemini CLI.
5. `.claude/skills/<name>` - one relative symlink per skill, `-> ../../skills/<name>`. Found by Claude Code (symlinked entries documented).

Not needed: `.github/copilot-instructions.md`, `GEMINI.md`, `.cursor/rules/`, `.cursorrules`, `.github/skills/`, `.cursor/skills/`.

`make skills` creates or refreshes the symlinks (`ln -sfn ../../skills/<name> .agents/skills/<name>` and the same under `.claude/skills/`) and CI fails if a skill in `skills/` has no link or a link points nowhere.

Where a pointer may not work, and what to do:

- **Windows checkouts**: git writes symlinks as small text files unless `core.symlinks=true` and Developer Mode are on. Enable them, or run `make skills`, or copy `skills/*` into `.agents/skills/` locally (do not commit the copy).
- **Cursor, Copilot, Gemini CLI**: symlink following is not documented. If a skill does not appear, copy the folder into `.agents/skills/` locally and report it.
- **Copilot**: personal skills are not available in cloud sessions unless placed in a dotfiles repository; project skills via `.agents/skills` are enough here.
- **Gemini CLI** reads `AGENTS.md` only through the settings file above. If it is not picked up (check with `/memory show`), add `"context": {"fileName": ["AGENTS.md", "GEMINI.md"]}` to `~/.gemini/settings.json`.
- **Codex**: no import syntax is documented, so nothing may live outside `AGENTS.md` that Codex must see at start.
- **Cursor**: an `@file` reference is not inlined, so `AGENTS.md` must state every always-needed rule itself, not by reference.
