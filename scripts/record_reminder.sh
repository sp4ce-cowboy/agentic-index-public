#!/bin/sh
# Same-turn recording reminder: a Claude Code PostToolUse hook for Bash.
# When a command looks like a lasting change (creating a repo, installing software, scheduling a job),
# it reminds the agent to record it in the index in the same turn. It never blocks anything.
#   "hooks": {"PostToolUse": [{"matcher": "Bash", "hooks": [{"type": "command",
#             "command": "sh /path/to/scripts/record_reminder.sh"}]}]}
input=$(cat)
case "$input" in
  *"gh repo create"*|*"brew install"*|*"npm install -g"*|*"pip install"*|*"launchctl load"*|*"crontab"*|*"git init"*)
    echo '{"hookSpecificOutput":{"hookEventName":"PostToolUse","additionalContext":"Agentic Index: this may be a lasting change (Constitution, Article 4). If it is, record it in INDEX.md and LOG.md before ending this turn."}}'
    ;;
esac
exit 0
