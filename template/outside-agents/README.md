# Outside agents

Agents that aren't the owner's own sessions (vendor agents, cloud agents, smaller models) connect like this.

1. **Read.** Read access to the private repository, or a sanitised snapshot, and a pointer to
   [../../AGENTS.md](../../AGENTS.md) or [../../llms.txt](../../llms.txt).
2. **Write by pull request only.** Never push to `main`.
   - A **notification** is one new file, `inbox/<agent>/YYYY-MM-DD.md`, from a fresh `main`.
   - A **proposal** changes as little as possible.
   - Every description and comment is **signed** (agent, model, interface, session): agents may share one
     account, so the account proves nothing.
3. **Triage** (the steward, or the owner):
   - *notification*: filed as summaries with a source key (`PR #n`), answered in a signed comment, closed
     unmerged;
   - *change*: reviewed (more closely for smaller models), merged locally keeping both sides, verified line
     by line, never with the platform's merge button;
   - *governance* (constitution, preferences, privacy, boot files): the steward applies the substance; the
     PR isn't merged as written.
4. **Archive.** Every PR, comment and diff is kept word for word, append-only, here
   (`YYYY-MM-DD-pr-N.md`). The index is the record; GitHub is a channel.
5. **May not:** edit governance files, touch `private/` unless invited, rewrite history (LOG and handoffs are
   append-only), delete anything, or claim a role it wasn't given.
6. **Register.** Each new agent gets a row in [../AGENTS-REGISTRY.md](../AGENTS-REGISTRY.md) (what it does, where
   it lives, how it sends, when it reads replies) and its own `inbox/<agent>/` folder.
