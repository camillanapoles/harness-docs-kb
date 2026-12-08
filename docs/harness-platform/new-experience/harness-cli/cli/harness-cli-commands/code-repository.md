---
title: "code-repository"
path: /harness-platform/new-experience/harness-cli/cli/harness-cli-commands/code-repository.md
depth: 5
in_degree: 6
out_degree: 6
images_b64: 0
---
## What you will learn in this topicDirect link to heading(what-you-will-learn-in-this-topic)

By the end of this page, you will know how to:
- List, create, update, and delete repositories.
- Open, update, merge, and close pull requests from the terminal.
- List the pull requests you authored and the pull requests that await your review across every repository in scope.
- Submit review decisions and manage reviewers and codeowners.
- Retrieve Harness Code AI review insights, such as risk summaries, suggested reviewers, and suggested labels.
- View pull request activity, manage comments, and inspect status checks.
- Create and manage branches and tags.
- Inspect commit history and individual commit details.
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Harness CLI installed and authenticated:** Go to [Install and upgrade](../../../../../harness-platform/new-experience/harness-cli/cli/overview.md) and [Authenticate](../../../../../harness-platform/new-experience/harness-cli/cli/authenticate-the-harness-cli.md) for setup steps.
- **Project scope configured:** Code Repository resources require `--org` and `--project`. Set them in your profile or pass them on each command.

### Resource identifiersDirect link to heading(resource-identifiers)

Repositories are top-level resources. Pull requests, branches, commits, and tags live inside a repository, so they use compound identifiers that combine the repository with the child resource:
- `**<repo>/<pr_number>**`**:** A pull request in a repository.
- `**<repo>/<branch>**`**:** A branch in a repository.
- `**<repo>/<sha>**`**:** A commit in a repository.
- `**<repo>/<pr_number>/<reviewer_id>**`**:** A reviewer on a pull request.
- `**<repo>/<pr_number>/<comment_id>**`**:** A comment on a pull request.

Leave the slash in a compound identifier unencoded. Go to [Global flags and output](../../../../../harness-platform/new-experience/harness-cli/cli/global-flags-and-output-formats.md) for the `--set`, `--del`, `-f`, `--format`, paging, and scope conventions that apply to every command on this page.
* * *

### RepositoriesDirect link to heading(repositories)

A repository stores your source code and tracks changes through git. Each repository belongs to a project and has a default branch, description, and access settings. Use repository commands to create new projects, update configurations, or remove archived code.

#### List repositoriesDirect link to heading(list-repositories)

View all repositories in your project to browse available codebases. Repository is a multi-level noun, so it also supports account and organization scope.

#### Get repository detailsDirect link to heading(get-repository-details)

Retrieve the full metadata for a repository, including its default branch, size, clone URLs, and creation date.

#### Create a repositoryDirect link to heading(create-a-repository)

Create a new empty repository. Only `identifier` is required. The `default_branch`, `description`, and `is_public` fields are optional.

#### Update a repositoryDirect link to heading(update-a-repository)

Modify the `description`, `default_branch`, or `is_public` setting on an existing repository.

#### Delete a repositoryDirect link to heading(delete-a-repository)

Remove a repository and all its contents, branches, and history. This action is irreversible.
* * *

### Pull requestsDirect link to heading(pull-requests)

A pull request proposes changes from one branch to another for code review. Pull requests track the discussion, review decisions, and merge status of a set of commits. Use the CLI to manage the entire pull request lifecycle from creation through merge.

#### List pull requestsDirect link to heading(list-pull-requests)

View pull requests in a repository. Pass the repository identifier as a positional argument.

#### List your own pull requestsDirect link to heading(list-your-own-pull-requests)

List the pull requests you authored across every repository in scope. This command does not take a repository identifier.

#### List pull requests awaiting your reviewDirect link to heading(list-pull-requests-awaiting-your-review)

List the pull requests that await your review across every repository in scope.

#### Get pull request detailsDirect link to heading(get-pull-request-details)

Retrieve the full metadata for a pull request using the `<repo_id>/<pr_number>` format. The default output is rich text produced by the workflow formatter.

#### Create a pull requestDirect link to heading(create-a-pull-request)

Open a new pull request from a source branch to a target branch. Pass the repository as a positional argument. To supply the description body from a file, use `-f`.

#### Update a pull requestDirect link to heading(update-a-pull-request)

Modify the title, description, draft state, or other editable fields on an existing pull request.

#### Merge a pull requestDirect link to heading(merge-a-pull-request)

Merge an approved pull request into its target branch. Use `--method` to select the merge strategy, `--delete-branch` to remove the source branch after the merge, and `--dry-run` to validate the merge without applying it.

#### Close a pull requestDirect link to heading(close-a-pull-request)

Close a pull request without merging its changes. Use this to abandon proposals that are no longer relevant.
* * *

### Reviews, reviewers, and codeownersDirect link to heading(reviews-reviewers-and-codeowners)

A review records a decision on a pull request. Reviewers are the principals asked to review the changes, and codeowners are the reviewers that repository ownership rules assign automatically based on the files a pull request touches.

#### Submit a review decisionDirect link to heading(submit-a-review-decision)

Approve a pull request or request changes on it.

#### List Code principalsDirect link to heading(list-code-principals)

List the Code principals, such as users and service accounts, that are available in scope. Use this to look up the identifier of a reviewer before you add them.

#### List reviewersDirect link to heading(list-reviewers)

View the reviewers on a pull request, along with each reviewer's decision, type, and the principal who added them.

#### Add a reviewerDirect link to heading(add-a-reviewer)

Add a reviewer to a pull request. The CLI resolves the value you pass to `--reviewer` automatically, so you can use an email address, a UID, or an identifier.

#### Remove a reviewerDirect link to heading(remove-a-reviewer)

Remove a reviewer from a pull request using the `<repo_id>/<pr_number>/<reviewer_id>` format.

#### List codeownersDirect link to heading(list-codeowners)

View the codeowners evaluated on a pull request, including the matched pattern, the owner, and the review decision.
* * *

### AI review insightsDirect link to heading(ai-review-insights)

Harness Code AI review analyzes a pull request and produces review guidance: a risk summary, risk-bucketed file groups, suggested reviewers, suggested labels, and success-criteria results. Use these commands to pull that guidance into the terminal or into a script.

#### Get the risk summary insightDirect link to heading(get-the-risk-summary-insight)

Retrieve the risk summary insight for a pull request.

#### Get risk-bucketed review groupsDirect link to heading(get-risk-bucketed-review-groups)

Retrieve the risk-bucketed file groups for review. The default output is formatted for terminal display.

#### List suggested reviewersDirect link to heading(list-suggested-reviewers)

List the reviewers that AI review suggests for a pull request.

#### List suggested labelsDirect link to heading(list-suggested-labels)

List the labels that AI review suggests for a pull request.

#### List success-criteria resultsDirect link to heading(list-success-criteria-results)

List the AI review success-criteria results for a pull request.
* * *

### Pull request activity, comments, and checksDirect link to heading(pull-request-activity-comments-and-checks)

Pull request activity is the complete log of events on a pull request: comments, review decisions, status changes, and commit updates. Comments carry the review discussion, and checks report the status results that pipelines and other integrations publish.

#### List pull request activityDirect link to heading(list-pull-request-activity)

View the activity timeline for a pull request. Filter the timeline with `--kind` and `--type`.

#### List commentsDirect link to heading(list-comments)

View the comments on a pull request.

#### Post a commentDirect link to heading(post-a-comment)

Post a comment on a pull request. Supply the comment body with `-f <file>` or on stdin. To reply within an existing thread, pass the parent comment identifier to `--reply-to`.

#### Update a commentDirect link to heading(update-a-comment)

Edit the text of an existing comment using the `<repo_id>/<pr_number>/<comment_id>` format.

#### Delete a commentDirect link to heading(delete-a-comment)

Remove a comment from a pull request.

#### List pull request checksDirect link to heading(list-pull-request-checks)

View the status checks on a pull request. When a check reports them, the output includes the pipeline identifier, the execution identifier, and the stage.

#### List commit checksDirect link to heading(list-commit-checks)

View the status checks on a specific commit SHA.

#### Get check run logsDirect link to heading(get-check-run-logs)

Fetch the log output for a specific check run on a pull request.
* * *

### Repository labelsDirect link to heading(repository-labels)

Repository labels are reusable tags that can be applied to pull requests. Manage them at the repository level and apply them to individual pull requests with `pr_label`.

#### List repository labelsDirect link to heading(list-repository-labels)

#### Create a repository labelDirect link to heading(create-a-repository-label)

#### Update a repository labelDirect link to heading(update-a-repository-label)

#### Delete a repository labelDirect link to heading(delete-a-repository-label)

#### List labels on a pull requestDirect link to heading(list-labels-on-a-pull-request)
* * *

### Repository settingsDirect link to heading(repository-settings)

#### AI Code Review settingsDirect link to heading(ai-code-review-settings)

Configure and inspect the AI Code Review settings for a repository. Use `-f` to supply a YAML body when creating or updating.

#### General settingsDirect link to heading(general-settings)

Fetch the general settings for a repository.
* * *

### BranchesDirect link to heading(branches)

A branch is a named pointer to a commit in a repository. Branches let multiple developers work on different features simultaneously without interfering with each other. Use branch commands to create feature branches, inspect branch state, or clean up merged branches.

#### List branchesDirect link to heading(list-branches)

View all branches in a repository to see active development work. Pass the repository as a positional argument.

#### Get branch detailsDirect link to heading(get-branch-details)

Retrieve metadata for a specific branch using the `<repo_id>/<branch_name>` format.

#### Create a branchDirect link to heading(create-a-branch)

Create a new branch from a specified target commit or branch. Pass the repository as a positional argument.

#### Delete a branchDirect link to heading(delete-a-branch)

Remove a branch that has been merged or is no longer needed.
* * *

### CommitsDirect link to heading(commits)

A commit is an immutable snapshot of repository contents at a point in time. Each commit records who made the change, when, and why \(through the commit message\). Use commit commands to browse history and inspect individual changes for debugging or auditing.

#### List recent commitsDirect link to heading(list-recent-commits)

View the commit history for a repository. Pass the repository as a positional argument. Use `--branch` to list commits on a specific ref and `--path` to list commits that touch a specific file.

#### List commits in a pull requestDirect link to heading(list-commits-in-a-pull-request)

View only the commits that a pull request contains.

#### Get commit detailsDirect link to heading(get-commit-details)

Retrieve the full metadata for a specific commit using the `<repo_id>/<sha>` format.
* * *

### TagsDirect link to heading(tags)

A tag marks a specific commit with a human-readable name, typically used to identify release versions. Unlike branches, tags do not move forward with new commits. Use tags to create stable release markers that you can reference in deployments and changelogs.

#### List tagsDirect link to heading(list-tags)

View all tags in a repository to see the release history. Pass the repository as a positional argument.

#### Create a tagDirect link to heading(create-a-tag)

Create a new tag pointing to a specific commit. Pass the repository as a positional argument.

#### Delete a tagDirect link to heading(delete-a-tag)

Remove a tag that was created in error or is no longer relevant. The underlying commit remains unchanged.
* * *

### TroubleshootingDirect link to heading(troubleshooting)
- If a command fails with a scope error, confirm you set `--org` and `--project` in your profile or passed them on the command, since Code Repository resources require project scope.
- If a compound identifier like `<repo>/<pr_number>` is not recognized, make sure the slash is left unencoded in the command.
- If AI review insights return empty results, confirm that AI Code Review is enabled for the repository in its repository settings.

### Related articlesDirect link to heading(related-articles)

Go to the following topics for related CLI and Code Repository guidance:
- : Install, authenticate, and run a guided review and merge workflow.
- [Continuous Delivery](../../../../../harness-platform/new-experience/harness-cli/cli/harness-cli-commands/continuous-delivery.md): Manage pipelines and deployment resources.
- [Platform](../../../../../harness-platform/new-experience/harness-cli/cli/harness-cli-commands/platform.md): Manage account resources, connectors, and secrets.

| [Previous Infrastructure as Code Management](../../../../../harness-platform/new-experience/harness-cli/cli/harness-cli-commands/infrastructure-as-code-management.md) | [Next GitOps](../../../../../harness-platform/new-experience/harness-cli/cli/harness-cli-commands/gitops.md) |

Last updated 7 days ago

Was this helpful?
```bash
harness list repository
harness list repository --all --format json
harness list repository --search "<repository_name>"
harness list repository --columns "name,id,defaultBranch"
harness list repository --level account
```
```bash
harness get repository <repository_id>
harness get repository <repository_id> --format json
```
```bash
harness create repository \

 --set identifier=<repository_id> \

 --set default_branch=main \

 --set description="<description>" \

 --set is_public=true
```
```bash
harness update repository <repository_id> --set description="<description>"
harness update repository <repository_id> --set default_branch=<branch_name>
harness update repository <repository_id> --set is_public=false
```
```
harness delete repository <repository_id>
```
```bash
harness list pr <repository_id>
harness list pr <repository_id> --state open
harness list pr <repository_id> --author <email|uid|id>
harness list pr <repository_id> --search "<search_term>"
harness list pr <repository_id> --created-after <date>
harness list pr <repository_id> --sort <field> --order <asc|desc>
harness list pr <repository_id> --all --format json
```
```bash
harness list pr:mine
harness list pr:mine --state open
harness list pr:mine --created-after <date> --created-before <date>
```
```bash
harness list pr:review_pending
harness list pr:review_pending --state open
harness list pr:review_pending --created-after <date> --created-before <date>
```
```bash
harness get pr <repository_id>/<pr_number>
harness get pr <repository_id>/<pr_number> --format json
```
```bash
harness create pr <repository_id> \

 --set title="<pr_title>" \

 --set source_branch=<source_branch> \

 --set target_branch=<target_branch> \

 -f desc.md
```
```bash
harness update pr <repository_id>/<pr_number> --set title="<updated_title>"
harness update pr <repository_id>/<pr_number> --set description="<updated_description>"
harness update pr <repository_id>/<pr_number> --set is_draft=false
```
```bash
harness execute pr:merge <repository_id>/<pr_number>
harness execute pr:merge <repository_id>/<pr_number> --method merge|squash|rebase|fast-forward
harness execute pr:merge <repository_id>/<pr_number> --method squash --delete-branch
harness execute pr:merge <repository_id>/<pr_number> --dry-run
```
```
harness execute pr:close <repository_id>/<pr_number>
```
```bash
harness execute pr:review <repository_id>/<pr_number> --decision approve
harness execute pr:review <repository_id>/<pr_number> --decision changereq
```
```bash
harness list code_principal
harness list code_principal --search "<search_term>"
```
```bash
harness list pr_reviewer <repository_id>/<pr_number>
harness list pr_reviewer <repository_id>/<pr_number> --format json
```
```bash
harness create pr_reviewer <repository_id>/<pr_number> --reviewer <email|uid|id>
```
```
harness delete pr_reviewer <repository_id>/<pr_number>/<reviewer_id>
```
```bash
harness list pr_codeowner <repository_id>/<pr_number>
harness list pr_codeowner <repository_id>/<pr_number> --format json
```
```bash
harness get pr:insight <repository_id>/<pr_number>
harness get pr:insight <repository_id>/<pr_number> --format json
```
```bash
harness get pr:review_group <repository_id>/<pr_number>
harness get pr:review_group <repository_id>/<pr_number> --format json
```
```
harness list pr_suggested_reviewer <repository_id>/<pr_number>
```
```
harness list pr_suggested_label <repository_id>/<pr_number>
```
```
harness list pr_success_criterion <repository_id>/<pr_number>
```
```bash
harness list pr_activity <repository_id>/<pr_number>
harness list pr_activity <repository_id>/<pr_number> --kind <kind> --type <type>
harness list pr_activity <repository_id>/<pr_number> --format json
```
```bash
harness list pr_comment <repository_id>/<pr_number>
harness list pr_comment <repository_id>/<pr_number> --format json
```
```bash
harness create pr_comment <repository_id>/<pr_number> -f comment.md
echo "<comment_text>" | harness create pr_comment <repository_id>/<pr_number> -f -
harness create pr_comment <repository_id>/<pr_number> -f reply.md --reply-to <comment_id>
```
```bash
harness update pr_comment <repository_id>/<pr_number>/<comment_id> --text "<updated_text>"
```
```
harness delete pr_comment <repository_id>/<pr_number>/<comment_id>
```
```bash
harness list pr_check <repository_id>/<pr_number>
harness list pr_check <repository_id>/<pr_number> --format json
```
```bash
harness list commit_check <repository_id>/<commit_sha>
harness list commit_check <repository_id>/<commit_sha> --search "<search_term>"
```
```bash
harness get pr_check:log <repository_id>/<pr_number>/<check_id>
harness get pr_check:log <repository_id>/<pr_number>/<check_id> --format json
```
```bash
harness list repo_label <repository_id>
harness list repo_label <repository_id> --format json
```
```bash
harness create repo_label <repository_id> \

 --set name=<label_name> \

 --set color=<hex_color>
```
```bash
harness update repo_label <repository_id>/<label_id> --set name=<new_name>
```
```
harness delete repo_label <repository_id>/<label_id>
```
```
harness list pr_label <repository_id>/<pr_number>
```
```bash
harness get repo_settings:aicr <repository_id>
harness create repo_settings:aicr <repository_id> -f aicr-settings.yaml
harness update repo_settings:aicr <repository_id> --set enabled=true
```
```bash
harness get repo_settings:general <repository_id>
harness get repo_settings:general <repository_id> --format json
```
```bash
harness list branch <repository_id>
harness list branch <repository_id> --search "<search_term>"
harness list branch <repository_id> --all --format json
```
```bash
harness get branch <repository_id>/<branch_name>
harness get branch <repository_id>/<branch_name> --format json
```
```bash
harness create branch <repository_id> \

 --set name=<branch_name> \

 --set target=<target_branch_or_sha>
```
```
harness delete branch <repository_id>/<branch_name>
```
```bash
harness list commit <repository_id>
harness list commit <repository_id> --branch <ref>
harness list commit <repository_id> --path <file_path>
harness list commit <repository_id> --limit 20 --format json
```
```bash
harness list pr_commit <repository_id>/<pr_number>
harness list pr_commit <repository_id>/<pr_number> --format json
```
```bash
harness get commit <repository_id>/<commit_sha>
harness get commit <repository_id>/<commit_sha> --format json
```
```bash
harness list tag <repository_id>
harness list tag <repository_id> --search "<search_term>"
harness list tag <repository_id> --format json
```
```bash
harness create tag <repository_id> \

 --set name=<tag_name> \

 --set target=<commit_sha>
```
```
harness delete tag <repository_id>/<tag_name>
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Use the Harness CLI to manage the Code Repository module, including repositories, pull requests, reviewers, AI review insights, branches, commits, tags, comments, and checks.

Harness Code Repository provides built-in git hosting within the Harness platform. The CLI gives you full access to repository management, pull request workflows, code review, branch operations, and commit history without switching to a browser or external git host. Use these commands to automate code review workflows, manage branches at scale, and integrate repository operations into scripts and pipelines.

This page covers all Code Repository resources and actions available in the CLI.