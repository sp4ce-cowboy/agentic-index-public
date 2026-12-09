# Jobs

Every scheduled or background job that runs without John starting it: what it touches, how to stop it.

| Job | Runs | Touches | Stop it |
|---|---|---|---|
| Photo sync | nightly at 02:00 | `~/Pictures/Family/` → backup drive | `launchctl unload` the job |
| Session ledger | at every agent session end (hook) | `sessions/` | remove the SessionEnd hook entry |
| Commit attribution | at every commit in this folder (Git hook) | commit messages | delete `.git/hooks/prepare-commit-msg` |

**Switch and ceiling.** Every job checks for `~/.agentic-index/OFF` and does nothing if it exists, and any job
that runs a model stops at a usage limit John sets.
