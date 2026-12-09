# Decisions

The decisions behind the index, each with the problem, the options and the trade-off. Long reasoning
lives in [write-ups/](write-ups/README.md).

## D1. State lives in files
- **Problem:** agent sessions end, context windows don't survive, and each vendor's memory is its own.
- **Options:** each agent's built-in memory; a memory service or vector store; plain Markdown in Git.
- **Decision:** Markdown files in one synced, versioned folder.
- **Trade-off:** any agent can read it, people can too, and Git gives history ↔ no semantic search, and agents must be told to use it.

## D2. An index of memory banks, not a memory bank
- **Decision:** the index records what exists and where; details stay in their homes.
- **Trade-off:** small enough to read every time ↔ one more hop to the details.

## D3. Record in the same turn
- **Problem:** sessions die mid-task; "I'll log it at the end" gets lost.
- **Decision:** the change and its record land in the same turn.

## D4. One coordinator at a time
- **Problem:** forks, resumed copies and other agents could all act as the coordinator.
- **Options:** lease files and write locks; a plain rule plus a numbered roll.
- **Decision:** the rule and the roll. **Trade-off:** simple ↔ relies on agents following it (see D10).

## D5. Handoffs designed for failure
- **Decision:** the index is the memory, not the session. A running ledger of open loops lets a successor continue after an unplanned end.

## D6. Boot, greet, wait
- **Problem:** a coordinator that boots and starts working in the same turn skips the owner's check.
- **Decision:** the boot ends with a one-line greeting saying where things stand; work starts on the owner's reply.

## D7. A private layer of summaries
- **Options:** no personal content; full copies; summaries with source keys.
- **Decision:** summaries with source keys, in `private/`, with the whole repository kept private.
- **Trade-off:** the coordinator knows the owner ↔ repository access is access to that layer.

## D8. Transcripts stay on the machine
- **Decision:** the registry stores pointers to transcripts, never their text. Session IDs are pointers, not keys.

## D9. Free watching, rare model runs
- **Decision:** background jobs watch with cheap scripts and wake a model only when something needs judgement.
- **Trade-off:** low cost ↔ slower reactions than a model on a timer.

## D10. Expect agent mistakes: guard, detect, repair
- **Problem:** agents don't always follow rules; that's an engineering fact, not a failure of instructions.
- **Decision:** guards where cheap (hooks), detection where possible (registry, log checks), and repair as a normal duty.

## D11. A commit hook that repairs first and never blocks for good
- **Decision:** the hook adds missing attribution trailers itself; committing matters more than a perfect message.

## D12. Roles in their own column
- **Decision:** a session's role (coordinator, domain, scheduled, tool) is a separate registry field, not mixed into the agent's own `kind`.

## D13. Outside agents contribute by pull request
- **Decision:** vendor and cloud agents never push; they open PRs the coordinator reviews and merges.

## D14. The index is the record; GitHub is a channel
- **Decision:** PRs and their comments are archived word for word in `outside-agents/`; only what's merged into the files counts.

## D15. The index as extension, vendor agents as hands
- **Decision:** the owner's own agents keep the record and the judgement; vendor agents with account access do bounded jobs and report back through the index.

## D16. Preferences go stale; declared beats inferred
- **Decision:** every preference is dated and sourced; what the owner says now wins.

## D17. A plan isn't underway until the owner says so
- **Decision:** proposals are marked as proposals; nothing that needs approval runs before it.

## D18. Relays lose words
- **Problem:** an instruction passed from one agent to another drops qualifiers ("later", "only if").
- **Decision:** act on the owner's words at the source (check the transcript), not on a summary; never ask a peer to do what your own session may not.

## D19. A stable address
- **Problem:** agents key their memory to folder paths, so moving folders breaks it.
- **Decision:** reach the index through one stable path (a symlink such as `~/.agentic-index`); plan any move as one scripted change.

## D20. Background work needs a switch and a ceiling
- **Decision:** one file lists every job ([JOBS.md](JOBS.md)), one switch turns them all off, and anything that runs a model stops at a usage threshold.

## D21. Scope grows fast through go-betweens
- **Decision:** after the first milestone, ask the owner for a real test before building the next.
