---
title: "prs-of-interest"
path: /code-repository/use-harness-code/pull-requests/prs-of-interest.md
depth: 3
in_degree: 2
out_degree: 5
images_b64: 0
---
### What you will learnDirect link to heading(what-you-will-learn)
- **Predefined queries:** The three built-in views and what each returns.
- **Scope:** How account, organization, and project scope change the result set.
- **Filters:** How to narrow the list by author, status, label, and review status.
* * *

### Before you beginDirect link to heading(before-you-begin)
- **Feature flag:** The PR Dashboard is behind the feature flag `CODE_SPACE_PULLREQ`. Contact [Harness Support](mailto:support@harness.io) to enable it on your account.
- **Repository permissions:** You see only the pull requests in repositories you can access. Go to the to review the permission list.
* * *

### Predefined queriesDirect link to heading(predefined-queries)

The dashboard includes three predefined queries:
- **All:** Every pull request in the selected scope.
- **Created:** Pull requests created by the signed-in user.
- **Review Requested:** Pull requests where the signed-in user has been requested as a reviewer.
* * *

### Key capabilitiesDirect link to heading(key-capabilities)

The dashboard gives a complete view of pull requests across the selected scope, whether that is account, organization, or project, and regardless of author. Teams can therefore track all ongoing work rather than only the pull requests tied to the current user.

You can filter the list by:
- **Author:** Narrow to the users who opened the pull requests.
- **Status:** Narrow by pull request status, such as open or closed.
- **Labels:** Narrow by labels such as `bug`, `feature`, or `needs-review`. Go to [Labels](../../../code-repository/use-harness-code/collaborate-and-develop/labels.md) to create them.
- **Your Reviews:** For pull requests assigned to you, narrow further by review status: `Pending`, `Approved`, or `Changes Requested`.

*Switch between the All, Created, and Review Requested queries, then narrow the result set with filters.*
* * *

### Related conceptsDirect link to heading(related-concepts)

You can now find the pull requests that need your attention across every repository you can reach.
- [Labels](../../../code-repository/use-harness-code/collaborate-and-develop/labels.md): Create the labels the dashboard filters on.
- [Review pull requests](../../../code-repository/use-harness-code/pull-requests/review-pr.md): Act on the pull requests assigned to you.
- [Create a pull request](../../../code-repository/use-harness-code/pull-requests/create-pr.md): Open a pull request that appears under Created.

| [Previous Revert PRs](../../../code-repository/use-harness-code/pull-requests/revert-pr.md) | [Next Change Target Branch](../../../code-repository/use-harness-code/pull-requests/change-target-branch.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The PR Dashboard is a user-centric pull request page available at account, organization, and project scope. It shows the pull requests relevant to the signed-in user, and it can widen to every pull request in the selected scope regardless of author.

The dashboard suits leads, reviewers, and teams working across several projects or repositories who need visibility into all in-flight changes rather than only their own.