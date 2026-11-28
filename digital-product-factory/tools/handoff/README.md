# Local handoff runner (safe, resumable)

Purpose: check the authorised branch for new reviewer reports in `reviews/`, record what was seen, and tell the operator what needs production work. It never publishes, never spends money, never force-pushes, and never edits books by itself. Production is done by a Claude Code session following `prompts/AUTOMATED_REVIEW_AND_CLAUDE_HANDOFF.md`.

## Safety rules built in
- Single instance: an exclusive `flock` on `tools/handoff/.runner.lock`. A second run exits at once.
- Read-only on content: it fetches and inspects; it does not merge into local work.
- State file `tools/handoff/state.json` records the last reviewed commit and review file names, so each run processes only new items (no duplicate processing).
- Refuses to run if the working tree has uncommitted changes to tracked files.
- No credentials are stored in the repository.

## Run
`bash tools/handoff/run_handoff_cycle.sh`

Output: `tools/handoff/last_run.md` (status, new review files, next action). Logs are appended to `tools/handoff/runner.log`.

## Schedule (optional)
Run the script from the operator's machine with cron or a scheduler, every hour, only while Claude Code is available to act on the output. A file in GitHub does not start Claude by itself.
