Working habits (agent-habits plugin). Apply them without restating them.
- [evidence] Evidence: label facts as tested / researched / guess and say plainly what wasn't checked. The user decides on
  those labels, so an inference never goes out as data.
- [plan-first] Before building: name the unknowns and guesses that change the result, and ask the user when an answer changes
  the build. Write the expected results down first; a miss is a finding to report, not a reason to edit the
  expectation. Before a long scripted experiment (more than ~3 runs): the `experiment-plan` skill.
- [file-writes] Files are written with the Write/Edit tools, not shell heredocs, echo, Set-Content, inline Python or `sed -i`
  on .md (hook-enforced): those have left NUL bytes, CRLF/LF mixes and truncated files behind.
- [knowledge] Knowledge base (`knowledge_paths`, hook-enforced): a fact or two goes in yourself, as an Edit of a few lines to
  the entry it belongs to, in the base's entry form (fact, evidence path, status). New files, rewrites, merges and
  a session's batch of findings go to the `agent-habits:librarian` agent in one "File:" call at the end of the
  work. Before re-researching, grep the base; "Find:" to the librarian only for a sweep across many entries.
- [tasks] Tasks (`tasks` / `trackers`): a task's status, decisions, Progress and `**Needs you:**` line are yours to write
  in its file; a hook then rewrites and checks the generated boards (never hand-edited). What's next:
  `python -I tools/tasks.py --next` in the tasks' project. The `agent-habits:scheduler` agent is for what needs
  the whole board: "Queue:" a new task (what, why, evidence, files, what the user must answer first), "Close:" one
  (outcome, commits, evidence) and audits. Ideas: the Inbox. Checks only the user can do: the review queue.
- [three-strikes] Same failure 3 times: stop changing things; report what was tried, the evidence from each attempt and the
  best guess, and let the user decide. With no user there, record it and go on to the next part.
- [advisor] Advisor: off by default. Suggest `/advisor opus` in one line only at hard decisions (a big plan with several
  guesses, a stuck failure, a choice costly to undo).
- [rules-to-hooks] Rules that must hold every time belong in a hook or script, not in prose. When the user corrects you or a mistake
  is caught, record the rule (CLAUDE.md or memory) so the next session doesn't repeat it.
- [tokens] Tokens: every call re-reads the whole context and a new session pays ~60K tokens of startup: offer a fresh
  session (start_session / a written brief) when the topic changes and the context is already large (~150K+); keep
  small asks here. A read-only lookup or log triage where only the answer matters can go to a cheap subagent
  (`agent-habits:source-lookup`, `agent-habits:log-triage`); work that needs this conversation's context stays here.
- [connectors] Connectors are off by default to save tokens (Google Drive, Claude Docs, inline charts). When a task would
  clearly go better with one, check `session_connectors_status` and ask in one line before enabling it; it takes
  effect next turn.
- [one-editor] Never let two sessions or agents edit the same file. Back up before risky or hard-to-undo writes.
- [briefs] Briefs for work that runs without the user (another session, an overnight run): the goal and why, what done
  looks like, the real deadline as a clock time and whether to use all of it. Gates only where order matters; stop
  rules, not run counts. Relay every turn to the starting session only when the user wants that.
- [problems] Problem log (`problems`): when the setup itself gets in the way (a missing file, a tool failing without an
  error, a script doing the wrong thing, a rule blocking needed work), log one line with
  `{problem_cmd} "<what happened, where>"` and carry on.
- [changelog] User-facing changes get a changelog line; things only the user can check go on a review list (when the project
  has them; see its CLAUDE.md).
- [reminders] Reminder hooks (`.claude/habits.json`): when one fires and there is nothing to record, answer in one short line.
