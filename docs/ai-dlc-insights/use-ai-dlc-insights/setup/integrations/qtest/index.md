---
title: "index"
path: /ai-dlc-insights/use-ai-dlc-insights/setup/integrations/qtest/index.md
depth: 5
in_degree: 0
out_degree: 2
images_b64: 0
---
### SetupDirect link to heading(setup)

To configure the qTest integration:
1. From the Harness AIDI navigation menu, click **Account Management**.
2. From the **Integrations** page, navigate to the **Available Integrations** tab.
3. Locate the qTest integration tile under `Test Management` and click **Add Integration**.
4. In the **Overview** section, provide a name for the integration and optionally, add tags to identify the integration.
5. Click **Continue**.
6. In the **Configure Authentication** section, enter your qTest instance URL and API key.
7. Click **Validate & Continue**.
8. Once validation succeeds, click **Validate and Create Integration**.

Once the integration is configured, Harness AIDI begins ingesting test management data from qTest.

### Integration monitoringDirect link to heading(integration-monitoring)

To monitor the status of the qTest integration, navigate to the **Monitoring** tab. This page displays ingestion logs that provide visibility into data synchronization.

You can click the **Filters** icon to filter logs by **Status** \(`Success`, `Failed`, `Pending`, or `Scheduled`\).

Each ingestion log includes the following fields:

Field

Description

**Scan Range Time**

The time window of data that the ingestion task retrieves from qTest.

**Data Retrieval Process**

The specific ingestion job or process responsible for fetching data from qTest.

**Task Start Time**

The timestamp when the ingestion task began running.

**Status**

The current state of the ingestion task \(for example, Success, Failed, Pending, or Scheduled\).

**Time to Complete**

The total duration required for the ingestion task to finish processing.

**Retries**

The number of times the ingestion task was retried after a failure.

| [Previous qTest](../../../../../ai-dlc-insights/use-ai-dlc-insights/setup/integrations/qtest.md) | [Next Custom CI/CD integrations](../../../../../ai-dlc-insights/use-ai-dlc-insights/setup/integrations/custom-cicd.md) |

Last updated 6 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The Tricentis qTest integration enables AI DLC Insights to ingest test management data from qTest Cloud. This data can be used to track testing activity and correlate test execution with engineering metrics in AI DLC Insights dashboards.

#### PrerequisitesDirect link to heading(prerequisites)

Before you get started, you must create an [API key in qTest](https://docs.tricentis.com/qtest-saas/content/user_and_administration/administration/administration.htm) with appropriate permissions to access test management data.