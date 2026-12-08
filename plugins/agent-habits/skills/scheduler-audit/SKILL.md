---
name: scheduler-audit
description: Audit the project's work trackers with the scheduler agent - stale lists, items in two lists, closed tasks still in a plan lane, task cycle times, failed runs and rework, blocked tasks waiting on the user - fix the mechanical ones and write the report (habits.json trackers.audit.report). Use on a weekly scheduled run, or when the user asks to "audit the trackers" / "how is the queue doing".
---

# Audit the work trackers

1. Read `.claude/habits.json`: `tasks` (or `trackers.map`) and `trackers.audit.report` must exist (optional `audit.repos`: repos
   whose commits tasks cite; `audit.runs`: test-run indexes). Missing: say so and offer to add it (skill
   `habits-setup`); stop.
2. Agent tool, `subagent_type: "agent-habits:scheduler"`, prompt starting with `Audit:` plus the project dir. Run it in the background when
   other work is going on. With a problem log (`problems` in `habits.json`), give its path too: the audit counts
   its unhandled lines, and a problem logged twice or more is one of the report's findings with a proposed fix.
3. When it returns: read the report's findings (not the whole file), check one or two of its counts against the
   source it names, and commit the report and its list fixes with explicit paths (`git commit -- <paths>`).
4. Answer the user with the 3-5 findings and their proposed fixes. Proposals that change skills, hooks or CLAUDE.md
   wait for the user's yes.
