---
title: "index"
path: /engineering-insights-classic/use-software-engineering-insights/setup-sei/configure-integrations/jenkins/index.md
depth: 5
in_degree: 3
out_degree: 4
images_b64: 0
---
### SetupDirect link to heading(setup)

#### Step 1: Configure the integration in the Harness platformDirect link to heading(step-1-configure-the-integration-in-the-harness-platform)
1. Select **Integrations** under the **Data Settings**.
2. Select **Available Integrations**, and locate the **Jenkins integration**, and select **Install**.
3. Add a **Name** for the integration.
4. The **Description** and **Tags** are optional.
5. Click **Next: Create and Add Nodes**. This displays all the available Jenkins instances.
6. Click **\+Add Instance**. This will generate the **SEI API KEY** which will be used in the **Jenkins Plugin Configuration**.

Newly added instances will show up under the **Available Instances Tab**.

#### Step 2: Generate Jenkins User CredentialsDirect link to heading(step-2-generate-jenkins-user-credentials)

The SEI plugin requires authentication via a Jenkins API token. Ensure the user account has one of the following roles:
- Admin
- Overall Read and Job Read

To generate the API token:
1. In the Jenkins banner frame, click your username to open the user menu.
2. Navigate to **Your Username** > **Configure** > **API Token**.
3. Click **Add new Token**.
4. Click **Generate**.
5. Copy the generated API token for use in the plugin configuration.

#### Step 3: Install the pluginDirect link to heading(step-3-install-the-plugin)

To install this plugin, follow the steps below.
1. Sign-in to **Jenkins** and select **Manage Jenkins**.
2. Select **Manage Plugins**.
3. Select the **Available plugins** tab.
4. In the **Search** plugin, type in **Harness - SEI Jenkins Plugin**.
5. Install the **Harness - SEI Job Reporter Plugin** and click **Install without restart**.
6. Once the plugin installation is complete, the status will change to **Success**. If it does not change to Success, then a restart might be needed.
7. Set the **Instance Name** and use the **API KEY** you generated earlier as the value for the **Manage Jenkins >> Harness - SEI Job Reporter >> SEI API KEY** field.
8. Set the **Application Type** to the environment where you are configuring the **Plugin** \(i.e. the environment where your Harness Account is hosted on\).
9. Add the and .
10. Save the plugin settings.

If you have enabled an allowlist in your Jenkins account, certain Harness IP addresses must be added to it in order to allow communication between the Harness Platform and Jenkins. If the necessary IPs are not whitelisted, the integration may fail to authenticate or sync data properly.

To ensure your integration can work correctly, refer to the list of [Harness Platform IPs](../../../../../harness-platform/use-harness-platform/references/allowlist-harness-domains-and-ips.md) that may need to be whitelisted in your firewall.

| [Previous Jenkins Use Cases](../../../../../engineering-insights-classic/use-software-engineering-insights/setup-sei/configure-integrations/jenkins/sei-jenkins-use-cases.md) | [Next Jenkins Job Reporter Plugin](../../../../../engineering-insights-classic/use-software-engineering-insights/setup-sei/configure-integrations/jenkins/jenkins-reporter.md) |

Last updated 6 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The **Harness - SEI Jenkins Plugin** is a tool, written in Java, to send reports about builds to Harness SEI.

The SEI Jenkins integration provides basic CI/CD insights, but it does not support lead time tracking out-of-the-box. To enable this metric, you will need to send artifact details using the Custom CI/CD API.

For more information, see [DORA CI/CD Correlation](../../../../../engineering-insights-classic/use-software-engineering-insights/analytics-and-reporting/efficiency/dora-metrics/dora-ci-cd-correlation.md).