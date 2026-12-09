# Devices

Every machine an agent works on, so that local paths and system changes are recorded against the right one.
Record the device beside every local path in [INDEX.md](INDEX.md); an agent on one machine never assumes a
change made on another exists where it is.

| Device | OS | User | Agents | Notes |
|---|---|---|---|---|
| `john@laptop` | macOS | john | Claude Code, Codex | main machine; all hooks installed |
| `john@gaming-pc` | Windows 11 | john | Codex | reads the index through the synced folder; no hooks yet |
| `john@pi` | Raspberry Pi OS | john | a small local model (llama.cpp) | runs the weekly backup check; session-end hook installed |
| `john@jetson` | Ubuntu (JetPack) | john | a local vision model | camera experiments; reads the index, writes through PRs |
| `cloud-vm` | Ubuntu | agent | a cloud agent | summoned for long jobs; no personal data on it |

## Setting up a new device

1. Sync the index folder (Git clone or the sync service) and make the stable path (`~/.agentic-index`).
2. Add a row above, then paste the pointer into each agent's instructions on that device.
3. Install the hooks the device's agents support, and record each in INDEX.md with this device's name.
