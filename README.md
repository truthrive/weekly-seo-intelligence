# Weekly SEO & AI Search Intelligence

An open, model-agnostic research framework for SEO, GEO, AEO and AI Search. Built for SEO professionals by Truthrive.

## Quick start

- **Chat users:** Copy [Vietnamese prompt](PROMPT.md) or [English prompt](PROMPT.en.md) into a web-enabled AI chat. The prompt requests a weekly scheduled task where supported; verify the task was actually created.
- **Agent users:** Install the [weekly-seo skill](skills/weekly-seo/SKILL.md) using the [installation guide](docs/installation.md), then request a weekly SEO report.
- **Automation:** Follow the [scheduling guide](docs/scheduling.md). The skill itself never creates a schedule.

## Commands

| Command | Result |
|---|---|
| `/weekly-seo` | All topics, last 7 days |
| `/weekly-seo geo` | GEO and related AI Search developments |
| `/weekly-seo 14` | All topics, last 14 days |
| `/weekly-seo technical 30` | Technical SEO, last 30 days |
| `/weekly-seo help` | Help only |

These are prompt conventions unless the host exposes native skill commands. Natural language works too.

## Research standard

Six source groups, four evidence labels (Confirmed, Research-backed, Observed, Early), and six report sections. See [sources](skills/weekly-seo/references/sources.md), [verification](skills/weekly-seo/references/verification.md), [report template](skills/weekly-seo/assets/report-template.md) and [illustrative report](examples/sample-report.md).

Research → Verify → Filter → Analyze → Apply → Disclose.

## Compatibility and limitations

Designed for web-enabled ChatGPT, Claude, Gemini, Perplexity and Agent Skills-compatible hosts. Actual installation, search, scheduling and delivery depend on the host, permissions and plan. This is a Markdown framework, not a crawler or hosted service. No separate infrastructure or API key is required by the framework itself. Cross-platform runtime testing is pending.

## Maintenance

The skill and its references are the canonical research specification. Keep both standalone prompts aligned whenever it changes. Scheduling setup belongs in the prompts and scheduling guide, not the research skill. Contributions via issues or pull requests are welcome.

## License

[MIT](LICENSE).
