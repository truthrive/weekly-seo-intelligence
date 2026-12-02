# Scheduling

The scheduler decides **when** to run; the skill decides **how** to research. Installation and research do not authorize scheduling.

## Standalone prompt
Paste the complete prompt into a supported chat. The default request is Monday 08:00 Asia/Ho_Chi_Minh. Check that the host confirms a real scheduled task, correct timezone, next run and delivery. Update existing tasks instead of duplicating them. Do not run immediately unless requested.

## Agent Skill
Use a scheduler supported by your host, with an explicit user-approved schedule and access to the installed skill and web search.

Suggested invocation:

> Run the weekly-seo skill for all topics over the last seven calendar days, including today. Deliver the report directly to me. Do not recreate or change this schedule.

A local scheduler also needs an authenticated, noninteractive agent runtime and a delivery destination. This repository supplies neither a hosted service nor credentials. Verify that the scheduled environment can access the complete skill folder and sources.

## Manual execution
Use /weekly-seo or natural language without changing the schedule. Help never triggers web research.

## Validation
Confirm actual creation, next execution and delivery settings in the host UI. On the first real run, verify dates, citations, research limitations and absence of duplicate tasks. If scheduling is not supported, use manual runs. Never claim a task exists without confirmation.
