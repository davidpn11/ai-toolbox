import unittest

from preview import preview


class CleanupPreview(unittest.TestCase):
    def test_only_old_inactive_direct_leaf_is_listed(self):
        day = 86_400_000
        parent = {"environment": "local", "worktree": "parent"}
        child = dict(parent={"state": "known", "address": parent},
                     address={"environment": "local", "worktree": "child"},
                     status="inactive", sidebarStatus="inactive", terminalVerdict="none",
                     isActive=False, isPinned=False, isArchived=False, isMainWorktree=False,
                     unread=False, hasAttachedPty=False, liveTerminalCount=0,
                     unverifiableTerminalCount=0, agents=[], childWorktreeIds=[],
                     workspaceKind="git", lastActivityAt=day)
        rows = [{"address": parent}, child]
        for changed in ({"isPinned": True}, {"parent": {}}, {"childWorktreeIds": ["grandchild"]},
                        {"agents": ["working"]}, {"lastOutputAt": 30 * day}, {"lastActivityAt": None},
                        {"terminalVerdict": "unverifiable"}):
            rows.append(dict(child, **changed))
        snapshot = {"truncated": False, "worktrees": rows}
        candidates = preview(snapshot, "parent", 30, 31 * day)
        self.assertEqual([(r["address"], r["days"]) for r in candidates], [(child["address"], 30)])
        with self.assertRaises(ValueError):
            preview(dict(snapshot, truncated=True), "parent", 30, 31 * day)


if __name__ == "__main__":
    unittest.main()
