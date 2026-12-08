---
title: "index"
path: /engineering-insights-classic/use-software-engineering-insights/setup-sei/configure-integrations/github/index.md
depth: 5
in_degree: 5
out_degree: 8
images_b64: 0
---
### Re-authenticate the GitHub integrationDirect link to heading(re-authenticate-the-github-integration)

The re-authentication steps depend on the authentication method used for your GitHub integration.

#### GitHub AppDirect link to heading(github-app)

If you are using a GitHub App integration, re-authenticating as an reinstalls the app and refreshes organization-level permissions.
1. In GitHub, go to **Settings** → **Applications** → **Installed GitHub Apps**.
2. Locate the **SEI app**.
3. Click the app and uninstall it.
4. Return to Harness SEI.
5. On the **My Integrations** tab in the **Integrations** page, select your GitHub integration.
6. Click **Re-Authenticate** and reinstall the app.

#### Personal Access Token \(PAT\)Direct link to heading(personal-access-token-pat)

If you are using a Personal Access Token, re-authentication updates the token used for API access.
1. Generate a new PAT in GitHub with the required scopes.
2. In Harness SEI, go to the **My Integrations** tab in the **Integrations** page.
3. Select your GitHub integration.
4. Click **Re-Authenticate**.
5. Enter the new token and validate the connection.

Re-authentication resolves issues caused by expired tokens or insufficient permissions.

#### See alsoDirect link to heading(see-also)
- [Connect with Github Enterprise](../../../../../engineering-insights-classic/use-software-engineering-insights/setup-sei/configure-integrations/github/enterprise-server.md)
- [Reauthenticate](../../../../../engineering-insights-classic/use-software-engineering-insights/setup-sei/configure-integrations/reauthenticate.md)
- [Ingested data](../../../../../engineering-insights-classic/use-software-engineering-insights/setup-sei/configure-integrations/github/sei-github-datasheet.md)
- [Recommendations](../../../../../engineering-insights-classic/use-software-engineering-insights/setup-sei/configure-integrations/github/sei-github-recommendations.md)

| [Previous GitHub Enterprise Server](../../../../../engineering-insights-classic/use-software-engineering-insights/setup-sei/configure-integrations/github/enterprise-server.md) | [Next Metadata](../../../../../engineering-insights-classic/use-software-engineering-insights/setup-sei/configure-integrations/github/metadata.md) |

Last updated 6 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

**GITHUB COMMIT INGESTION UPDATE \(RESOLVED\)**

A GitHub Events API change temporarily impacted ingestion of non-PR commits in Harness AIDI.

The issue has been resolved, and missing commits have been backfilled for all healthy, non-satellite integrations. Some integrations may require token updates before backfill can complete.

Go to [GitHub Commit Ingestion Update](../../../../../engineering-insights-classic/use-software-engineering-insights/setup-sei/configure-integrations/github/commit-ingestion.md) for more details.

GitHub provides hosting for software development and version control using Git.

To integrate SEI with GitHub, you must choose the type of your Github account.
- [GitHub Enterprise Server \(On-Prem\)](../../../../../engineering-insights-classic/use-software-engineering-insights/setup-sei/configure-integrations/github/sei-github-enterprise-server.md)

To integrate with GitHub Enterprise Server, go to [Connect with GitHub Enterprise](../../../../../engineering-insights-classic/use-software-engineering-insights/setup-sei/configure-integrations/github/sei-github-enterprise-server.md).

**PERSONAL AND ORGANIZATION REPOSITORIES**

Harness SEI only ingests repositories from organizations. Harness SEI does not ingest your personal repos or repos where you are a collaborator but not a member of the affiliated organization.

In other words, the owner of the GitHub personal access token that is associated with the integration must be a direct member of an organization for a repo to be ingested by Harness SEI.

#### Authenticate with GitHubDirect link to heading(authenticate-with-github)

To create a GitHub personal access token to configure the SEI GitHub integration.
1. Log in to your GitHub account and create a Personal Access Token. For instructions, go to the GitHub documentation on [Managing your personal access tokens](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens).
2. Select the following permissions for your personal access token:
  - All `repo` scopes, including the parent `repo` scope. The top-level `repo` scope is required for SEI to have the required visibility into your repos.
  - The `read:org` scope under `admin:org`.
  - The `read:user` & `user:email` scope under `user`.
3. Copy the token somewhere that you can retrieve it when you configure the integration.
4. If your GitHub organization uses SAML SSO, enable SSO for your personal access token. For instructions, go to the GitHub documentation on [Authorizing a personal access token for use with SAML SSO](https://docs.github.com/en/enterprise-cloud@latest/authentication/authenticating-with-saml-single-sign-on/authorizing-a-personal-access-token-for-use-with-saml-single-sign-on).

If you have enabled an allowlist in your GitHub account, certain Harness IP addresses must be added to it in order to allow communication between the Harness Platform and GitHub. If the necessary IPs are not whitelisted, the integration may fail to authenticate or sync data properly.

To ensure your integration can work correctly, refer to the list of [Harness Platform IPs](../../../../../harness-platform/use-harness-platform/references/allowlist-harness-domains-and-ips.md) that may need to be whitelisted in your firewall.

#### Add the GitHub integrationDirect link to heading(add-the-github-integration)

For the integration type as Cloud, you can choose how you want to connect GitHub from the following options:
- GitHub App
- GitHub Access Token i.e. Personal Access Token \(classic\)

The GitHub App connects to GitHub with minimal user intervention. A GitHub organization admin configures the app.

Using the GitHub App allows you to retrieve all user emails from GitHub, making it faster and easier to connect and manage the integration.

The following permissions are required to configure the **Harness SEI Github App** integration:
- **Read access to administration, code, commit statuses, issues, metadata, and pull requests:** This allows the app to view and access information about your repositories, including code, commits, issues, and metadata.
- **Read access to email addresses:** This allows the app to view the email addresses of users who have authorized the app.

It is important to note that these permissions are requested by the Harness SEI GitHub App. This means that the app will request these permissions from GitHub on its behalf, and not on behalf of the user who is installing the app.

To set up the integration using the **GitHub App**:
1. Select **Integrations** under **Data Settings**.
2. Select **Available Integrations**, locate the **GitHub integration**, and select **Install**.
3. Select **GitHub Cloud** as the integration type.
4. Select the **GitHub App** tile to set up the connection with GitHub.
5. Verify that your account is an owner of the GitHub organization that you want to connect. To do this, go to your GitHub organization page and ensure that your account is listed as an owner.
6. If you have previously connected SEI to GitHub, you may need to remove the SEI app from GitHub before proceeding.
7. Click **Connect GitHub** to begin authentication.
8. Once authenticated, you will be prompted to select the repositories that SEI will monitor. You can choose to monitor all repositories or select specific ones.
Note that if you select **All Repositories**, SEI will automatically monitor all existing and future repositories. If you select **Only Selected Repositories**, SEI will only monitor the repositories you have chosen.
9. Now on the GitHub App settings page add the basic overview information:
- **Integration Name:** Name for your integration.
- **Description \(optional\):** Add a description for the integration.
- **Tags \(optional\):** Add tags for the integration if required.
1. Once you have configured the settings, click **Finalize Integration** to save the integration.

Before you configure the SEI GitHub integration, you must generate a GitHub Personal Access Token.
1. Select **Integrations** under **Data Settings**.
2. Select **Available Integrations**, locate the **GitHub integration**, and select **Install**.
3. Select **GitHub Cloud** as the integration type.
4. Select the **Using Access Token** tile to set up the connection with GitHub.
5. Configure the integration settings and authentication:
  - **Integration Name:** Name for your integration.
  - **Description \(optional\):** Add a description for the integration.
  - **Tags \(optional\):** Add tags for the integration if required.
6. Add the **PAT Key** that you previously generated for your GitHub account.
7. If applicable, configure the **Additional Options**. This allows you to specifically **s**elect the fields that you want to include in the data ingestion.
  - **Fetch PRs**: Allow SEI to ingest PR data from GitHub.
  - **Fetch Issues**: Allow SEI to ingest data from GitHub Issues.
  - **Fetch Projects**: Allow SEI to ingest data from GitHub Projects.
  - **Fetch Commits**: Allow SEI to ingest commit metadata from GitHub.
  - **Fetch Commit Files**: Allow SEI to ingest data within commits from GitHub.
8. Click **Validate Connection** to validate the connection, and once successful, you will have the integration set up under the **Your Integrations** tab.