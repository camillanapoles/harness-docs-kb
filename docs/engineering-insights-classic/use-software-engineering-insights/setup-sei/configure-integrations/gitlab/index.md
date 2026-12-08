---
title: "index"
path: /engineering-insights-classic/use-software-engineering-insights/setup-sei/configure-integrations/gitlab/index.md
depth: 5
in_degree: 3
out_degree: 7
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
1. In your **Harness Project**, go to the **SEI Module**, and select **Account**.
2. Select **Integrations** under **Data Settings**.
3. Select **Available Integrations**, locate the **GitLab** integration, and select **Install**.
4. Choose the type of **Gitlab Account** as **Cloud**.
- Select the authentication medium as **Using OAuth**
- You are redirected to GitLab, where you can grant permissions for the integration. GitLab will confirm authorization, returning you to the integration setup page.
- In **Integration Name**, enter a name for the integration.
- Click **Validate Connection** to run preliminary checks, ensuring the OAuth connection is functional. During this step, any access issues or authorization errors will be highlighted. Once validated successfully, the integration will appear under **Your Integrations**, where you can monitor its status and connectivity.

This authentication method is suitable for various API interactions. However note that tokens expire based on their assigned lifespan, requiring periodic renewal to keep the integration active.
- Select the authentication medium as **Using Personal Access Token \(PAT\)**.
- In **Integration Name**, enter a name for the integration.
- Paste the previously generated Personal Access Token.
- Click **Validate Connection** to run the pre-flight checks. This step verifies the token's validity and permissions to ensure the integration can connect and retrieve data. If all checks pass, the integration will appear under Your Integrations, confirming successful setup.

#### See alsoDirect link to heading(see-also)
- [Connect with GitLab Private Cloud](../../../../../engineering-insights-classic/use-software-engineering-insights/setup-sei/configure-integrations/gitlab/sei-gitlab-private-cloud.md)
- [Connect with GitLab On-Prem](../../../../../engineering-insights-classic/use-software-engineering-insights/setup-sei/configure-integrations/gitlab/sei-gitlab-onprem.md)
- [Reauthenticate](../../../../../engineering-insights-classic/use-software-engineering-insights/setup-sei/configure-integrations/reauthenticate-integration.md)
- [Recommendations](../../../../../engineering-insights-classic/use-software-engineering-insights/setup-sei/configure-integrations/gitlab/sei-gitlab-recommendations.md)

| [Previous GitLab Use Cases](../../../../../engineering-insights-classic/use-software-engineering-insights/setup-sei/configure-integrations/gitlab/sei-gitlab-recommendations.md) | [Next GitLab On-Prem](../../../../../engineering-insights-classic/use-software-engineering-insights/setup-sei/configure-integrations/gitlab/on-prem.md) |

Last updated 15 hours ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

GitLab is a DevOps platform that provides Git repos, CI/CD pipelines, issue management, and more.

To integrate Harness SEI with GitLab, you must choose your GitLab Account type. Harness SEI supports connecting with the following:
- GitLab Cloud
- GitLab Private Cloud
- GitLab Enterprise

To integrate with GitLab Enterprise, go to [Connect with GitLab Enterprise](../../../../../engineering-insights-classic/use-software-engineering-insights/setup-sei/configure-integrations/gitlab/sei-integration-gitlab.md).