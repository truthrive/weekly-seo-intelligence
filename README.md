# Weekly SEO & AI Search Intelligence

A model-agnostic framework for researching SEO, Generative Engine Optimization (GEO), Answer Engine Optimization (AEO), and AI Search. Truthrive publishes the same research workflow as a standalone chat prompt and a portable Agent Skill.

## Features

- Covers Google Search, technical and content SEO, local search, ecommerce, automation, and industry research.
- Uses live web research, original-source verification, and six source groups, including LinkedIn, X, and Reddit.
- Produces a six-section briefing with four evidence labels and a P0/P1/P2 action plan. See the [report template](skills/weekly-seo/assets/report-template.md) and [illustrative report](examples/sample-report.md).

## Quick start

**Standalone prompt.** Copy the full [English prompt](PROMPT.en.md) or [Vietnamese prompt](PROMPT.md) into a web-enabled chat. Pasting it alone requests schedule setup. For a manual run, paste it with a request such as “Research technical SEO over the last 14 days.” In the same chat, you can ask for another report or use the commands below.

**Agent Skill.** Copy the whole [weekly-seo skill](skills/weekly-seo/SKILL.md) into your host's discovery directory using the [installation guide](docs/installation.md). Then ask “Use the weekly-seo skill to report on the past seven days.” Installation and research leave scheduled tasks untouched.

## Commands

| Command | Result |
| --- | --- |
| `/weekly-seo` | All topics over the last seven calendar days, including today |
| `/weekly-seo geo` | GEO over the default window |
| `/weekly-seo 14` | All topics over 14 calendar days |
| `/weekly-seo technical 30` | Technical SEO over 30 calendar days |
| `/weekly-seo help` | Usage only |

Topics are `seo`, `geo`, `aeo`, `ai-search`, `technical`, `content`, `local`, `ecommerce`, `automation`, and `research`. Day counts are positive whole numbers. The slash syntax is native only on hosts that expose it. Use `weekly-seo` without the slash or ask in plain language elsewhere. The skill and Vietnamese prompt default to Vietnamese. The English prompt defaults to English. All accept an explicit language override.

## Scheduling

The default is **Monday at 08:00 Asia/Ho_Chi_Minh (UTC+7)**. Check the host for an existing task and confirm the next run after setup. To schedule the skill, configure a separate host scheduler that can load the skill and use live web research. See [scheduling and manual fallback](docs/scheduling.md).

## Compatibility and limitations

The [installation guide](docs/installation.md) documents skill discovery for Claude Code, Codex, Gemini CLI, and GitHub Copilot. Host documentation establishes install paths and invocation methods. See the guide for the scope of runtime checks. Chat use requires live web search and the ability to open source pages. Schedules and delivery depend on the host, account, and execution environment. Source restrictions or incomplete access can limit the report. The Markdown files require no separate service or API key.

## Repository structure

```text
.
├── README.md
├── PROMPT.md
├── PROMPT.en.md
├── LICENSE
├── CHANGELOG.md
├── skills/weekly-seo/
│   ├── SKILL.md
│   ├── references/
│   │   ├── sources.md
│   │   └── verification.md
│   └── assets/report-template.md
├── docs/
│   ├── installation.md
│   ├── scheduling.md
│   └── release.md
└── examples/sample-report.md
```

The [skill](skills/weekly-seo/SKILL.md), [source library](skills/weekly-seo/references/sources.md), [verification rules](skills/weekly-seo/references/verification.md), and [report template](skills/weekly-seo/assets/report-template.md) define the research standard. Update both standalone prompts when that standard changes.

## Release and validation

See the [changelog](CHANGELOG.md) and [release guide](docs/release.md) for local checks and the maintainer checklist.

## License

[MIT](LICENSE).
