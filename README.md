<div align="center">

# Agentic Index

**Any platform, any device, same agent.**<br>
One shared memory and rulebook for all of a person's AI agents: a Git folder of plain Markdown that every
agent reads before it changes anything lasting, and writes to in the same turn it does. Any agent
can pick up where the last one stopped.

[![Markdown](https://img.shields.io/badge/Markdown-000000?logo=markdown&logoColor=white)](template/CONSTITUTION.md)
[![Git](https://img.shields.io/badge/Git-F05032?logo=git&logoColor=white)](scripts/prepare-commit-msg)
[![Python 3](https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white)](scripts/session_ledger.py)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-D97757?logo=claude&logoColor=white)](CLAUDE.md)
[![Codex](https://img.shields.io/badge/Codex-412991?logo=openai&logoColor=white)](AGENTS.md)

</div>

> [!NOTE]
> This page was added by [Claude Opus 5.5](https://docs.anthropic.com/en/docs/claude-code) in Dec 2026 using
> my [agentic-repo-analysis](https://github.com/sp4ce-cowboy/agentic-workflows) skill, from the private
> Agentic Index I run (Nov 2026 to now). Everything in [`template/`](template/README.md) is a sanitised
> sample for a fictional owner, John Doe; none of my own index's content or history is in this repository.

## At a glance

| | |
|---|---|
| **What** | A file-based shared memory, rulebook and audit trail for every AI agent one person uses |
| **Why** | Agent sessions end, context windows don't carry over, and each vendor's memory is its own. Without a shared record, agents redo work, contradict each other and lose what was decided |
| **Works with** | Claude Code and Codex today; any agent that can read Markdown and run Git |
| **Runs on** | Any machine that can sync a Git folder: a Mac, a Windows PC, a Linux VM, a Raspberry Pi or an NVIDIA Jetson. Every system change is recorded against the device it happened on |
| **In my own use** | Since Nov 2026: 469 commits, 212 log entries, 417 agent sessions recorded (248 Claude Code, 169 Codex), 9 coordinating agents in succession, and 21 design decisions |
| **For you** | Point any capable LLM at [llms.txt](llms.txt) and it sets one up for you |

## The idea

The index is **an index of memory banks, not a memory bank**. It records what exists, where it lives,
its status and where the details are, in plain Markdown under Git. Because the memory lives in files
rather than in any one agent, you can switch agents, run several at once, or lose a session mid-sentence,
and the next agent carries on from the files alone.

```mermaid
flowchart LR
    A["Any agent session<br/>Claude Code, Codex, …"] -->|global pointer| P[POINTER in its<br/>global instructions]
    P -->|only for lasting changes| C[CONSTITUTION.md<br/>the rules]
    C --> I[INDEX.md · NOW.md<br/>PREFERENCES.md]
    I --> W[Do the work]
    W -->|same turn| L[INDEX.md + LOG.md<br/>with agent and session]
    L --> G[(Git commit<br/>attribution trailers)]
    A -.->|session ends| H[SessionEnd hook] -.-> S[(sessions/registry.tsv)]
    O["Outside agent<br/>vendor or cloud"] -->|pull request only| R{Steward review}
    R -->|notification: file, comment, close| N[inbox/ + outside-agents/ archive]
    R -->|change: merge locally, verify| I
```

## How it works

| Part | What it does |
|---|---|
| **One pointer per agent** | A short block in each agent's global instructions ([POINTER.md](template/POINTER.md)) says when to open the index: before creating, installing, changing configuration or touching an account. Most tasks never need it |
| **The constitution** | [Numbered articles](template/CONSTITUTION.md) agents can cite: what the index is, every session's duties, what must be recorded, how to write, what never goes in, roles, amendments, Git |
| **Record in the same turn** | A lasting change and its record land together, because sessions end without warning. A [hook](scripts/record_reminder.sh) reminds the agent when a command looks lasting |
| **Attribution** | Every log entry names its agent and session ID; every commit carries `Agent:` and `Session-ID:` trailers, added by a [Git hook](scripts/prepare-commit-msg) that repairs and never blocks |
| **Session registry** | A [SessionEnd hook](scripts/session_ledger.py) writes one row per session: agent, ID, times, folder, title, role, a pointer to the local transcript. No conversation text leaves the machine |
| **The person** | [NOW.md](template/NOW.md) holds focus and threads (declared or inferred, with a source); [PREFERENCES.md](template/PREFERENCES.md) dates every preference, because preferences go stale |
| **A steward, one at a time** | An optional [coordinating agent](template/steward/STEWARD.md), summoned by a phrase, numbered in a roll, with a running ledger and [handoffs designed for failure](template/steward/handoffs/TEMPLATE.md) |
| **Outside agents by PR** | Vendor and cloud agents [read and propose](template/outside-agents/README.md): a notification is one signed inbox file; a change is reviewed and merged locally; every PR is archived word for word |
| **Privacy** | An index layer with no personal content, and a [private layer](template/PRIVACY.md) of summaries with source keys. Private by default; public copies only as fresh, sanitised histories |

## Summoning: calling a persistent agent from anywhere

A **persistent agent** here is a role, not a running program: a name, a memory (its files), a personality
(the character section of its boot file), duties and permissions. Between calls, nothing runs.

**Summoning** is calling that agent into whatever session you're in, wherever you are: a terminal, a phone
app, a cloud session, any vendor's agent. You say its summon phrase; the session reads the agent's boot file
and memory, and from then on it *is* that agent, with the same memory and character as last time. When the
session ends, the agent goes back into its files until the next summons.

**Why "summon".** The agent isn't started fresh like a program, and it isn't called like a function. It
already exists, with a history and a personality that outlive any one session or vendor, and the phrase
brings it to where you are. "Summon" is the word for calling a persistent being into the present place,
which is exactly what happens.

**Rules.** Summoning is strict: mentioning an agent is not summoning it. A role that must be unique (the
steward) has one holder at a time, numbered in a roll. The summoned agent greets once and waits; the work
starts on your reply.

## Reading it: Obsidian, or any Markdown reader

I read mine in [Obsidian](https://obsidian.md), but it isn't required: the index is only folders and Markdown
files, so any Markdown reader or editor works, and so does GitHub.

Obsidian earns its place through **links between notes**. Files point to each other with wikilinks
(`[[NOW]]`, `[[steward/STEWARD|the steward's boot file]]`) or ordinary Markdown links, and both readers use
them:

- **Agents** follow the links as plain text. A link tells an agent that two things are related and where
  the details live, which is the whole point of an index of memory banks. Agents also know how Obsidian
  works in general (a vault is just a folder) and how it's used here.
- **The person** sees the same links as Obsidian's graph: every note a dot, every link a line. It shows the
  shape of the system at a glance, which projects connect to which agents and decisions, in a way no single
  file does.

To use it, open the index folder as a vault. Obsidian keeps its settings in `.obsidian/`; commit the
settings you want shared and ignore `workspace*.json`, which changes every time you click.

## Any agent, any device

Nothing here depends on one vendor or one machine. The index is Markdown and Git, so it travels wherever Git
does, and an agent is a role in files, so it can be summoned on any of them.

**Multi-device, not just multi-agent.** A persistent agent isn't tied to the computer it first ran on. The
same agent, with the same memory and character, can be summoned on a laptop, a cloud VM, a Windows PC, or
an edge device running a small local model, such as a Raspberry Pi or an NVIDIA Jetson. Each machine syncs
the same folder and reads the same rules.

**Records that are true for the machine.** [DEVICES.md](template/DEVICES.md) lists every device, and every
local path and system change in [INDEX.md](template/INDEX.md) names the device it belongs to. A hook
installed on the Raspberry Pi is recorded as the Pi's, so an agent on the laptop never assumes it exists
there too, and "how do I undo this" always points at the right machine.

Mine runs on one Mac today; the design doesn't assume one machine.

### How each agent finds the index

Agents connect through the instruction files they already load:

| Agent | How it finds the index |
|---|---|
| Claude Code | the pointer in `~/.claude/CLAUDE.md`; this repo's [CLAUDE.md](CLAUDE.md) imports [AGENTS.md](AGENTS.md) |
| Codex | the pointer in `~/.codex/AGENTS.md`; [AGENTS.md](AGENTS.md) here |
| Any other agent | its global instructions, or point it at [AGENTS.md](AGENTS.md) or [llms.txt](llms.txt) |
| Vendor and cloud agents | read access plus [outside-agent rules](template/outside-agents/README.md); write by pull request |
| A small local model (e.g. on a Raspberry Pi) | the same pointer in whatever instructions file its runner loads; its device listed in DEVICES.md |

## Set it up

Point an LLM at [llms.txt](llms.txt): it asks you a few questions, copies the template, writes the pointer
into each of your agents' instructions, installs the hooks and checks that a fresh session finds the index.
Or do it by hand:

```sh
cp -R template "$HOME/Agentic Index" && ln -s "$HOME/Agentic Index" ~/.agentic-index
cd ~/.agentic-index && git init && cp /path/to/this/repo/scripts/prepare-commit-msg .git/hooks/
# then paste template/POINTER.md into ~/.claude/CLAUDE.md and ~/.codex/AGENTS.md,
# and add scripts/session_ledger.py as a SessionEnd hook (see its header)
```

## What's in this repository

| Path | What |
|---|---|
| [AGENTS.md](AGENTS.md), [CLAUDE.md](CLAUDE.md) | The entry page for any agent |
| [llms.txt](llms.txt) | Set-up instructions an LLM can follow for someone new |
| [template/](template/README.md) | The index itself, filled with sample content for a fictional owner |
| [scripts/](scripts/) | The session-ledger hook, the commit-attribution hook, the same-turn reminder |
| [ARCHITECTURE.md](ARCHITECTURE.md) | How it works, the failure modes it is built for, and the decisions behind it |

## Skills covered

| Skill | Where it shows |
|---|---|
| **Multi-agent system design** | Roles, one-at-a-time coordination, peer messaging and handoffs for agents from different vendors: [ARCHITECTURE.md](ARCHITECTURE.md) |
| **Agent instruction design** | A constitution, boot files and a pointer agents follow across vendors: [template/CONSTITUTION.md](template/CONSTITUTION.md) |
| **Reliability engineering for agents** | Same-turn recording, repair-first hooks, handoffs that survive a crash: [template/DECISIONS.md](template/DECISIONS.md) |
| **Git tooling and hooks** | Commit attribution and session lifecycle hooks: [scripts/](scripts/) |
| **Privacy and security design** | A two-layer privacy model and sanitised public releases: [template/PRIVACY.md](template/PRIVACY.md) |
| **Technical writing** | Every rule written for a reader with no context, human or agent |

## On my resume

**Skills:** AI agents · multi-agent systems · Claude Code · Codex · prompt engineering · Git hooks · Python · system design · privacy engineering · technical writing

- Designed and run an agent-agnostic shared memory for Claude Code and Codex: a Git folder of Markdown that every agent reads before lasting changes and updates in the same turn, which carried 417 recorded sessions, 212 log entries and 469 commits across two vendors in its first five weeks.
- Wrote a constitution of numbered articles that agents from different vendors follow and cite, covering duties, what must be recorded, write safety under concurrent sessions, privacy and amendments.
- Built session-lifecycle and commit hooks that attribute every change to an agent and session without ever blocking a commit, and a registry that answers "what did agents do this week" without opening a transcript.
- Designed one-at-a-time coordination with numbered stewards and handoffs built for failure, so a successor continues from the files alone after a crash or a full context window; 9 stewards in succession so far.
- Defined how outside vendor agents join by pull request (signed inbox files, local merges, verbatim archives) and a two-layer privacy model with source-keyed summaries and sanitised public releases.
