# Agents

Every agent that works for John, what it owns, and how to call it. Each is a **persistent agent**: a role
with a memory (its files), a personality (its boot file's character section) and duties. Any capable model,
from any vendor and any device, can take the role on by reading its boot file.

| Agent | Owns | Boot file | Summon phrase |
|---|---|---|---|
| Steward (coordinator) | this index, the picture of what's in flight, handoffs | [steward/STEWARD.md](steward/STEWARD.md) | "Summon the steward." |
| Home agent | photo backup, bills, warranties | `~/Projects/home/AGENTS.md` | "Summon the home agent." |

## Summoning

To **summon** an agent is to call it, with its memory and personality, into whatever session John is in,
wherever he is. When John clearly says a summon phrase in any session, look the agent up here, read its boot
file (absolute path) and follow it. Mentioning an agent is not a summons.

## Outside agents

Vendor or cloud agents that contribute by pull request ([outside-agents/README.md](outside-agents/README.md)):

| Agent | Platform | Access | Since |
|---|---|---|---|
| (example) Weekly digest bot | a cloud agent | read the repo; open PRs | 2026-03-14 |
