---
title: "revert-pr"
path: /code-repository/use-harness-code/pull-requests/revert-pr.md
depth: 3
in_degree: 3
out_degree: 2
images_b64: 0
---
### Revert a pull requestDirect link to heading(revert-a-pull-request)

You can only revert **merged** pull requests.
1. In your repository, go to **Pull Requests**, and select the merged PR you want to revert.
2. Click **Revert**.

This action does the following:
- Creates a new branch with the format:
`revert-pullreq-{PR Number}`
- Navigates you to the **Create pull request** page, pre-filling the revert changes.

If a branch with the name `revert-pullreq-{PR Number}` already exists, Harness skips creating a new branch and takes you directly to the **Create pull request** page.

### Restore branchDirect link to heading(restore-branch)

If the branch of the original PR was deleted after merging, you can also choose **Restore Branch** to bring it back.

| [Previous Set Up Merge Queue](../../../code-repository/use-harness-code/pull-requests/merge-queue/set-up-merge-queue.md) | [Next PR Dashboard](../../../code-repository/use-harness-code/pull-requests/prs-of-interest.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Use the **Revert** button to quickly undo changes introduced by a merged pull request. Harness automatically creates a new branch and helps you open a revert PR with minimal steps.