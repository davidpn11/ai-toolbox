---
name: orca-workspace-setup
description: "Create or adopt an Orca Workspace, choose repositories to clone or reuse, and install the Workspace planner and skills for its stacks."
argument-hint: "[workspace folder] [repos...]"
---

# Orca Workspace setup

Load the bundled `orca-cli` guide. Inventory the requested Workspace folder, existing clones, Git remotes, dirty worktrees and registered Orca repos. For a new Workspace, resolve the folder and repo list with the user. The root is a plain folder. Keep existing checkouts and their changes.

Use CATALOG.md in the global `project-setup` skill for stack signals and scope. Inspect manifests, CI, repo instructions and cross-repo contracts. Present one plan showing:

- **Machine** — missing global planning and Orca skills, including the bundled CLI and orchestration guides.
- **Workspace root** — `orca-planner`, `lifecycle`, `spec`, the union of specialist and reference skills needed to brief workers, and the `orca-planner` Claude agent.
- **Each repo** — remote, existing or proposed path, base branch, role, verification commands and any requested repo-specific setup. A repo used independently can have its own generic planner.

Apply the approved plan. Reuse clones after matching the remote. Clone missing repos into unused paths with `gh repo clone <owner/repo> <path>`. Register missing clones with `orca repo add --path <clone> --json` and the root with `orca repo add --path <root> --kind folder --json`, using the executable selected by the CLI guide. Keep existing registrations.

Install missing global skills once. Apply the folder layout below before installation. At the root run `npx skills add davidpn11/ai-toolbox --agent claude-code --agent codex --skill <selected-name> ... -y` at project scope. Use project-setup’s layout at the root and in each repo: real files in `.agents/skills` and `.agents/agents`, with `.claude/skills` and `.claude/agents` as folder symlinks to them. Copy .agents/agents/orca-planner.md from the same toolbox revision into the root’s .agents/agents/. Apply repo-specific installations only to the repos included in the approved plan. Preserve custom skills and existing instructions. For a Workspace using the older generic planner, replace its toolbox agent and skill at the root with `orca-planner` in the approved plan. Keep the single-repo planner in individual repos.

Merge [WORKSPACE-AGENTS.md](WORKSPACE-AGENTS.md) into the root AGENTS.md and add the CLAUDE.md import if missing. Verify the folder and repo registrations by ID, installed skills by scope, and each repo’s verification commands. Record failures or unavailable checks. Start cross-repo work at the root with `/orca-planner`.
