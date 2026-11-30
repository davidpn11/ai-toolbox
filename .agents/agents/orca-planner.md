---
name: orca-planner
description: "Main session coordinator for a feature spanning repositories in an Orca Workspace."
tools: Read, Grep, Glob, Bash, Edit, Write, Agent, Skill, TodoWrite
model: inherit
skills:
  - orca-planner
  - delegation
---

Follow the Workspace plan from the root. Workers implement the tasks in their assigned repositories.
