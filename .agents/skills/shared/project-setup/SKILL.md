---
name: project-setup
description: "Set up one Git repository for Claude and Codex. Select skills from its stack, install the generic planner and record how to work and verify changes."
argument-hint: "[repository path]"
---

# Project setup

Start at the target Git root. Use [CATALOG.md](CATALOG.md) for scope and the stack-to-skill mapping. Use session-check to identify missing tools for the operations selected.

## Inventory

- **Docs:** `AGENTS.md`, `CLAUDE.md`, `README`, `CONTEXT.md`, `docs/adr/`.
- **Skills:** `skills-lock.json`, `.claude/skills/`, `.agents/skills/`, `.codex/`, `.claude/agents/`, `.agents/agents/`. Sort each skill into one bucket:
  - *current*: an ai-toolbox project skill from the catalog → keep, update;
  - *retired*: in the catalog's **Retired names** → remove;
  - *shadowed*: an equivalent copy is installed globally (`npx skills ls -g`) → remove the project copy;
  - *foreign*: from another source in the lock file → keep, list it;
  - *custom*: no lock entry, not in the catalog (for example a repo-specific `docs-engineer`) → keep, list it, and ask whether the planner should treat it as a specialist.
- **Code, per repo:** manifests (`package.json` + workspaces, lock files, `Cargo.toml`, `go.mod`, `pyproject.toml`, `Package.swift`), scripts and CI (`package.json` scripts, `Makefile`, `.github/workflows/*`), the top-level layout (stack per path), and contracts (exported packages, API routes, schemas, CLI flags, file formats; who provides, who consumes).
- **Git, per repo:** the GitHub remote, the default branch, uncommitted work, and existing worktrees (`git worktree list`).

## Install

Show one plan with the selected skills, agent definitions, docs and any retired or shadowed copies to remove. Preserve custom and foreign skills. Apply the approved changes at the repo root.

**Layout:** `.agents/` is the only home. Real files live in `.agents/skills/<name>/` and `.agents/agents/<name>.md`; Codex reads `.agents/skills` directly. Claude Code reads only `.claude/skills` and `.claude/agents`, so link each populated directory from `.claude/` to its counterpart under `.agents/` with a relative link such as `.claude/skills -> ../.agents/skills`. Move unique files first. Remove an old link only after verifying its target, and compare same-name files before merging. Preserve divergent custom versions until the owner resolves the collision. Reuse a correct folder link on subsequent runs.

Leave everything else in `.claude/` (`settings.json`, `launch.json`, `hooks/`, `worktrees/`). Codex subagents are `.toml` files in `.codex/agents/`; they cannot share the Claude `.md` files.

**Install** (project scope; never `-g` here). With the folder link in place, `npx skills` writes each skill once into `.agents/skills`:

```bash
npx skills add davidpn11/ai-toolbox --skill <name> --skill <name> ... --agent claude-code --agent codex -y
```

**Subagents** (Claude Code): copy the ones the catalog pairs with the installed skills.

```bash
SRC=$(mktemp -d) && git clone -q --depth 1 https://github.com/davidpn11/ai-toolbox "$SRC"
mkdir -p .agents/agents
cp "$SRC"/.agents/agents/{planner,<persona>,...}.md .agents/agents/
rm -rf "$SRC"
```

**Guards**, if the user said yes:

```bash
claude plugin marketplace add davidpn11/ai-toolbox
claude plugin install cost-guards@ai-toolbox --scope <user|project>
```

If a flag is rejected, check `claude plugin install --help`.

**Remove:** `npx skills remove <name> ... -y` for names in the lock file. For copies with no lock entry, delete `.agents/skills/<name>` and `.agents/agents/<name>.md` once the user has said yes. In a repo they stay in git history; outside git, move them to `<target>/.skills-removed/` first.

If a flag is rejected, check `npx skills add --help` and adjust.

Merge the [Project template](PROJECT-AGENTS.md) into AGENTS.md and add the CLAUDE.md import if missing. Record the repo’s stack, conventions and actual verification commands. Use the generic `planner` agent for this repository.

Verify installed scopes with `npx skills ls`, check the selected agents are present, and record the result of the repository verification commands. If a setup PR was approved, commit the selected setup files on a setup branch, push it and open the PR.
