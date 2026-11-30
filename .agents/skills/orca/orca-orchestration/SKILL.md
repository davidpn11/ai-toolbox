---
name: orca-orchestration
description: "Coordinate Orca workers with frontier model tiering when the user wants supervised work and results returned."
---

# Orca orchestration

Keep decisions, integration and final review with the coordinator. For each bounded task choose the cheapest suitable role and tier from `delegation`. Use a brief with scope, acceptance criteria and required evidence. Record the intended tier. Report the actual model only when the launch confirms it.

Load Orca’s bundled `orca-cli` and `orchestration` guides for the running version. Dispatch supervised work with the worker protocol. Use the current workspace for compatible tasks and a child in the specified repo for isolated edits. A folder Workspace supplies parentage; select the target Git repo separately. Follow the guide’s model selection rules and any explicit user choice.

Start independent tasks together. Retain the task and dispatch IDs. Follow receipt instructions and Orca wake events for questions, escalation and completion. On a partial launch, inspect its receipt and use the bundled recovery guide before retrying. Review the returned evidence against the brief, then report outcomes, blockers and the tiers used.
