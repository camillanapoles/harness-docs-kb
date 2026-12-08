---
title: "on-prem"
path: /engineering-insights-classic/use-software-engineering-insights/setup-sei/configure-integrations/gitlab/on-prem.md
depth: 5
in_degree: 3
out_degree: 9
images_b64: 0
---
#### Configure authenticationDirect link to heading(configure-authentication)

The SEI GitLab integration can use either OAuth or personal access token authentication. For OAuth, your account must have the **Reporter** role or higher.

If you cannot use OAuth, you must create a GitLab personal access token to configure the SEI GitLab integration.
1. Log in to your GitLab account and create a personal access token. For instructions, go to the GitLab documentation on [Personal Access Tokens](https://docs.gitlab.com/ee/user/profile/personal_access_tokens.md).
2. Select the `api` scope with read API access.
3. Copy the token somewhere that you can retrieve it when you configure the integration.

If you have enabled an allowlist in your GitLab account, certain Harness IP addresses must be added to it in order to allow communication between the Harness Platform and GitLab. If the necessary IPs are not whitelisted, the integration may fail to authenticate or sync data properly.

To ensure your integration can work correctly, refer to the list of [Harness Platform IPs](../../../../../harness-platform/use-harness-platform/references/allowlist-harness-domains-and-ips.md) that may need to be whitelisted in your firewall.

#### Add the integrationDirect link to heading(add-the-integration)

Follow the steps below to configure the integration:
1. In your **Harness Project**, go to the **SEI Module**, and select **Account**.
2. Select **Integrations** under **Data Settings**.
3. Select **Available Integrations**, locate the **GitLab** integration, and select **Install**.

Use this authentication method to integrate Harness SEI with GitLab Enterprise \(i.e. GitLab Private On-Prem\). Follow the steps below to configure the integration:
- Choose the type of **GitLab Account** as **GitLab Satellite** and select **GitLab Enterprise On-Prem**.
- In **Integration Name**, enter a name for the integration.
- Add a **Description** for the integration. \(Optional\)
- In the **URL** field, add the URL where your GitLab repository is deployed.
- Enter the **Personal Access Token** that you previously generated for the GitLab account.
- If applicable, configure **Additional Options**:
 - **Fetch PRs**: Allow SEI to ingest PR data from GitLab.
 - **Fetch Issues**: Allow SEI to ingest data from GitLab Issues.
 - **Fetch Projects**: Allow SEI to ingest data from GitLab Projects.
 - **Fetch Commits**: Allow SEI to ingest commit metadata from Gitlab.
 - **Fetch Commit Files**: Allow SEI to ingest data within commits from GitLab.
- Click **Download YAML File** and save the `satellite.yml` file. Update it following the instructions [here](../../../../../engineering-insights-classic/use-software-engineering-insights/setup-sei/sei-ingestion-satellite/satellite-overview.md).

If you experience any issues while configuring the integration using the Ingestion Satellite, refer to the [Ingestion Satellite Troubleshooting and FAQs](../../../../../engineering-insights-classic/use-software-engineering-insights/setup-sei/sei-ingestion-satellite/satellite-troubleshooting-and-faqs.md).

Here is a sample `satellite.yml` file:

```
satellite:
 tenant: <ACCOUNT_ID>
 api_key: <ACCOUNT_API_KEY>
 url: 'https://app.harness.io/gratis/sei/api'
 # Note that this URL is relative to the Environment of your Harness Account.

integrations:
 - id: '<INTEGRATION_ID>'
 # For ex: 4691
  application: gitlab
  url: '<GITLAB_INSTANCE_URL>'
  metadata:
   fetch_prs: true
   fetch_issues: true
   fetch_projects: true
   fetch_commits: true
   fetch_commit_files: true
  authentication: apikey
```
Use this authentication method to integrate Harness SEI with GitLab Enterprise On-Prem \(i.e. GitLab Public On-Prem\). Follow the steps below to configure the integration:
- Choose the type of **GitLab Account** as **GitLab Enterprise**
- In **Integration Name**, enter a name for the integration.
- Add a **Description** for the integration. \(Optional\)
- In the **URL** field, add the URL where your GitLab repository is deployed.
- Enter the **Personal Access Token** that you previously generated for the GitLab account.
- If applicable, configure **Additional Options**:
 - **Fetch PRs**: Allow SEI to ingest PR data from GitLab.
 - **Fetch Issues**: Allow SEI to ingest data from GitLab Issues.
 - **Fetch Projects**: Allow SEI to ingest data from GitLab Projects.
 - **Fetch Commits**: Allow SEI to ingest commit metadata from GitLab.
 - **Fetch Commit Files**: Allow SEI to ingest data within commits from GitLab.
- Click **Validate Connection** to run the pre-flight checks and validate the connection. Once successful, you will have the integration set up under the **Your Integrations** tab.

#### Supported metadata fieldsDirect link to heading(supported-metadata-fields)

Use the following optional metadata fields to optimize the ingestion functionality while configuring the integration using the Ingestion Satellite:

Name

Field

Values

Properties

`check_project_membership`

The supported values are True/False. By default, this field is set to `True`.

When set to `True`, SEI selectively considers projects based on token owner membership. For self-hosted GitLab instances, switching to `False` enables SEI to fetch all projects, regardless of the membership. You should never disable this for cloud GitLab instances.

`fetch_pr_patches`

The supported values are `True/False`

This field determines whether to retrieve patches or file differentials for Pull Requests \(PRs\).

`fetch_commit_patches`

This field governs the inclusion of commit patches or file differentials in the data.

`fetch_pipelines`

This field specifies whether to fetch pipeline data.

`pr_commit_limit`

Default value: 250

This field sets a cap on the number of commits fetched per Pull Request.

If you encounter any issues during the integration process, go to the Satellite integration [Troubleshooting and FAQs](../../../../../engineering-insights-classic/use-software-engineering-insights/setup-sei/sei-ingestion-satellite/satellite-troubleshooting-and-faqs.md).

#### See alsoDirect link to heading(see-also)
- [Connect with GitLab Private Cloud](../../../../../engineering-insights-classic/use-software-engineering-insights/setup-sei/configure-integrations/gitlab/sei-gitlab-private-cloud.md)
- [Connect with GitLab Cloud](../../../../../engineering-insights-classic/use-software-engineering-insights/setup-sei/configure-integrations/gitlab/sei-integration-gitlab.md)
- [Reauthenticate](../../../../../engineering-insights-classic/use-software-engineering-insights/setup-sei/configure-integrations/reauthenticate-integration.md)
- [Recommendations](../../../../../engineering-insights-classic/use-software-engineering-insights/setup-sei/configure-integrations/gitlab/sei-gitlab-recommendations.md)

| [Previous GitLab Cloud](../../../../../engineering-insights-classic/use-software-engineering-insights/setup-sei/configure-integrations/gitlab/index.md) | [Next GitLab Private Cloud](../../../../../engineering-insights-classic/use-software-engineering-insights/setup-sei/configure-integrations/gitlab/private-cloud.md) |

Last updated 6 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

To integrate Harness SEI with GitLab Enterprise, you have two options based on the accessibility of your GitLab instance:
- **Private On-Premise GitLab \(GitLab Enterprise On-Prem\):** Integrate Harness with the private instance of GitLab using the Ingestion Satellite.
- **Public On-Premise GitLab:** Integrate Harness SEI with the on-premise instance of GitLab that is publicly accessible using the Personal Access Token.