---
title: "scm-review-collaboration-report"
path: /engineering-insights-classic/use-software-engineering-insights/sei-administration/sei-calculations/scm/scm-reports-calculation/scm-review-collaboration-report.md
depth: 6
in_degree: 2
out_degree: 2
images_b64: 0
---
#### Assigned Peer ApprovedDirect link to heading(assigned-peer-approved)

The count of pull requests \(PRs\) that have been approved by a peer who was assigned to review the Pull Request.

#### UnapprovedDirect link to heading(unapproved)

The count of Pull Requests that have been closed without any peer approval.

#### Unassigned Peer ApprovedDirect link to heading(unassigned-peer-approved)

The count of Pull Requests that have been approved by a peer who was not explicitly assigned to review the PR.

Note that when a Pull Request is created, and if the repository maintainers are automatically added as reviewers, SEI categorizes such type of Pull Request as **Unassigned Peer Approved**.

#### Self ApprovedDirect link to heading(self-approved)

The count of Pull Requests that have been approved by the creator of the PR.

#### Self Approved With ReviewDirect link to heading(self-approved-with-review)

The count of PRs that have been approved by the creator of the PR after some form of peer review.

The drill-down view shows data for each author based on the selected columns and collaboration state. The data is grouped by iterating over each record, and the color coding is based on the number of pull requests. This helps to visualize and understand the collaboration status of each author.

| [Previous SCM Coding Days report](../../../../../../engineering-insights-classic/use-software-engineering-insights/sei-administration/sei-calculations/scm/scm-reports-calculation/scm-coding-days-report.md) | [Next What's Supported](../../../../../../engineering-insights-classic/troubleshooting-and-resources/sei-supported-platforms.md) |

Last updated 6 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The report displays information about the **PR author** and the **Approver** details in each **Collaboration State**. The **Collaboration State** can be defined as the state in which the code is committed.