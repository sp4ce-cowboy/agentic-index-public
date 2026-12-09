#!/usr/bin/env python3
"""Session ledger hook: append one row per finished agent session to the index's registry.

Claude Code: add to ~/.claude/settings.json
  "hooks": {"SessionEnd": [{"hooks": [{"type": "command",
            "command": "python3 /path/to/scripts/session_ledger.py --agent claude-code"}]}]}
Codex and other agents: call it from their session-end hook with --agent <key>.

Reads the hook's JSON on stdin (session_id, transcript_path, cwd, reason). Appends to
$AGENTIC_INDEX/sessions/registry.tsv (default ~/.agentic-index). Copies no conversation text.
It must never break or slow a session exit, so every failure is silent.
"""
import argparse, json, os, pathlib, sys, time

FIELDS = ["agent", "session_id", "started", "ended", "project", "title", "role", "end_reason", "transcript"]


def title_of(transcript):
    """The session's title from a Claude Code transcript, if it has one."""
    title = ""
    try:
        with open(transcript, errors="ignore") as f:
            for line in f:
                if '"customTitle"' in line or '"aiTitle"' in line:
                    rec = json.loads(line)
                    title = rec.get("customTitle") or rec.get("aiTitle") or title
    except (OSError, ValueError):
        pass
    return title


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--agent", default="claude-code")
    p.add_argument("--role", default="regular")
    a = p.parse_args()
    event = json.loads(sys.stdin.read() or "{}")
    home = str(pathlib.Path.home())
    index = pathlib.Path(os.environ.get("AGENTIC_INDEX", "~/.agentic-index")).expanduser()
    sessions = index / "sessions"
    if not sessions.is_dir():
        return
    transcript = event.get("transcript_path", "")
    started = ""
    if transcript and os.path.exists(transcript):
        st = os.stat(transcript)
        started = time.strftime("%Y-%m-%d %H:%M:%S%z", time.localtime(getattr(st, "st_birthtime", st.st_mtime)))
    ended = time.strftime("%Y-%m-%d %H:%M:%S%z")
    row = {
        "agent": a.agent, "session_id": event.get("session_id", "unknown"), "started": started, "ended": ended,
        "project": event.get("cwd", "").replace(home, "~", 1), "title": title_of(transcript) if transcript else "",
        "role": a.role, "end_reason": event.get("reason", ""), "transcript": transcript.replace(home, "~", 1),
    }
    out = sessions / "registry.tsv"
    new = not out.exists()
    with open(out, "a") as f:
        if new:
            f.write("\t".join(FIELDS) + "\n")
        f.write("\t".join(str(row[k]).replace("\t", " ").replace("\n", " ") for k in FIELDS) + "\n")


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass
