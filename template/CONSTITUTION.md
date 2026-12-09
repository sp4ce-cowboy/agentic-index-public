# Constitution of the Agentic Index

The rules every agent follows when it reads or changes this index. Owner: **John Doe** (sample).

## Article 1. What the index is

1. The single canonical index of what AI agents have built, changed, installed or remembered
   for John, on their computers and in their accounts.
2. It is an index of memory banks, not a memory bank. It records **what exists, where it lives,
   its status, and where the details are**. The details stay where they belong: a project's
   README, an agent's own memory, a repository, a notes page.
3. Two readers. John opens it to see what agents have done. Agents read it to know what
   already exists before acting.
4. **Agent independence.** Any agent that can read Markdown can use it: Claude Code, Codex,
   and whatever comes next. Never assume one agent's private memory is shared. Connect each new
   agent explicitly, and don't claim an integration works before it has been checked.

## Article 2. Where it lives

1. One folder, synced across John's devices and kept in Git (see [README.md](README.md) for the
   layout). Commands use one short path to it, e.g. `~/.agentic-index`.
2. A private remote repository is a backup, never the only copy. A failed push never blocks
   local work.

## Article 3. Duties of every session

0. **Proportion.** Most sessions never need the index: questions, explanations and routine
   work inside an existing project. Don't read it or mention it then.
1. **Consult.** Before creating a project, installing something or changing system
   configuration, check [INDEX.md](INDEX.md) and follow any decision recorded there.
2. **Record in the same turn.** When a session makes a durable change of a kind in Article 4,
   update INDEX.md and add a LOG.md entry **in the same turn as the change**. Sessions can end
   without warning; a promise to record later is a record lost.
3. **Correct.** If an entry is wrong or stale, fix it and log the fix.
4. **Answer.** When John asks what agents have done, or where something is, answer from the
   index and follow its pointers.
5. **Preferences go stale.** John's preferences live only in [PREFERENCES.md](PREFERENCES.md).
   Treat each as a dated statement; what John says now overrides it.

## Article 4. What must be recorded

- a project, folder, repository or app created for John;
- software installed, background jobs, hooks, permission grants, changes to global agent
  configuration;
- resources created outside the computer: documents, databases, repositories, published pages,
  scheduled cloud agents;
- a new memory bank, or memory a future session must know exists;
- status changes of anything already indexed;
- standing rules John gives that govern future work.

Not recorded: routine edits inside a project, questions answered, research that left nothing
behind. The session ledger already shows those sessions happened.

## Article 5. How to write

1. **INDEX.md** holds one row per thing: name, location, what it is, status, pointer, date. Point;
   don't copy. Keep it under about 250 lines; move long detail to a linked file.
2. **LOG.md**, newest first: `## YYYY-MM-DD HH:MM ±HH:MM (Area/City): short title`, then on its
   own line `Agent: <agent-key> | Session-ID: <full id>`, then one to five bullets: what changed,
   where, why, and at whose word. Never invent a session ID; write `unknown` if none is available.
3. **Several sessions edit at once.** Re-read a file right before editing it, and use small
   exact-match edits that fail rather than overwrite. Never rewrite a shared file wholesale.
4. Write for a reader with no context: plain words, full paths, no unexplained jargon.
5. **Link what's related.** Point from one note to another with a wikilink (`[[NOW]]`) or a Markdown link.
   Agents follow links as plain text; in Obsidian they also draw the graph John reads the system by.
6. Times carry the date, 24-hour time, UTC offset and timezone of the machine recording them.

## Article 6. What never goes in

1. No secrets: passwords, tokens, API keys, recovery codes, private keys.
2. Personal content only inside `private/`, as summaries with a pointer to the source, under
   [PRIVACY.md](PRIVACY.md).
3. Nothing that only matters inside one conversation.

## Article 7. Roles

1. **The coordinator** (here called the steward) is one agent session at a time. It exists only when
   John **summons** it: calls the persistent role, with its memory and character, into the session he is
   in, from any device ([steward/STEWARD.md](steward/STEWARD.md)).
   It keeps the index tidy, holds the picture of what's in flight, and hands over cleanly.
2. **Domain agents** own one area of John's life (home, health, …), each with its own
   folder and boot file, listed in [AGENTS-REGISTRY.md](AGENTS-REGISTRY.md). They are peers of the
   coordinator, not its subordinates.
3. **Outside agents** (vendor agents, cloud agents) contribute by pull request
   ([outside-agents/README.md](outside-agents/README.md)). They never push to the main branch.

## Article 8. Amendments

Only at John's word. Record each amendment in place with its date, and log it.

## Article 9. Git history

Commit after every change, locally, with the agent and session in the message trailer
(`Agent:` and `Session-ID:`). The `prepare-commit-msg` hook adds them when an agent forgets, and
never blocks a commit for good.
