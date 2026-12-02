# Installation

## Chat users
Copy the entire [Vietnamese prompt](../PROMPT.md) or [English prompt](../PROMPT.en.md) into a new web-enabled chat. Check the actual scheduling confirmation. If unsupported, use manual commands in the same context or save the prompt in a project.

## Agent users
The portable skill is [skills/weekly-seo](../skills/weekly-seo/SKILL.md). Install the entire folder, including references and assets, using your host's documented skill mechanism.

Clone after the initial release is merged:

```sh
git clone https://github.com/truthrive/weekly-seo-intelligence.git
cd weekly-seo-intelligence
```

For Claude Code, a project-scoped installation commonly uses `.claude/skills/weekly-seo/`; a personal installation uses `~/.claude/skills/weekly-seo/`. Copy the entire folder. For Codex and Gemini CLI, consult the current host documentation for skill directories, installer and invocation syntax. Other Agent Skills hosts may have different locations.

Official reference points:
- [Agent Skills specification](https://agentskills.io/specification)
- [Claude Code documentation](https://code.claude.com/docs/en/skills)
- [Codex documentation](https://developers.openai.com/codex/skills/)
- [Gemini CLI documentation](https://geminicli.com/docs/)

These are documentation pointers, not a claim that installation has been tested across hosts.

## Smoke test
1. Request weekly-seo help; expect usage only, no research.
2. Request a technical SEO report for the last seven days; expect the six-section format, source links and limitations.
3. Without web access, expect an explicit limitation rather than invented updates.
4. Verify the skill has not created or changed a scheduled task.

The host must provide web research. Some coding agents have no web search or restrict network access. Do not grant broad network permissions solely to install this framework.
