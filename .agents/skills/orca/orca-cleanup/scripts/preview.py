"""List inactive direct children from an Orca worktree ps JSON snapshot."""
import argparse
import json
import sys
import time


def preview(result, selector, days, now):
    if days <= 0 or result.get("truncated") is not False:
        raise ValueError("Use a positive day count and a complete inventory")
    rows = result["worktrees"]
    parents = [r for r in rows if (r.get("address") or {}).get("worktree") == selector]
    if len(parents) != 1:
        raise ValueError("Select one parent by its exact address.worktree")
    parent = parents[0]["address"]
    candidates = []
    for row in rows:
        lineage = row.get("parent") or {}
        source = lineage.get("address") or {}
        if (lineage.get("state") != "known" or source.get("environment") != parent["environment"]
                or source.get("worktree") != selector):
            continue
        if (row.get("status") != "inactive" or row.get("sidebarStatus") != "inactive"
                or row.get("terminalVerdict") != "none"):
            continue
        if any(row.get(k) is not False for k in (
            "isActive", "isPinned", "isMainWorktree", "isArchived", "unread",
            "hasAttachedPty",
        )):
            continue
        if (row.get("childWorktreeIds") != [] or row.get("agents") != []
                or row.get("liveTerminalCount") != 0 or row.get("unverifiableTerminalCount") != 0):
            continue
        activity = row.get("lastActivityAt")
        output = row.get("lastOutputAt")
        if type(activity) is not int or activity <= 0 or (output is not None and type(output) is not int):
            continue
        age = (now - max(activity, output or 0)) // 86_400_000
        if age >= days and row.get("address") and row.get("workspaceKind") in ("git", "folder"):
            candidates.append({"days": age, "name": row.get("displayName"), "kind": row["workspaceKind"],
                               "address": row["address"], "branch": row.get("branch"), "path": row.get("path")})
    return candidates


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("parent")
    parser.add_argument("--days", type=int, default=30)
    args = parser.parse_args()
    try:
        candidates = preview(json.load(sys.stdin)["result"], args.parent, args.days, int(time.time() * 1000))
    except (ValueError, KeyError) as error:
        parser.exit(1, f"{error}\n")
    print(json.dumps(candidates, indent=2))
