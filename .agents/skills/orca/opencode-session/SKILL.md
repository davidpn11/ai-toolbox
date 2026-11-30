---
name: opencode-session
description: "Start OpenCode in a visible Orca child workspace with its configured provider or a requested provider/model, collect the answer, and close the extra setup terminal."
argument-hint: "<task brief> [provider/model]"
---

# OpenCode session

Load the bundled `orca-cli` guide and use its selected executable for these commands. Use the configured OpenCode model by default. A requested provider/model can be local or hosted.

1. Create the child with `orca worktree create --name <slug> --parent-worktree active --agent opencode --prompt "<brief>" --json`. From a folder Workspace, also pass the intended Git repo. For an explicit model override, create the child without an agent, then use `orca agent launch --worktree <exact-selector> --agent opencode --model <provider/model> --prompt "<brief>" --json`.
2. Save the exact child address, launch outcome kind, agent handle and prompt receipt. If launch partially succeeds, inspect that child before retrying.
3. List the child's terminals. Identify the extra setup shell from setup output or launch metadata. When setup ran, wait for its completion in **that shell** and confirm it is idle. When no setup ran, confirm the spare shell is an unused default shell created for this launch. Exclude the agent's own handle and any configured user tabs. Immediately before closing, re-read the handle and its state. Use `orca terminal close --terminal <setup-handle> --json`, then list again to confirm the setup terminal is gone and the agent surface remains. If identity or completion is uncertain, leave it open, revisit after the answer, and report any remaining terminal. A timeout or position in the list does not establish identity.
4. Wait for the launched agent using its exact child address and handle. Read the final assistant message. If the transcript is needed, match the OpenCode session in the child checkout and export its session ID. A waiting agent may need input, and a missing agent needs investigation.
5. Return the result and child address. Closing the setup shell leaves the child workspace available for follow-up.
