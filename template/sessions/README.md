# Session registry

One row per agent session, written by lifecycle hooks, never by hand. Identity is the pair
**agent + session_id**. It points to transcripts that stay on the machine; it copies no
conversation text.

`registry.tsv` holds the rows the hook appends, one per finished session. It answers "what did agents do this
week" without opening a single transcript.
[../../scripts/session_ledger.py](../../scripts/session_ledger.py) is the hook.

| Field | Meaning |
|---|---|
| `agent` | `claude-code`, `codex`, … |
| `session_id` | the agent's own session ID |
| `started`, `ended` | local time with UTC offset |
| `project` | the folder the session ran in |
| `title` | the session's title, if the agent has one |
| `role` | `coordinator`, `domain`, `scheduled`, `tool`, `regular` |
| `end_reason` | why it ended, if the agent says |
| `transcript` | local path to the transcript (a pointer, not a copy) |
