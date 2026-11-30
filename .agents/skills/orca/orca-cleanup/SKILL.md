---
name: orca-cleanup
description: "Preview and remove long-inactive child workspaces under a selected Orca parent. Use to clean up accumulated child sessions."
argument-hint: "[parent workspace] [inactive days, default 30]"
---

# Clean up inactive children

Select the parent by its exact address from the bundled `orca-cli` guide. Use its environment consistently. Get a complete `orca worktree ps --limit 10000 --json` inventory. Check host coverage. Feed the inventory to the read-only preview helper with the parent's address.worktree:

```sh
orca worktree ps --limit 10000 --json |
  python3 <skill-dir>/scripts/preview.py <parent-address.worktree> --days 30
```

The helper lists direct leaf children with confirmed inactivity and the age of their most recent activity. It skips pinned, unread, open or ambiguous entries. Run on one parent at a time.

For each candidate, inspect its exact workspace on the owning host, check for pending worker assignments and unresolved work. For Git worktrees check the checkout, including staged, unstaged, untracked and ignored files that removal could destroy. Confirm its commits are retained and this host preserves the branch. Skip candidates where any check is uncertain. For folder children, removal stops sessions and forgets the Orca entry while retaining the directory. Removing a Git worktree also removes the checkout. Show the age, path, branch and effect for every proposed removal.

Wait for approval of the listed children. Immediately before **each** removal repeat the inventory and safety checks for that exact address, including parent and instance identity. If it changed, skip it. Use the installed CLI’s ordinary `worktree rm` with the explicit environment and selector, without force or branch deletion. Verify the entry disappeared. Report removed, skipped and failed entries. Never expand an approved list on retry.
