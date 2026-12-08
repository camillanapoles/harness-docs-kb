---
title: "index"
path: /engineering-insights-classic/use-software-engineering-insights/setup-sei/configure-integrations/beta-integrations/sonarqube/index.md
depth: 6
in_degree: 2
out_degree: 4
images_b64: 0
---
### PrerequisitesDirect link to heading(prerequisites)

Before you begin, ensure that you have:
- An
- Access to a SonarQube or SonarQube Cloud account and can generate a SonarQube API token with read access to the required organizations and projects

### Create a SonarQube API tokenDirect link to heading(create-a-sonarqube-api-token)

To configure the SonarQube integration, create an API token in SonarQube. The token must be either a **User Token** or a **Global Analysis Token**, and have permission to read organization and project-level analysis data. For [SonarQube Cloud](https://docs.sonarsource.com/sonarqube-cloud/managing-your-account/managing-tokens), tokens are associated with a user and scoped by that user's organization access.

The token must have access to all organizations and projects you want SEI to monitor, and the following required permission:

Permission

Why it is required

**Browse**

Allows SEI to access projects, metrics, issues, and quality gate status

Harness recommends using a service account user token with **read-only access** and **no expiry or a long-term expiry \(1\+ year\)**. This helps ensure uninterrupted ingestion and avoids issues caused by employee turnover.

SonarQube tokens can also be scoped at the **organization** level. Go to the [official SonarQube documentation](https://docs.sonarsource.com/sonarqube-cloud/administering-sonarcloud/managing-organization/scoped-organization-tokens) for details on creating scoped organization tokens.

If your SonarQube instance uses an allowlist, ensure that required Harness IP addresses are permitted. Go to [Harness Platform IPs](../../../../../../harness-platform/use-harness-platform/references/allowlist-harness-domains-and-ips.md) for more details.

### Add the integrationDirect link to heading(add-the-integration)

To add the integration:
1. From the SEI navigation menu, click **Account Management**.
2. On the **Integrations** page, select the **Available Integrations** tab.
3. Locate the **SonarQube** integration and click **Add Integration**.
4. In the **Overview** section, provide a name for the integration \(for example, `SonarQube Production`\) and optionally, add tags.
5. Click **Continue**.
6. Add your SonarQube instance URL \(for example, `https://sonarcloud.io`\) in the `SonarQube URL` field.
7. Enter your SonarQube API token in the `API Token` field. The token must be a **User Token** or **Global Analysis Token**.
8. Click **Continue**.
9. Optionally, limit ingestion to a specific organization or set of projects by entering a name in the `Organization` field and a project key in the `Project Keys` field.
  - Project keys are case-sensitive.
  - Leave the `Project Keys` field empty to ingest all projects.
10. Click **Continue** to validate the connection.
11. Once validation succeeds, click **Finish**.

### Integration monitoringDirect link to heading(integration-monitoring)

Once you have configured the integration, you can monitor ingestion activity on the **Monitoring** tab in the SonarQube integration page.

The **Monitoring** tab displays ingestion logs that show the status and execution details of each sync. You can filter logs by **Status**, such as `Success`, `Failed`, `Pending`, or `Scheduled`.

#### Ingestion logsDirect link to heading(ingestion-logs)

You can use ingestion logs to validate successful syncs and troubleshoot ingestion issues. Each ingestion run includes the following information:

Column

Description

**Scan Range Time**

The time window for which data was retrieved.

**Data Retrieval Process**

The ingestion process used.

**Task Start Time**

When the job started.

**Status**

Execution status \(for example, `Success` or `Failed`\).

**Time to Complete**

Total runtime for the job.

**Retries**

Number of retries before completion.

| [Previous SonarQube Datasheet](../../../../../../engineering-insights-classic/use-software-engineering-insights/setup-sei/configure-integrations/beta-integrations/sonarqube/sei-sonarqube-datasheet.md) | [Next Connect with PagerDuty](../../../../../../engineering-insights-classic/use-software-engineering-insights/setup-sei/configure-integrations/beta-integrations/sei-integration-pagerduty.md) |

Last updated 6 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The SonarQube integration is in beta. To request access, contact [Harness Support](../../../../../../engineering-insights-classic/troubleshooting-and-resources/sei-support.md).

[SonarQube](https://docs.sonarsource.com/) is an open-source platform for continuous inspection of code quality. It performs automatic static analysis to detect bugs, code quality issues, and security vulnerabilities.

On initial setup, Harness AIDI backfills up to 6 months of historical code quality findings. When configured, Harness AIDI can ingest and validate SonarQube code quality data.