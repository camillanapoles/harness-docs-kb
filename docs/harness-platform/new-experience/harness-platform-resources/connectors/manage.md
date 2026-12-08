---
title: "manage"
path: /harness-platform/new-experience/harness-platform-resources/connectors/manage.md
depth: 4
in_degree: 20
out_degree: 7
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)

By the end of this topic, you will be able to:
- .
- Identify the settings that most connectors share. For the fields of a specific connector, go to the .
- .
- .
- .
- .
* * *

## Before you beginDirect link to heading(before-you-begin)

Before you create or modify a connector, ensure you have the following:
- **Connector permissions**: Create and edit permissions on connectors at the target scope.
- **Provider credentials**: A token, key, certificate, or service account for the external service, stored as a Harness secret. To create secrets, go to [Harness Secret Manager overview](../../../../harness-platform/new-experience/harness-platform-resources/secrets/secrets-management/harness-secret-manager-overview.md).
- **Connector type selection**: The connector type and required properties for your provider. To review supported providers, go to .
- **Delegate access**: A Harness Delegate that can reach the target service, for private or on-premise endpoints.
* * *

## Create connectorsDirect link to heading(create-connectors)

Create a connector before any pipeline references it, so that credentials and connectivity are validated up front. The exact fields vary by connector type, but the workflow is consistent across all types.

**Step 1: Navigate to Connectors**

Open Harness and navigate to the scope where you want to create the connector \(**Account**, **Organization**, or **Project**\). From there, you can reach the **Connectors** list in two ways:
- **From General Settings**: Select **General Settings** in the left navigation panel, then select **Connectors**.
- **From the more menu**: Select **more** in the left navigation panel, then select **Connectors** under **Resources**. If **Connectors** is not listed, click **See all** to view every resource.

Connectors might appear on **Recent** in the left navigation panel and can be pinned if required.

**Step 2: Select the connector type**

Click **Create connector**. The **Connector Setup** panel lists the available connectors grouped by category, for example, **Code Repository**, **Cloud Cost**, **Model Providers**, and **MCP**. Search for the type you need, or click the **Filter** icon to narrow the list by category. Select a connector type, such as Kubernetes, AWS, GCP, GitHub, or Docker Registry. A create panel opens, titled for the connector type, for example, **Create Kubernetes connector**.

**Step 3: Name the connector**

In the **Name** field, accept the suggested name or enter a descriptive name, for example, `Production AWS`. Harness derives the identifier from the name and displays it next to **Id**. To set a custom identifier, click the **Edit** icon next to the identifier. The identifier is immutable after creation.

**Step 4: Enter the connector settings**

Complete the fields that the connector type asks for. A red asterisk marks a required field. For the fields of each connector, go to the setup guide for the connector in [Cloud providers](../../../../harness-platform/new-experience/harness-platform-resources/connectors/cloud-providers.md), [Artifact repositories](../../../../harness-platform/new-experience/harness-platform-resources/connectors/artifact-repositories.md), [Code repositories](../../../../harness-platform/new-experience/harness-platform-resources/connectors/code-repositories.md), or [Ticketing systems](../../../../harness-platform/new-experience/harness-platform-resources/connectors/ticketing-systems.md).

For a credential field, such as **Password** or **Secret Key**, click **Create or Select** to reference a Harness secret. A field with a **Plain Text** dropdown, such as **Username** or **Access Key**, accepts the value directly. Select the dropdown to reference a Harness secret instead.

**Step 5: Review the optional settings**

Review the **Connection** and **Metadata** sections at the bottom of the panel. For the fields in each section, go to . The AWS and Jira connectors hide these sections under **\+ More options**.

**Step 6: Create the connector**

Click **Create**.

### Connection and metadataDirect link to heading(more-options)

The **Create** panel ends with **Connection** and **Metadata** sections. Most connectors show them expanded. The AWS and Jira connectors hide them under **\+ More options**.

**Connection**

The connection controls depend on the connector type.

Control

Connectors

**Delegate selector**

Kubernetes, Nexus, Helm, Jenkins, Jira, ServiceNow, AWS

Routes the connector tasks to specific delegates. The default is **Any Delegate**. Click the **X** to clear the default.

**Delegate** toggle and **Secure Tunnel**

GCP, Artifactory, Docker, Git, GitHub, GitLab, Bitbucket, Azure Repos

**Delegate** is **Off** by default and connects through the Harness Platform. Turn it on to route traffic through a Harness Delegate. **Secure Tunnel** is **Disabled** by default. Enable it to route traffic through the Harness Secure Tunnel.

Required **Delegate selector**

Azure, Azure Artifacts

**Delegate** is **On**. Click **Select a Delegate** to choose the delegate that runs the connector tasks.

**Delegate** toggle

Spot, Tanzu, Terraform Cloud

**Delegate** is **Off** by default. Turn it on to route traffic through a Harness Delegate. Terraform Cloud then shows a **Delegate selector**, which is **Any Delegate** by default.

**Metadata**

Field

Required

**Description**

No

A description of the connector.

**Tags**

Tags that help you group and find the connector. Separate tags with commas, or press Enter. Use the format `key:value` for object entries.
* * *

## View and search connectorsDirect link to heading(view-and-search-connectors)

The **Connectors** list page displays all connectors available at the current scope. Use it to audit connector health and locate the identifier you need for a pipeline reference.

A status icon precedes every connector name: a green check mark for a successful connection, and a red cross for a failed one. Click **More** \(⋮\) at the end of a row to act on that connector.

### Connectors dashboard columnsDirect link to heading(connectors-dashboard-columns)

The list shows **Name**, **Type**, **Created**, and **Updated** by default. Select the **Columns** dropdown to show or hide columns, and select **Reset** to return to the default set.

Column

Shown by default

Name

Display name of the connector, with its status icon.

Yes

Type

The provider the connector connects to, for example, Docker, AWS, or Kubernetes, with the provider icon.

Created

How long ago the connector was created.

Updated

How long ago the connector was last modified.

ID

The immutable identifier you reference from pipelines.

The description entered in the **Metadata** section.

The tags applied to the connector.

### Search, filter, and sortDirect link to heading(search-filter-and-sort)

Use the toolbar above the connector list to narrow a long list to the connector you need.
- **Search**: Enter a name in the **Search** field to filter connectors as you type.
- **Add filter**: Click **Add filter**, then select an attribute to filter on: **Type**, **Status**, **Pinned**, **Tags**, **Name**, or **Description**. Add more than one filter to combine conditions.
- **Sort**: Select the sort dropdown, which shows the active option, to sort by **Last modified**, **Newest**, **Oldest**, **Name \(A->Z, 0->9\)**, or **Name \(Z->A, 9->0\)**. **Last modified** is the default.
* * *

## Test connectorsDirect link to heading(test-connectors)

You can test a connector to verify that the credentials are valid, the endpoint is reachable, and the required permissions are in place. Run a test after every configuration change and after any credential rotation.

There are two ways to test a connector.
- **From the connector list**: Click **More** \(⋮\) on any connector row and select **Test Connection**. The result, either success or failure with error details, appears inline as a status update on the connector row.
- **From the connector details page**: Select a connector by clicking its name, then click **Test Connection** in the header. The details page shows the full test result, including step-by-step validation output for connectivity, authentication, and authorization.

A successful test validates basic connectivity and credentials, but it does not guarantee that a pipeline using the connector succeeds. Pipeline execution can require additional permissions, such as write access to a repository, or it can use a different delegate than the one selected for the test.
* * *

## Edit and delete connectorsDirect link to heading(edit-and-delete-connectors)

Update a connector in place when credentials rotate or endpoints change, and delete a connector only after you confirm nothing references it.

### Edit a connectorDirect link to heading(edit-a-connector)

You can edit a connector by opening it from the connector list, or by clicking **More** \(⋮\) and selecting **Edit**. You can modify any field except the identifier, which is immutable after creation. After you make changes, click **Save** to validate the updated configuration.

### Delete a connectorDirect link to heading(delete-a-connector)

You can delete a connector by clicking **More** \(⋮\) on the connector row and selecting **Delete**. A confirmation dialog appears before the connector is permanently removed.

Deleting a connector breaks any pipeline, trigger, or other resource that references it. Before you delete a connector, verify that it is not in use by searching for its identifier across your pipelines and configurations. Harness does not block deletion of connectors that have active references, and the referencing resources fail at execution time.
* * *

## Best practicesDirect link to heading(best-practices)

Follow these practices to keep your connectors organized, secure, and maintainable as your organization scales.

### Naming conventionsDirect link to heading(naming-conventions)

Use a consistent naming pattern that includes the provider and purpose, such as `aws_prod_deploy` or `docker_prod_pull`. Include the environment in the name for environment-specific connectors, for example, `k8s_staging` or `k8s_production`. Avoid special characters in identifiers, and use underscores or camelCase for readability.

### Organize connectorsDirect link to heading(organize-connectors)

Keep a large connector inventory easy to navigate with the following practices.
- **Tags**: Apply consistent tags to group connectors by team, environment, region, or application, for example, `env:production` or `team:platform`.
- **Pinning**: Pin frequently used connectors to the top of the list for quick access.
- **Scope selection**: Create shared connectors at the **Account** or **Organization** level, and project-specific connectors at the **Project** level. Avoid duplicating connectors across projects.

### Secure connectorsDirect link to heading(secure-connectors)

Reduce the impact of a leaked or compromised credential with the following practices.
- **Rotate credentials regularly**: Set up a schedule to rotate tokens, keys, and passwords. Use short-lived tokens where possible.
- **Grant minimum access**: Grant connectors only the permissions they need. Use read-only tokens wherever the pipeline only pulls artifacts.
- **Separate by environment**: Use different connectors, and different credentials, for development, staging, and production to limit the blast radius of a compromised credential.

### Monitor connectorsDirect link to heading(monitor-connectors)

Catch connector failures before they block a pipeline with the following practices.
- **Set up alerts**: Configure notifications for connector status changes so that failures are caught early.
- **Review status regularly**: Periodically check the connector list for connectors in Failed status and resolve the issues promptly.
* * *

## Next stepsDirect link to heading(next-steps)
- [Cloud providers](../../../../harness-platform/new-experience/harness-platform-resources/connectors/cloud-providers.md): To set up AWS, Azure, GCP, Kubernetes cluster, Spot, Tanzu, and Terraform Cloud connectors.
- [Artifact repositories](../../../../harness-platform/new-experience/harness-platform-resources/connectors/artifact-repositories.md): To set up Docker Registry, Artifactory, Nexus, Helm, and Jenkins connectors.
- [Code repositories](../../../../harness-platform/new-experience/harness-platform-resources/connectors/code-repositories.md): To set up Git, GitHub, Bitbucket, and GitLab connectors.
- [Ticketing systems](../../../../harness-platform/new-experience/harness-platform-resources/connectors/ticketing-systems.md): To set up Jira and ServiceNow connectors.
- [Pipelines](../../../../harness-platform/new-experience/harness-pipelines/overview.md): To reference the connector from a pipeline stage.

| [Previous Connectors](../../../../harness-platform/new-experience/harness-platform-resources/connectors.md) | [Next Cloud providers](../../../../harness-platform/new-experience/harness-platform-resources/connectors/cloud-providers.md) |

Last updated 6 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Connectors are created once and then referenced by every pipeline, trigger, and platform feature that needs the external service. This topic walks through the full connector lifecycle in the Harness UI, from creation and validation through editing and deletion, and closes with the conventions that keep a large connector inventory maintainable.