# Installation

## Standalone prompt

Open a chat that supports live web search and can open source pages. Copy the entire [English prompt](../PROMPT.en.md) or [Vietnamese prompt](../PROMPT.md). To run immediately, add your report request below the pasted prompt in the same message. To request a schedule, paste the prompt on its own and follow the [scheduling guide](scheduling.md).

## Agent Skill

Clone the repository or download the source for the branch or tag you want to use.

```sh
git clone https://github.com/truthrive/weekly-seo-intelligence.git
```

For a branch preview before merge, check out `feat/initial-release` in the clone. Copy the entire [`skills/weekly-seo` folder](../skills/weekly-seo/SKILL.md), including `references/` and `assets/`, into one parent directory below. Project paths are relative to the workspace where you run the agent. A complete installation ends in `<parent>/weekly-seo/SKILL.md`.

| Host | Project parent | Personal parent | Discover and invoke |
| --- | --- | --- | --- |
| Claude Code | `.claude/skills/` | `~/.claude/skills/` | Type `/weekly-seo help` in the session or ask Claude to use the skill. |
| Codex | `.agents/skills/` | `~/.agents/skills/` | Use `/skills` or the `$` skill picker in the CLI or IDE, then ask for help or a report. |
| Gemini CLI | `.gemini/skills/` or `.agents/skills/` | `~/.gemini/skills/` or `~/.agents/skills/` | Use `/skills reload` and `/skills list`. Ask Gemini to use weekly-seo and approve activation if prompted. |
| GitHub Copilot | `.github/skills/` | `~/.copilot/skills/` | In a supported surface such as Copilot CLI, ask to use the skill by name. For cloud execution, make the project copy available in the remote repository. |

For example, in a shell opened in the **target** project, copy from the downloaded repository to Codex's workspace directory. Substitute the source path and the parent for your host. If a copy already exists, update it in place and keep a single `weekly-seo` folder.

```sh
mkdir -p .agents/skills
cp -R /path/to/weekly-seo-intelligence/skills/weekly-seo .agents/skills/
```

```powershell
New-Item -ItemType Directory -Force -Path .agents/skills | Out-Null
Copy-Item -LiteralPath 'C:\path\to\weekly-seo-intelligence\skills\weekly-seo' -Destination .agents/skills -Recurse -Force
```

Open the agent in the target workspace. If it does not discover the skill, refresh its skills or start a new session as supported by that host. The `/weekly-seo` examples are portable input conventions. Claude Code exposes the skill as a native slash command. On hosts without that native command, use the host's skill picker, omit the leading slash, or use plain language.

Install paths and invocation are documented by the host vendors. End-to-end activation, live research and scheduled delivery have not been tested across these hosts. [Agent Skills specification](https://agentskills.io/specification) · [Claude Code](https://code.claude.com/docs/en/skills) · [Codex](https://developers.openai.com/codex/skills) · [Gemini CLI](https://geminicli.com/docs/cli/skills/) · [GitHub Copilot](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills)

## Smoke test

1. Ask the installed skill for help. Expect usage only, with no research or task changes.
2. Ask for technical SEO over the last seven calendar days. In a web-enabled session, expect an inclusive date range, the six-section format, direct sources for any findings, and coverage limitations.
3. In a session without web research or original-source access, expect a limitation message without an intelligence report.
4. Check that installation and manual runs leave scheduled tasks untouched.
