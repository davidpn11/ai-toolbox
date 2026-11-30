---
name: orca-planner
description: "Plan, resume and coordinate work across repositories from an Orca Workspace root."
---

# Orca planner

Run as the main session at the Workspace root. Read AGENTS.md for the repo paths, Orca IDs, verification commands and contracts. Load the `orca-orchestration` skill for worker placement and supervision.

Use the common roster, slicing rules and approval flow in the `doc-templates` skill (PLAN-GUIDE.md and PLAN.md). Read the approved spec in docs/features/<slug>/ or plan directly from a clear request. Resume an existing plan from its task statuses. Present a pending plan for approval before dispatch.

Each task names one repo from the Workspace inventory and a runtime. Split changes across repos at their contracts. Schedule the provider before its consumers. Keep feature documents and worker briefs at the Workspace root.

Execute using [RUN-WORKSPACE.md](RUN-WORKSPACE.md).
