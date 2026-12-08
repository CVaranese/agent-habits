---
name: experiment-plan
description: Write the plan for a long scripted experiment (emulator / game-engine / build runs, anything over about 3 runs or a minute each) before launching it - goal, assumptions tagged verified / needs-user / unknown, prerequisites checked on disk, the cheapest run that could disprove the main assumption, the real limit and a stop rule. Use before the first such launch in a session, when the agent-habits long-run reminder fires, or when the user asks to "plan the test first".
---

# Experiment plan (before the first long run)

Long scripted runs have been launched on wrong assumptions (a documented rate limit that was wrong, a test fixture
that didn't exist, setup screens navigated by trial and error for half a session). A plan costs one short file; a wasted
run costs minutes and a lot of context. Write it, then stop for the user when anything is tagged `needs-user`.

## 1. Goal
One sentence: the number or yes/no the runs must produce, and what decision it feeds.

## 2. Assumptions, each tagged
Every fact the run design rests on (timing, polling rates, which file / state the tool loads, what the output
contains, how long a run takes). Tag each one:
- `verified` - with the source: a knowledge note (`docs/knowledge/`), a test log, a memory entry, a measured run.
  Check the note exists and says that; a remembered "it's documented" is not verified.
- `needs-user` - only the user knows or can cheaply do it (a test account, a manual setup step, a recording, "does
  the staging API reset nightly?"). Ask these before the first run, in one message.
- `unknown` - nobody knows yet; the cheapest run below should settle it first.

## 3. Prerequisites on disk
List every file the run needs (specs, fixtures, builds, scripts, output folders) with a check that it exists
(`ls`, `Test-Path`, a size). No run starts on a missing path.

## 4. Cheapest disproving run
The one shortest run that would show the main assumption wrong (one move, one frame window, one input). Run it
first; read its output before planning the rest.
**Setup check:** each trial prints the state it starts from (start position, distance to the nearest wall / ledge,
facing, velocity or preset, stage / level loaded), the plan says what each should be, and you compare them before
reading any result. A trial that started lifted, against a wall or on the wrong level measures the setup, not the
thing under test; that has cost reruns before.

## 5. Limit and stop rule
- **The real limit:** what actually bounds the runs, as a clock time or a cost (the user is back at 08:00, the PC is
  needed at 18:00, each run takes the screen), and whether to use all of it or report as soon as the answer is clear.
  A run count is not a limit by itself: a cap of 30 runs with four hours unused has left a question open that three
  more runs would have settled.
- **Stop rule for each question:** the result that ends it (two repeats agree within the margin that matters; the
  expectation is clearly met or missed) and what happens when repeats disagree (more repeats, up to a stated number).
- **Backstop:** one hard cap sized to the real limit, there for a runaway loop and not to ration the work.

State the expected result (numbers) for each planned run; a miss is a finding, not a reason to edit the expectation.
With `experiments.on_command` set in `.claude/habits.json`, the hook prints the clock and the session's start time
after each run: pace against that, not against a guess.

## Where it goes
The project's test-log or notes folder (the `experiments.plan` paths in `.claude/habits.json`), as the top of the
run's log file, dated. A plan written there this session silences the long-run reminder. Keep it short: ten lines
is normal.
