# Architecture

> [!NOTE]
> This architecture write-up was added by [Claude Opus 5.5](https://docs.anthropic.com/en/docs/claude-code)
> in Dec 2026 using my [agentic-repo-analysis](https://github.com/sp4ce-cowboy/agentic-workflows) skill, from
> the private Agentic Index I run (Nov 2026 to now) and its steward's architecture notes. Examples use the
> sample owner, John Doe.

## 1. Requirements

**Functional**
- Any agent, from any vendor, can find out what already exists before it acts, and leaves a record after.
- The person can see what every agent did, when, in which session, and undo it.
- A coordinating agent can be summoned by name from any session and hand over to a successor.
- Outside agents (vendor or cloud agents with their own platforms) can contribute without write access.

**Non-functional**
- **Survives failure:** a session can end at any moment, including mid-task; nothing needed later may live only in a context window.
- **Vendor-neutral:** plain Markdown and Git; no database, no service, no SDK.
- **Device-neutral:** any machine that syncs the folder can host any agent, from a laptop to a cloud VM to an
  edge device running a small model; every local change is recorded against its device.
- **Cheap:** recording and watching run without a model; a model runs only when judgement is needed.
- **Private by default,** with a safe path to publish a sanitised copy.
- **Concurrent:** several sessions may edit at once without overwriting each other.

## 2. System context

```mermaid
flowchart TB
    subgraph Person
      U[The owner]
    end
    subgraph Machine["Owner's machine(s)"]
      CC[Claude Code sessions]
      CX[Codex sessions]
      OT[Other local agents]
      IX[("Agentic Index<br/>Markdown + Git")]
      HK[Hooks<br/>session ledger, attribution, reminder]
    end
    subgraph Cloud
      GH[(Private Git remote<br/>backup + PR channel)]
      VA[Vendor and cloud agents]
    end
    U -->|asks, decides, summons| CC & CX
    CC & CX & OT -->|read before lasting changes,<br/>write in the same turn| IX
    HK -->|sessions/registry.tsv,<br/>commit trailers| IX
    IX <-->|push after commit| GH
    VA -->|pull requests only| GH
    U -->|reads| IX
```

## 3. Components

| Component | File | Role |
|---|---|---|
| Entry page | `AGENTS.md`, `llms.txt` | What any agent reads first; how an LLM sets the index up for someone |
| Pointer | `POINTER.md` (pasted into each agent's global instructions) | When to open the index, and the proportion rule: most tasks don't need it |
| Rules | `CONSTITUTION.md` | Numbered articles: what it is, duties, what to record, how to write, what never goes in, roles, amendments, Git |
| Map | `INDEX.md` | One row per thing agents created or changed: where, what, status, how to undo, when checked |
| History | `LOG.md` | Newest first, append-only; agent and session under every heading |
| The person | `NOW.md`, `PREFERENCES.md` | Focus and threads (declared or inferred, sourced); dated preferences that go stale |
| Roster | `AGENTS-REGISTRY.md` | Every agent, its home, boot file, summon phrase, how it sends and reads messages |
| Coordinator | `steward/` | Boot file, numbered roll, running ledger, handoffs (optional module) |
| Outside agents | `inbox/`, `outside-agents/` | Signed notifications by PR; verbatim archive of every PR |
| Privacy | `PRIVACY.md`, `private/` | The two-layer model, source keys, the risk register |
| Operations | `JOBS.md`, `DEVICES.md` | Every background job with its off switch; every device, and which one each local path and system change belongs to |
| Reasoning | `DECISIONS.md`, `write-ups/` | Short numbered decisions; long write-ups word for word |
| Tooling | `scripts/` | Session ledger, commit attribution, same-turn reminder |
| Reader (optional) | Obsidian vault settings in `.obsidian/` | The same folder opened in Obsidian: wikilinks between notes, drawn as a graph; any Markdown reader works too |

## 4. Data model

```mermaid
erDiagram
    SESSION ||--o{ LOG_ENTRY : "writes"
    SESSION ||--o{ COMMIT : "makes"
    SESSION }o--|| AGENT : "is run by"
    LOG_ENTRY }o--o{ INDEX_ROW : "creates or changes"
    AGENT ||--o{ INBOX_NOTE : "sends (outside agents)"
    SESSION {
        string agent
        string session_id
        string started
        string ended
        string project
        string title
        string role
        string end_reason
        string transcript
    }
    LOG_ENTRY {
        string heading_time_with_offset
        string agent
        string session_id
        string bullets
    }
    COMMIT {
        string message
        string trailer_Agent
        string trailer_Session_ID
    }
    INDEX_ROW {
        string name
        string location
        string what
        string status
        string pointer
        string checked
    }
```

Identity is the pair **agent + session_id**, never an ID pattern: two vendors may use the same format.

## 5. Key mechanisms

### Same-turn recording
The core duty (Constitution, Article 3.2). A lasting change and its record land in the same turn. The
reminder hook fires on commands that look lasting, so the duty is nudged where agents forget, and the
proportion rule keeps ordinary sessions from touching the index at all.

### Attribution
Every log entry carries `Agent: <key> | Session-ID: <full id>` under its heading. Every commit carries
`Agent:` and `Session-ID:` trailers. The Git hook fills them in when an agent forgets, from the
environment, and exits 0 whatever happens:

```sh
grep -q '^Agent:' "$msg" && exit 0
# … work out the agent from the environment …
git interpret-trailers --in-place --if-exists doNothing \
  --trailer "Agent: $agent" --trailer "Session-ID: $session" "$msg" 2>/dev/null || true
exit 0
```

### Session registry
A SessionEnd hook appends one row per session. It reads only metadata (times, folder, title) and stores a
pointer to the transcript, which stays on the machine. Every failure is silent, so a session exit is never
slowed or broken.

### Boot and summon
A persistent agent is a role kept in files (memory, character, duties), not a running process. A summon
phrase ("Summon the steward.") maps to its boot file in the registry; any session, on any vendor's agent and
from any device, that hears the phrase reads the boot file and becomes that agent. "Summon" fits because the
agent already exists and is called into the present session, rather than started blank. Invocation is strict:
mentioning an agent is not summoning it. The steward's boot reads the rules, the person's focus and the
last handoff, takes the next number in the roll, greets in one line and **stops**. Work starts on the
person's reply, so the boot is visibly complete.

### Handoffs designed for failure
The steward keeps a running ledger from its first turn: one line per topic, with pointers, not content.
A handoff follows a template (state with times, "do first" in the person's words, promises, anything
unfiled, lessons); the successor sends its questions in one batch and writes a receipt. Tiers: **live**,
**written only**, **reconstructed** from the transcript, **index only**. In the worst tier the files still
carry everything that had settled.

### Peer messaging
Sessions on one machine can message each other. Messages are signed and quote the person verbatim. A
relayed instruction is checked against the source before anyone acts on it, because relays drop words like
"later". No agent asks another to do what its own session may not (no permission laundering), and there
are no reporting lines unless the person sets them.

### Outside agents
Read access plus the entry page; write by pull request only. Triage: a **notification** (one new signed file
in `inbox/<agent>/`) is filed and the PR closed unmerged; a **change** is reviewed, merged locally and
verified line by line; a **governance** change is applied in substance by the steward. Every PR is archived
word for word: the index is the record, the platform is a channel.

## 6. Concurrency and resilience

| Risk | Guard |
|---|---|
| Two sessions edit the same file | Re-read right before editing; exact-match edits that fail instead of overwriting; never rewrite a shared file wholesale |
| A hook writes into the tree mid-commit | Stage explicit paths, never `git add -A` |
| A session dies before recording | Same-turn recording; the session registry still shows the session ran |
| Two coordinators at once | One steward at a time, a numbered roll; forks and resumed copies are not stewards |
| A sync conflict copy appears (`INDEX 2.md`) | Merge it, then tell the person it can go; never delete it yourself |
| An agent forgets attribution | The commit hook repairs it; a later check flags entries written as `unknown` |
| Agent clocks feel no time pass | Times always come from `date`, with offset and timezone |

## 7. Privacy

Two layers: the index (structure, locations, decisions, agent work; no personal content) and `private/`
(summaries about the person, each with a source key that points to where the original lives). Never in
either: secrets, card or ID numbers, other people's private information, raw journal or message text. The
repository is private, so repository access equals access to both layers; that is stated, not hidden.
Publishing follows P1: never switch a private repository to public; make a fresh, sanitised copy, sweep it
for names, emails, home paths, device names and IDs, and publish only on the owner's word. This repository
was made that way.

## 8. Decisions

The full list is in [template/DECISIONS.md](template/DECISIONS.md). The ones that shape the design:

| Decision | Alternatives | Why | Cost |
|---|---|---|---|
| State lives in files | Each agent's own memory; a memory service | Any agent and any person can read it; Git gives history | No semantic search; agents must be told to use it |
| Index of memory banks, not a memory bank | Copy details in | Small enough to read every time | One more hop to details |
| Record in the same turn | Log at the end of a session | Sessions end without warning | A little friction on each change |
| One steward at a time, numbered | Locks and leases | Simple and visible | Relies on agents following the rule, so guards and checks back it up |
| Repair-first hooks that never block | Strict hooks | A commit is never lost to a check | Imperfect messages get fixed afterwards |
| Outside agents by PR, archived | Direct write access | The owner's own agents keep the record and the judgement | Slower for outside agents |
| Two-layer privacy with source keys | No personal content; full copies | The steward knows the person without hoarding raw text | Repository access is access to the summaries |

## 9. Limits and next steps

- **Agents must follow the rules.** The design assumes they sometimes won't and guards, detects and repairs,
  but a careless agent can still write a bad entry. A periodic checker (missing attribution, stale rows,
  times without offsets) is the next tool.
- **No search beyond grep.** Fine at this size; a read-only MCP server exposing the index would help agents
  that can't run shell commands.
- **Hooks exist for Claude Code and Codex.** Other agents record by following the constitution until they
  offer lifecycle hooks.
- **Single owner.** A household or team version would need per-person private layers and access rules.
