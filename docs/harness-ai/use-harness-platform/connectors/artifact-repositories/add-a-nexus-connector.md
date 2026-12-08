---
title: "add-a-nexus-connector"
path: /harness-ai/use-harness-platform/connectors/artifact-repositories/add-a-nexus-connector.md
depth: 4
in_degree: 3
out_degree: 5
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to to a Harness project so you can pull artifacts in a pipeline.
* * *

## Add a Nexus connectorDirect link to heading(add-a-nexus-connector)

You can add a Nexus connector at the project, org, or account scope. This procedure covers the project scope, and the process is the same for org and account. You can also add a Nexus connector directly when configuring the artifact source in a service.

Follow the interactive guide below for a step-by-step walkthrough:

Add a Nexus connector in Harness

Perform the following steps to add a Nexus connector:
1. Open your Harness project.
2. In **Project Settings**, select **Connectors**.
3. Select **New Connector**, then select **Nexus**. The Nexus Repository settings appear.

### OverviewDirect link to heading(overview)
1. In **Name**, enter a name for this connector. Optionally, add a description and tags. Click **Continue**.

### DetailsDirect link to heading(details)
1. In **Nexus Repository URL**, enter the URL that you use to connect to your Nexus server. For example, `https://nexus3.dev.mycompany.io/repository/your-repo-name`.
2. Select a **Version**.
**Supported repository formats by Nexus version**
For Nexus 2.x, Harness supports the Maven, npm, and NuGet repository formats. Go to Sonatype's [Supported Formats](https://help.sonatype.com/repomanager3/nexus-repository-administration/formats) page for details.
For Nexus 3.x, Harness supports the Docker \(3.0 and later\), Maven, npm, and NuGet repository formats.
3. In **Authentication**, select one of the following options:
  - **Username and Password**: Enter the **Username** for the account. For **Password**, create a new Harness Encrypted Text secret or use an existing one.
  - **Anonymous \(no credentials required\)**. Click **Continue**.

### Delegates SetupDirect link to heading(delegates-setup)
1. In **Delegates Setup**, use any delegate or enter [tags](../../../../harness-ai/use-harness-platform/delegates/delegate/manage-delegates/select-delegates-with-selectors.md) for the specific delegates that you want to allow to connect to this connector. Click **Save and Continue**.

### Test ConnectionDirect link to heading(test-connection)
1. Click **Finish** after the test connection succeeds. The connector is listed in **Connectors**.

### Sample YAMLDirect link to heading(sample-yaml)

The following example shows a YAML for the Nexus connector created in this guide.

YAML - Nexus connector
* * *

## Next stepsDirect link to heading(next-steps)
- [Artifact repository connectors](../../../../harness-ai/use-harness-platform/connectors/artifact-repositories/artifact-repositories-connectors-overview.md): learn about the other artifact repository connectors Harness supports.
- [Use delegate selectors](../../../../harness-ai/use-harness-platform/delegates/delegate/manage-delegates/select-delegates-with-selectors.md): control which delegates can connect to this connector.
- [Add a secret manager](../../../../harness-ai/troubleshooting-and-resources/tutorials/add-secrets-manager.md): store connector credentials in a secret manager.

| [Previous Add an OCI Helm registry connector](../../../../harness-ai/use-harness-platform/connectors/artifact-repositories/add-an-oci-helm-registry-connector.md) | [Next Nexus connector settings reference](../../../../harness-ai/use-harness-platform/connectors/artifact-repositories/add-a-nexus-connector/nexus-connector-settings-reference.md) |

Last updated 7 days ago

Was this helpful?
```
connector:
 name: your-nexus-connector    # Display name for the connector in Harness
 identifier: yournexusconnector  # Unique ID used in pipelines and API references
 description: ""           # Optional: brief description of this connector
 accountIdentifier: youraccountidentifier # Your Harness account ID
 type: Nexus
 spec:
  nexusServerUrl: yournexusserverurl # Base URL of your Nexus server (e.g. https://nexus3.dev.mycompany.io/repository/your-repo-name)
  version: 3.x           # Nexus version: 2.x (Maven, npm, NuGet) or 3.x (Docker, Maven, npm, NuGet)
  auth:
   type: UsernamePassword     # Authentication method: UsernamePassword or Anonymous
   spec:
    username: username      # Username for the Nexus account
    passwordRef: password     # Reference to a Harness Encrypted Text secret containing the Nexus password
  ignoreTestConnection: false    # Set to true to skip the connection test and save the connector anyway
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

You connect Harness to Nexus using a Harness Nexus connector. This connector allows you to pull artifacts stored in your Nexus repository, including Docker, Maven, npm, and NuGet formats, for use in Harness pipelines.

This topic shows you how to add a Nexus connector to Harness.

Go to [Nexus Connector Settings Reference](../../../../harness-ai/use-harness-platform/connectors/artifact-repositories/add-a-nexus-connector/nexus-connector-settings-reference.md) to review the connector's settings and permissions.