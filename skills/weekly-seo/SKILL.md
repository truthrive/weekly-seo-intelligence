---
name: weekly-seo
description: Research and verify recent SEO, GEO, AEO and AI Search developments. Use for weekly search industry digests or date-bounded updates on SEO, technical and content SEO, local search, ecommerce, SEO automation, and search research.
license: MIT
---

# Weekly SEO & AI Search Intelligence

## Invocation

Accept natural-language research and help requests, or these command forms with or without the leading slash:

```text
/weekly-seo
/weekly-seo [topic]
/weekly-seo [days]
/weekly-seo [topic] [days]
/weekly-seo help
```

Topics are `seo` (Google Search), `geo`, `aeo`, `ai-search`, `technical` (including structured data), `content` (including E-E-A-T), `local`, `ecommerce`, `automation` (including SEO tools and AI), and `research` (including studies, cases and experiments). A single token after the command is a topic or a day count. With two tokens, expect a topic followed by a day count. Days must be a positive whole number written in digits. Help, an unknown topic, an invalid count, or extra arguments produce usage only, with no research. The host determines whether the slash form is available as a native command.

Default to all topics, seven calendar days including today, and global coverage with Vietnam applicability. Use the requested timezone, or `Asia/Ho_Chi_Minh` (UTC+7) by default. Compute the inclusive start by subtracting `(days - 1)` calendar days from today's local date. Honor the requested audience, market and output language. Default to Vietnamese with English technical terms.

## Research

1. Determine the current date, inclusive window, and topic scope for this run. If live web search or original-source access is unavailable for the run, state the limitation, ask for a web-enabled session, and stop without a report.
2. Read the [source library](references/sources.md) and [verification rules](references/verification.md). Search the relevant source groups, open original evidence, and record coverage and access gaps. If individual sources are unavailable, continue with accessible originals and disclose the gaps.
3. Use the [report template](assets/report-template.md) for output. Report only material developments supported by accessible originals and state when none qualify. Separate evidence from interpretation and proposed actions.

The skill performs research when invoked manually or by an existing scheduler. Never create, update, or recreate a schedule while installing or invoking the skill. For scheduling questions, direct the user to their host's scheduling controls without running research or changing tasks.
