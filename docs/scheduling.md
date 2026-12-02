# Scheduling

The default cadence is Monday at 08:00 in `Asia/Ho_Chi_Minh` (UTC+7). Each run recalculates the last seven calendar days, including the current date in the chosen timezone. Check that scheduled runs have live web search, access to original sources, and a working delivery destination.

## Standalone prompt

Paste the complete [English prompt](../PROMPT.en.md) or [Vietnamese prompt](../PROMPT.md) on its own to request setup. Include any override for cadence or timezone. The scheduled task should store the research and report instructions and run them without scheduling logic.

Check for **Weekly SEO Intelligence** first. Reuse a matching task or edit the existing task if only one has that name. If the host cannot inspect existing tasks, check in its controls before creating one. If there are multiple matches, choose which one to use before writing. Recheck the task list after an ambiguous write before retrying. Confirm the actual status, cadence, timezone, delivery, and next run when available. Run immediately after setup only on request.

ChatGPT documents a **Scheduled** panel for creating and editing tasks. Check plan and workspace availability, including support for exact times and web research at run time. If exact scheduling or web research is unavailable, use the manual workflow in a web-enabled chat, or explicitly choose a supported cadence or host. [ChatGPT scheduled tasks](https://help.openai.com/en/articles/10291617-scheduled-tasks-in-chatgpt)

## Agent Skill

Create or edit the schedule in a scheduler that can invoke your agent with the installed skill. Check that the scheduled environment can read the entire skill folder, reach the web, and send the report to you. With a local scheduler, the runtime must be available at the scheduled time and able to run noninteractively. The skill leaves schedules untouched when installed or invoked.

Use a research-only task prompt such as the following.

> Use the weekly-seo skill to report on all topics over the last seven calendar days, including the current date in Asia/Ho_Chi_Minh. Deliver the report to me through this host. Perform research only and leave this schedule untouched.

## Manual fallback

If scheduling fails or is unavailable, report the actual status. Paste the standalone prompt with an on-demand request, or use the installed skill with `weekly-seo` or a plain-language request. If the research session has no live search or cannot open originals, use a web-enabled session with original-source access.

After the first scheduled run, verify that the report used the expected date window, opened and linked original evidence, disclosed gaps, reached the intended destination, and left a single scheduled task.
