---
title: "git-experience-overview"
path: /harness-ai/use-harness-platform/git-experience/git-experience-overview.md
depth: 3
in_degree: 17
out_degree: 18
images_b64: 0
---
### Before you beginDirect link to heading(before-you-begin)
- Make sure you have a Git repo with at least one branch.​
- Make sure you have a [Harness Git connector](../../../harness-ai/use-harness-platform/connectors/code-repositories/code-repositories-connectors-overview.md) with a Personal Access Token \(PAT\) for your Git account.​

### Supported Git providersDirect link to heading(supported-git-providers)

The following Git providers are supported for Harness Git Sync:​
- [Harness Code Repository](https://app.gitbook.com/s/oTP6ysjQCQlt5GlFHRfs/README)
- GitHub
- Bitbucket Cloud
- Bitbucket Server
- Azure Repos
- GitLab

Make sure `feature.file.editor` is not set to `false` in the `bitbucket.properties` file if you are using Bitbucket on-prem.

**NOTE**

Git Sync may be noticeably delayed if your delegate is in a cloud provider \(GCP, AWS, Azure, Physical Data Center\) rather than Harness Cloud because of encryption and decryption across two connections.

### Supported Harness entitiesDirect link to heading(supported-harness-entities)

You can save the following Harness resources in Git using Harness Git Experience:
<details>
<summary>Menu</summary>

- [Pipelines](../../../harness-ai/use-harness-platform/git-experience/manage-a-harness-pipeline-repo-using-git-experience.md)
- [Input sets](../../../harness-ai/use-harness-platform/git-experience/manage-input-sets-in-simplified-git-experience.md)
- [Templates](../../../harness-ai/use-harness-platform/templates/template.md)
- [Services](../../../harness-ai/use-harness-platform/git-experience/manage-services-using-git-experience.md)
- [Environments](../../../harness-ai/use-harness-platform/git-experience/manage-environments-infra-definitions.md)
- [Infrastructure Definitions](../../../harness-ai/use-harness-platform/git-experience/manage-environments-infra-definitions.md)
- [Overrides](../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/environments/service-overrides.md)
- [OPA policies](../../../harness-ai/use-harness-platform/governance/policy-as-code/configure-gitexperience-for-opa.md)
- [Monitored services](../../../harness-ai/use-harness-platform/git-experience/gitx-monitored-services.md), including monitored services created from templates
- [Internal Developer Portal catalog entities](../../../internal-developer-portal/use-idp/git-experience/gitx-journey.md)

</details>

Support of Git Experience for OPA policies is behind the FF `OPA_IMPORT_FROM_GIT`. Please contact [Harness Support](mailto:support@harness.io) to enable this feature.

Artifact Source templates are not supported with Git Experience.

### What is Harness Git Experience?Direct link to heading(what-is-harness-git-experience)

Harness Git Experience lets you choose a Git-First approach for managing Harness configurations as code, using Git as the source of truth.

You can do this by creating a resource with the **Remote** option and specifying the Git repo and branch where you want to save your configurations.

For example, you can create a pipeline by choosing the **Remote** option and save it in Git by providing the repo name and branch name along with the file path.



picture 0

Harness Git Experience lets you modify the configurations stored in Git through the Harness UI and save it back to Git.

You can save the modifications in the existing branch or a new branch through a PR.

### Harness Git Experience workflowDirect link to heading(harness-git-experience-workflow)
- When you create a Remote resource in Harness, the configurations are stored in Git.
- You can select the branch from which you want to run the pipeline.

You can also select the branch in the **Run Pipeline** settings.

Click to view full size image
- During pipeline execution, the configurations of the required resources and any referenced entities like input sets, are fetched from Git.
 - If the referenced entities exist in the same repo, they are fetched from the same branch that you have selected for pipeline execution.
 - If the referenced entities exist in a different repo, they are fetched from the default branch of the repo where the entities are stored.
- Harness resolves all the dependencies and then proceeds with the pipeline execution.

### Key featuresDirect link to heading(key-features)

Here are the key features of Harness Git Experience:

#### Multiple repo supportDirect link to heading(multiple-repo-support)

Your Harness resources and their configurations can exist in multiple repos. You can choose the repository where you wish to make the modifications before pushing each configuration. At pipeline execution, Harness pulls them all together to execute your pipeline as you designed it. This gives you the flexibility to manage your Git repositories in the way you want.

You can store your configurations in the following ways:
- Store configuration files along with the code repository.
- Store configuration files in a repository separate from the code.
- Store the prod configurations in one repo, and the non-prod ones in another repo, so that only the selected developers can access prod configs.
- Store the configuration files of different environments in different branches.
- Store the pipelines in one repository, and other configuration files in another.

**IMPORTANT**

To link input sets and pipelines from different repositories, enable `Allow different repo for Pipeline and InputSets` in the default settings. Go to [Default settings](../../../harness-ai/use-harness-platform/settings/default-settings.md) to enable this setting.

#### Repository listingDirect link to heading(repository-listing)

Currently this feature is behind feature flag `CDS_LIST_REPO_V2` . Contact [Harness Support](mailto:support@harness.io) to enable it.

For a certain connector, you can now search for repositories with support for infinite scroll. Simply enter any keyword to see related repositories listed. If you can't find the repository you're looking for, you can also add it manually.



If the repository actually exists it will fetch the branch name, if not it will throw an error.


1. Search in repository listing is not supported for Azure Repos.
2. GitHub connectors should be created at the "organization" level, linking each connector to a specific GitHub organization to access all repositories within that organization. Using a root GitHub connector with the URL “github.com” without any account or org name to access multiple organizations and their repositories is not supported and may cause issues. The V2 repository listing APIs do not support root GitHub connectors, and if such a connector is used, the API will automatically switch to the V1 flow to ensure repositories can still be listed, albeit without the enhancements of the V2 APIs.
3. For **GitLab** the search functionality will only work with the repository names, not the full path or subdirectory. Additionally, search will not work for cases like "subgroup/project". For Example: If the repo full directory path is: `test-group9482940/subgroup/folder1/subgroupextra/project2`, then the search will only work for the `project2` substring.

**Repository listing limits**

Repository listing returns one page of repositories per API call rather than the full list. As a result, a repository that falls outside the current page does not appear in the repository dropdown, even though the repository exists.

An account can contain thousands of repositories, and fetching every repository on each dropdown interaction adds latency and increases the load on your Git provider rate limits.

Repository search narrows that list, but search runs only on the V2 repository listing flow. If the repository dropdown does not filter as you enter text, one of the following applies:
- **The**`CDS_LIST_REPO_V2`**feature flag is not enabled.** Without the V2 flow, the dropdown does not filter as you enter text, so you scroll the paginated list instead. Contact [Harness Support](mailto:support@harness.io) to enable the flag.
- **The connector is a root GitHub connector.** V2 repository listing does not support root GitHub connectors that use the `github.com` URL without any account or org name. Harness falls back to the V1 flow, which lists repositories without the V2 search and infinite scroll enhancements. Create the connector at the organization level instead.
- **The connector is an Azure Repos connector.** Search in repository listing is not supported for Azure Repos.
- **The connector is a GitLab connector and you entered a path.** Search matches the repository name only, so a value such as `subgroup/project` returns no matches. Enter the repository name by itself.

To select a repository that the dropdown does not list, enter the full repository name manually. Harness resolves the repository directly, so the entity saves successfully once you provide the exact name.

#### Branch ListingDirect link to heading(branch-listing)

You can now search for branches in a given repository with support for infinite scroll while creating remote entities. Simply enter any keyword to see related branches listed. If you can't find the branch you're looking for, you can also add it manually.
1. Search in branch listing is not supported for GitHub Apps.
2. Search in branch listing is only available while you create remote entities.

**Branch listing limits**

Harness returns a maximum of **100 branches per branch listing API call**. A repository can contain thousands of branches, and fetching the full list on every dropdown interaction adds latency and increases the load on your Git provider rate limits. This limit is added to reduce the latency and load on your Git provider.

As a result, a branch that falls outside the returned set does not appear in the branch dropdown, even though the branch exists in the repository. This is most visible with newly created branches in repositories that have a large number of branches.

To select a branch that the dropdown does not list, enter the full branch name manually. Pipeline execution uses the branch name directly and does not depend on the branch listing API, so the pipeline runs successfully once you provide the exact name.

For **GitHub App** connectors, typing in the branch dropdown does not refresh the list, because the GitHub branch listing API accepts no search term. Enter the full branch name manually instead.

For **GitHub** connectors, branch search and pagination are supported through the V2 branch listing API, which requires Harness UI version 1.145.x or later, ng-manager 1.157.x or later, scm-service 1.55.x or later, and Harness Delegate version `26.06.8950` or later. Go to [Delegate upgrades and expiration](../../../harness-ai/use-harness-platform/delegates/delegate/install-delegates/delegate-upgrades-and-expiration.md) to upgrade your delegate.

#### Supported Git Providers for Repository and Branch ListingDirect link to heading(supported-git-providers-for-repository-and-branch-listing)

Git Provider

Repository Listing

Branch Listing

Github

Yes

Bitbucket SAAS

Bitbucket Server

Azure

No

Gitlab

Github App

Harness Code
1. is not supported in Azure Repo, but users can manually type in the desired repository name and add it.
2. is not supported in Github Apps, but users can manually type in the desired branch name and add it.
3. Repository listing returns one page of repositories per API call, and repository search requires the V2 repository listing flow. Go to to understand the impact.
4. Branch search for GitHub requires the minimum UI, ng-manager, scm-service, and delegate versions listed under .
5. Every provider returns a maximum of 100 branches per call. Go to to understand the impact.

#### Multiple branch supportDirect link to heading(multiple-branch-support)

Multiple users can make commits to multiple branches for the resources that are synced with the Git Provider. This provides the flexibility for various branching workflows.

#### Bi-Directional syncDirect link to heading(bi-directional-sync)

By default, Harness Git Experience syncs unidirectionally, from Harness to your Git repos. Enable this setting to have Git Experience sync two-way \(bidirectionally\) between Harness and your Git repo.

Changes made on either the Git repo or Harness are synched automatically.

Go to [Set up bidirectional sync for Git Experience](../../../harness-ai/use-harness-platform/git-experience/gitexp-bidir-sync-setup.md) to configure bidirectional sync.

#### Improved Git Synchronization for Pipeline ExecutionDirect link to heading(improved-git-synchronization-for-pipeline-execution)

Harness has improved Git synchronization behavior to ensure that pipeline executions always use the latest YAML configurations.

Currently, this feature is behind the feature flag `PIE_PROCESS_TRIGGER_SEQUENTIALLY`. Contact [Harness Support](mailto:support@harness.io) to enable the feature.

Previously, a pipeline trigger could run before the latest Git update was processed, leading to inconsistent executions. Now, with sequential processing, Harness completes the Git update first and then runs the pipeline. This guarantees that the latest YAML configuration is always used.

Note that for large Git payloads, this may introduce a small delay in trigger execution.

This improvement applies only when bidirectional sync is enabled, where Harness uses its internal cache as the source of truth. In such cases, delayed Git updates could cause pipelines to run outdated configurations. This fix ensures Git updates are processed before execution triggers.

If bidirectional sync is not enabled, Git is already the source of truth and this issue does not occur.

Go to [Set up Git triggers with Git Experience](../../../harness-ai/use-harness-platform/triggers/triggers-overview.md) to configure Git triggers.

#### OPA policy enforcement for Git-backed entitiesDirect link to heading(opa-policy-enforcement-for-git-backed-entities)

Harness evaluates **onSave** Open Policy Agent \(OPA\) policies when you commit a change directly to a Git-backed entity, not just when you save it in Harness. If the latest commit fails policy evaluation, Harness blocks pipeline execution until you commit a change that passes. This keeps entities changed directly in Git governed the same way as entities saved in Harness.

Go to [Enforce onSave policies on Git entities](../../../harness-ai/use-harness-platform/governance/policy-as-code/enforce-policies-on-git-backed-entities.md) to understand how this enforcement works.

#### What can I do with Harness Git Experience?Direct link to heading(what-can-i-do-with-harness-git-experience)

Harness Git Experience helps you do the following:
- Store and retrieve your Harness configurations to/from Git.
- Change the Harness configuration just by changing the YAML files in Git.
- Add a remote pipeline in Harness, and it gets added to your specified Git repo and branch.
- Maintain your key Harness resources like pipelines, Input sets like you maintain code.
- Submit config changes using the Harness pipeline Studio \(GUI and/or YAML\) or entirely in Git.
- Make Harness pipeline or resource config changes in a branch, test it in isolation \(sandbox\), and submit changes to master using Harness Manager or your Git platform.

#### What do I need to enable Harness Git Experience?Direct link to heading(what-do-i-need-to-enable-harness-git-experience)

**Git connector**

If you are using [Harness Code Repository](https://app.gitbook.com/s/oTP6ysjQCQlt5GlFHRfs/README) as your Git Repo, you won't need a Git Connector and can skip this step.

A Harness Git Connector is used to sync your Harness Project with your Git repo. You can set up a [Git Connector](../../../harness-ai/use-harness-platform/connectors/code-repositories/code-repositories-connectors-overview.md) first and simply select it when setting up Git Experience, or you can create a Git Connector as part of the Git Experience setup.

You will need a Harness Git Connector to connect with the Git provider and perform operations like generating a webhook. Your Git Connector credentials are used to commit to Git when operations are performed using API.

**Important:** The Connector must use the **Enable API access** option and **Username and Token** authentication. Harness requires the token to access the Git API. Generate the token in your account on the Git provider and add it to Harness as a Secret. Next, use the token in the credentials for the Git Connector. Go to [Code Repo Connectors](../../../harness-ai/use-harness-platform/connectors/code-repositories/code-repositories-connectors-overview.md) for the detailed steps to add a Git Connector.

When using **GitHub Enterprise Cloud** as your Git provider, we recommend utilizing a GitHub App to avoid rate limit issues.

You have multiple options for making API requests:
- **Personal Access Token**: You can use a personal access token to make API requests. These requests count towards your personal rate limit of 5,000 requests per hour.
- **GitHub App**: Authorizing a GitHub App to make API requests on your behalf increases your rate limit. If the GitHub App is owned by a GitHub Enterprise Cloud organization, the rate limit is increased to 15,000 requests per hour.
- **OAuth App**: Similarly, authorizing an OAuth app to make API requests on your behalf also increases your rate limit. If the OAuth app is owned or approved by a GitHub Enterprise Cloud organization, the rate limit is increased to 15,000 requests per hour for members of the organization.

By using a GitHub App or an OAuth app associated with a GitHub Enterprise Cloud organization, you can benefit from a higher rate limit, thus preventing interruptions due to rate limiting.

**Repository**

Harness configurations are stored in repositories. These configuration files can be kept in the same repository as the code, or they can be kept separate. You can map your resources and configurations to multiple repositories.

You must have valid Git credentials and a repo within this Git account before you enable Harness Git Experience.

If changes are made in Git, metadata such as id and scope parameters are not validated, but the spec is. If errors occur, you will be presented with an invalid YAML view.

#### Next stepsDirect link to heading(next-steps)
- [Harness Git Experience Quickstart](../../../harness-ai/use-harness-platform/git-experience/configure-git-experience-for-harness-entities.md)
- [Manage input sets and Triggers in Git Experience](../../../harness-ai/use-harness-platform/git-experience/manage-input-sets-in-simplified-git-experience.md)
- [Manage a Harness pipeline Repo using Git Experience](../../../harness-ai/use-harness-platform/git-experience/manage-a-harness-pipeline-repo-using-git-experience.md)
- [Manage Services using Git Experience](../../../harness-ai/use-harness-platform/git-experience/manage-services-using-git-experience.md)
- [Manage Environment and Infrastructure Definition using Git Experience](../../../harness-ai/use-harness-platform/git-experience/manage-environments-infra-definitions.md)
- [Move inline entities to Git, including Release Orchestration processes, process input sets, and activities](../../../harness-ai/use-harness-platform/git-experience/move-inline-entities-to-git.md)

| [Previous Git Experience](../../../harness-ai/use-harness-platform/git-experience.md) | [Next Harness Git Experience Quickstart](../../../harness-ai/use-harness-platform/git-experience/configure-git-experience-for-harness-entities.md) |

Last updated 13 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Harness Git Experience allows you to store your resource configurations, such as pipelines and input sets, in Git. You can use Git as the single source of truth and modify your configurations using your Git credentials.

With Harness Git Experience, you can easily select the repository and branch from which to execute your pipelines. This provides seamless access to your Harness resources and their configurations stored in Git, simplifying your pipeline execution.