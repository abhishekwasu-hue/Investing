# Credential exposure review (2026-12-01)
**Event:** during Phase 9 an environment variable named `AMW_SECRET_ANTHROPIC_API_KEY` was printed in full by a diagnostic command in the assistant's tool output (it was in the sandbox environment; the command was meant to list AMW settings). The value is **not reproduced anywhere in this repository or in these documents.** Treat that Anthropic API key as **potentially compromised**. It was not used by me for anything; no AMW code reads that variable (AMW's optional AI adapter reads `AMW_AI_API_KEY`, and `AMW_AI_PROVIDER=none` in every environment), so it belongs to the sandbox/environment configuration, not to the application.
## What was searched (exact value and the generic `sk-ant-…` pattern; values never printed)
| Location | Scope | Result |
|---|---|---|
| Git history | every ref, every added/removed line (`git log --all -p`) | **0 hits** |
| Working tree | all tracked and untracked files except `.git`, `node_modules`, `.next` | **0 hits** |
| Generated files in the sandbox | `/tmp` (build logs, scan outputs, SBOMs, test outputs) and the assistant scratchpad | **0 hits** |
| GitHub Actions logs | the 100 most recent workflow runs, 889 log files | **0 hits** |
| GitHub Actions artifacts | 6 artifacts, 108 files (image-security SBOMs and findings) | **0 hits** |
| Factory branch/PR #9 | all 56 commits and the tree, generic key/token patterns | **0 hits** |
| **The assistant's own session transcript** (sandbox file under the assistant's project directory, outside the repository) | 1 file | **contains the value** — it recorded the tool output. This is the only place found. |
Conclusion: the key was **not committed, not pushed, not logged by CI and not published as an artifact**. The exposure is limited to this assistant session (its transcript and whatever service stores session logs), which is still a reason to rotate.
## Rotation instructions (owner action — I have not revoked or replaced anything)
1. Anthropic Console (console.anthropic.com) → **Settings → API keys**. Find the key by its name/last characters (the sandbox variable's owner knows which workspace it belongs to).
2. Check **Usage / Cost** for the key for unfamiliar requests since it was created (spend or call spikes would indicate misuse).
3. **Create a new key** (new name, ideally with a workspace spend limit), then **delete/disable the old key**. Order matters: create → update consumers → delete.
4. Update the place that injects `AMW_SECRET_ANTHROPIC_API_KEY` into the assistant environment (the claude.ai environment/secret settings for this project) with the new value, or remove the variable if it is not needed. AMW itself does not need it (AI provider is `none`).
5. If you also use the same key elsewhere (other apps, CI secrets, `.env` files), rotate those consumers in step 3 as well.
6. Optional hardening you can enable in GitHub (repository Settings → Code security): **Secret scanning** and **Push protection**, so a key pasted into a commit is blocked.
## Practices applied from now on
Diagnostic commands in this project must never dump the environment (`env`, `printenv`) or secret-named variables; `scripts/vps_readonly_assessment.sh` already avoids environment output and has a test with a canary secret. No `.env*` files are tracked (`.gitignore`), generated secrets are created on the server and never printed (`scripts/staging_install.sh`).
