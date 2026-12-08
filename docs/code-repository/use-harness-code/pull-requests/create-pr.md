---
title: "create-pr"
path: /code-repository/use-harness-code/pull-requests/create-pr.md
depth: 3
in_degree: 6
out_degree: 3
images_b64: 0
---
### Create a pull requestDirect link to heading(create-a-pull-request)
1. In your repository, go to **Pull Requests** and select **New Pull Request**.
2. Select the *base branch* and the *compare branch*, which is the branch that you want to merge into the base branch.
3. Add the **Title** and **Description**.
4. If this PR is ready for review, select **Create pull request**.
To save a PR as a draft, select the dropdown next to **Create pull request**, and then select **Create draft pull request**.
5. [Request reviews](../../../code-repository/use-harness-code/pull-requests/review-pr.md) and then [merge the PR](../../../code-repository/use-harness-code/pull-requests/merge-pr.md).

You can also create PRs by and when .

To create a PR from a , use the repository selector in the compare view to choose between the fork and upstream repository.

#### Compare & Pull Request BannerDirect link to heading(compare-and-pull-request-banner)

When a commit is pushed to a branch without an existing pull request, Harness Code Repository displays a banner at the top of the repository page, allowing the user to quickly create a PR from that branch.

**BANNER VISIBILITY**

The banner appears for **2 hours** after changes are pushed to a branch. Once this time window passes, the banner no longer displays on page load.

Only the **three most recently updated branches** are eligible to show the banner.

### AI PR SummaryDirect link to heading(ai-pr-summary)

Harness AI can automatically generate intelligent summaries for your pull requests based on the code changes and diff. This feature helps streamline code reviews by providing context-aware descriptions of what changed and why.

#### PrerequisitesDirect link to heading(prerequisites)

To use AI PR Summary, Harness AI must be enabled in your account settings:
1. Navigate to **Account Settings** in your Harness account
2. Go to the **Harness AI** section
3. Enable **Harness AI** by toggling the switch to **ON**

#### Generate an AI summaryDirect link to heading(generate-an-ai-summary)

When creating or editing a pull request:
1. Open your pull request in Harness Code Repository
2. In the PR description area, click the **AI Summary** button
3. Harness AI will analyze the PR diff and generate an intelligent summary describing:
  - What changes were made
  - The purpose and impact of the changes
  - Key modifications across files

The AI-generated summary provides a concise overview that helps reviewers quickly understand the scope and intent of your changes, making the code review process more efficient.

AI PR Summary requires Harness AI to be enabled in your account settings and may take a few moments to generate based on the size of your PR diff.

### Close a pull requestDirect link to heading(close-a-pull-request)

If you decide a pull request is invalid or not ready for review, you can close it.
1. In your repository, go to **Pull Requests**, and select the PR you want to close.
2. Select **More options** \(⋮\) next to **Squash and merge**.
3. Select **Close pull request**.

To reopen the PR, select **Open for review**.

| [Previous Pull Requests](../../../code-repository/use-harness-code/pull-requests.md) | [Next Review PRs](../../../code-repository/use-harness-code/pull-requests/review-pr.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Pull requests \(PRs\) foster collaboration within your team, ensuring code changes go through required reviews, approvals, and checks before being merged to the base branch.