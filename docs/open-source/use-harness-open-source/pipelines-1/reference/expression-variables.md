---
title: "expression-variables"
path: /open-source/use-harness-open-source/pipelines-1/reference/expression-variables.md
depth: 4
in_degree: 6
out_degree: 2
images_b64: 0
---
## build.actionDirect link to heading(build.action)

Provides the action that triggered the pipeline execution. Use this value to differentiate between the pull request being created, reopened, when a branch is created, etc.

**Action**

**Value**

Manual Run

`branch_created`

`branch_updated`

Pull Request Created

`pullreq_created`

Pull Request Updated

`pullreq_branch_updated`

Pull Request Reopened

`pullreq_reopened`

Pull Request Closed

`pullreq_closed`

`tag_created`

`tag_updated`

## build.afterDirect link to heading(build.after)

Provides the git commit sha after the patch is applied.

**Example value**

All

`bcdd4bf0245c82c060407b3b24b9b87301d15ac1`

## build.author\emailDirect link to heading(build.authoremail)

Provides the commit email address for the current running build. *Note this is a user-defined value and may be empty or inaccurate.*

`janedoe@example.com`

## build.author\loginDirect link to heading(build.authorlogin)

Provides the commit author username for the current running build.

## build.author\nameDirect link to heading(build.authorname)

Provides the commit author name for the current running build. *Note this is a user-defined value and may be empty or inaccurate.*

`Jane Doe`

## build.beforeDirect link to heading(build.before)

Provides the git commit sha before the patch is applied.

## build.branchDirect link to heading(build.branch)

Provides the target branch for the push or pull request.

**Example values**

`main`, `feature/develop`

## build.commitDirect link to heading(build.commit)

Provides the git commit sha for the current running build.

## build.eventDirect link to heading(build.event)

Provides the event that triggered the pipeline execution.

`manual`

Branch Created, Updated

`push`

Pull Request Created, Updated, Reopened

`pull_request`

Tag Created, Updated

`tag`

## build.linkDirect link to heading(build.link)

Provides a deep link the build results.

`https://gitness.company.com/example/hello-world/42`

## build.messageDirect link to heading(build.message)

Provides the commit message or pull request title for the current running build.

Commit message

Pull request title

## build.numberDirect link to heading(build.number)

Provides the build number for the current running build.

`42`

## build.refDirect link to heading(build.ref)

Provides the git reference for the current running build.

`refs/heads/main`, `refs/heads/feature/develop`

`refs/heads/feature/develop`

`refs/tags/v1.2.3`

## build.senderDirect link to heading(build.sender)

Provides the username for who initiated a manual build.

## build.sourceDirect link to heading(build.source)

Provides the source branch.

## build.targetDirect link to heading(build.target)

Provides the target branch.

`main`

## build.titleDirect link to heading(build.title)

| [Previous Reference](../../../../open-source/use-harness-open-source/pipelines-1/reference.md) | [Next Container](../../../../open-source/use-harness-open-source/pipelines-1/reference/container.md) |

Last updated 7 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Index of variables that can be referenced in pipelines with the expression syntax `${{ variable.name }}`.