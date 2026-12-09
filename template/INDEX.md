# Agentic Index

What exists, where it lives, its status, and where the details are. Sample rows for John.
Rules: [CONSTITUTION.md](CONSTITUTION.md). History: [LOG.md](LOG.md).

## Memory banks

| Name | Location | What | Status | Details | Checked |
|---|---|---|---|---|---|
| Claude Code memory (home project) | `~/.claude/projects/<project>/memory/` | Feedback and facts for the home agent | active | its `MEMORY.md` | 2026-03-21 10:00 +01:00 (Europe/Berlin) |
| Codex instructions | `~/.codex/AGENTS.md` | Global pointer to this index | active | Article 1.4 | 2026-03-21 10:00 +01:00 (Europe/Berlin) |

## Instruction files (loaded automatically by agents)

| File | Loaded by | What it says |
|---|---|---|
| `~/.claude/CLAUDE.md` | Claude Code, every session | The pointer in [POINTER.md](POINTER.md): when to read this index |
| `~/.codex/AGENTS.md` | Codex, every session | The same pointer |

## Projects

| Project | Location | What | Agent | Status | Details |
|---|---|---|---|---|---|
| Photo backup | `~/Projects/photo-backup/` | Nightly sync of the family photos to two drives | Home agent | active | its `PLAN.md` |
| Garden planner | `~/Projects/garden/` | Planting calendar and watering reminders | none | paused since 2026-03-20 | its `README.md` |

## System changes (by device)

| Device | Change | Location | What | Since | Undo |
|---|---|---|---|---|---|
| `john@laptop` | Claude Code SessionEnd hook | `~/.claude/settings.json` → `scripts/session_ledger.py` | Writes one ledger row per finished session | 2026-03-02 | remove the hook entry |
| `john@laptop` | Git hook | `.git/hooks/prepare-commit-msg` | Adds missing `Agent:` / `Session-ID:` trailers | 2026-03-02 | delete the file |

## Accounts and external places

| Place | What agents created there | Details |
|---|---|---|
| GitHub (private) `johndoe/agentic-index` | Backup of this folder | pushed after each commit |

## Standing rules from John

- No purchases or subscriptions without asking (2026-03-05).
- Back up a file before deleting it (2026-03-06).
