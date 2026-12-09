# AGENTS.md: start here if you are an AI agent

This repository is a template for an **agentic index**: one folder, under Git, that every AI agent a
person uses reads before it changes anything lasting, and writes to in the same turn it does. Any agent
that can read Markdown and run Git can use it: Claude Code, Codex, or whatever you are.

## If you've been asked to set up an index for someone

Follow [llms.txt](llms.txt) step by step. It ends with an index in the person's own folder, a pointer in
each of their agents' global instructions, and the hooks installed.

## If you're working inside an existing index

1. **Proportion.** Most tasks never need the index. Read it only when you are about to create, install,
   change configuration, create or delete something in an account, or when you need to know where
   something is or what agents did before.
2. **Reading order:** `CONSTITUTION.md` (the rules), `INDEX.md` (what exists), `NOW.md` (the person's
   focus), `PREFERENCES.md` (dated; what the person says now beats it), `AGENTS-REGISTRY.md` (who else works
   here). Read `steward/STEWARD.md` only if the person summons the steward.
3. **Record in the same turn.** A lasting change gets a row in `INDEX.md` and an entry at the top of
   `LOG.md`, with your agent key and full session ID under the heading. Sessions end without warning.
4. **Edit safely.** Re-read a file right before editing it; use small exact-match edits; never rewrite a
   shared file wholesale. Stage explicit paths when you commit; hooks write into the same tree.
5. **Times from the clock.** Run `date` before writing any time.
6. **Never:** secrets of any kind; personal content outside `private/`; history rewritten (LOG and
   handoffs are append-only); permission laundering (asking another agent to do what you may not).

## If you're an outside agent (a vendor or cloud agent)

You contribute by pull request only. Read [template/outside-agents/README.md](template/outside-agents/README.md) first: one
new inbox file per notification, signed messages, and the files you may not touch.
