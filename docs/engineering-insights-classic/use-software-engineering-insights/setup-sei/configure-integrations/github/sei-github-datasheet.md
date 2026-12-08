---
title: "sei-github-datasheet"
path: /engineering-insights-classic/use-software-engineering-insights/setup-sei/configure-integrations/github/sei-github-datasheet.md
depth: 5
in_degree: 5
out_degree: 3
images_b64: 0
---
#### GitHub commitsDirect link to heading(github-commits)

Metadata
- sha
- url
- author
- committer
- message
- timestamp
- git\_author
- git\_committer
- stats
- files

#### GitHub issuesDirect link to heading(github-issues)
- id
- number
- title
- user
- labels
- state
- assignee
- locked
- active\_lock\_reason
- assignees
- comments
- created\_at
- updated\_at
- closed\_at
- author\_association
- body
- milestone
- events
- issue\_events

#### GitHub pull requestsDirect link to heading(github-pull-requests)
- id
- number
- state
- locked
- title
- user
- body
- created\_at
- updated\_at
- closed\_at
- merged\_at
- merge\_commit\_sha
- assignee
- assignees
- requested\_reviewers
- requested\_teams
- labels
- milestone
- head
- base
- author\_association
- reviews
- pr\_commits
- merge\_commit
- additions
- deletions
- change\_files
- commits
- patches

#### GitHub repositoriesDirect link to heading(github-repositories)
- name
- full\_name
- description
- owner
- master\_branch
- created\_at
- pushed\_at
- updated\_at
- size
- is\_private
- language
- languages
- events
- pull\_requests
- tags
- issues
- issue\_events
- id
- html\_url

#### GitHub tagsDirect link to heading(github-tags)
- name
- commit
- node\_id

#### GitHub usersDirect link to heading(github-users)
- type
- login
- orgVerifiedDomainEmails
- name
- email \(GitHub App\)

#### GitHub repository eventsDirect link to heading(github-repository-events)
- id
- type
- is\_public
- actor
- org
- created\_at
- commits

| [Previous GitHub Use Cases](../../../../../engineering-insights-classic/use-software-engineering-insights/setup-sei/configure-integrations/github/sei-github-recommendations.md) | [Next GitHub Enterprise Server](../../../../../engineering-insights-classic/use-software-engineering-insights/setup-sei/configure-integrations/github/enterprise-server.md) |

Last updated 6 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

**GITHUB COMMIT INGESTION UPDATE \(RESOLVED\)**

A GitHub Events API change temporarily impacted ingestion of non-PR commits in Harness SEI.

The issue has been resolved, and missing commits have been backfilled for all healthy, non-satellite integrations. Some integrations may require token updates before backfill can complete.

Go to [GitHub Commit Ingestion Update](../../../../../engineering-insights-classic/use-software-engineering-insights/setup-sei/configure-integrations/github/commit-ingestion.md) for more details.

Harness SEI uses Rest APIs to connect to GitHub. Using these API calls, SEI ingests metadata for GitHub commits, pull requests, issues, repositories, tags, and users. This metadata is used to generate engineering metrics and insights.