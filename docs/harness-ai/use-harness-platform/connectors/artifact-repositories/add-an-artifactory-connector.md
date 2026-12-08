---
title: "add-an-artifactory-connector"
path: /harness-ai/use-harness-platform/connectors/artifact-repositories/add-an-artifactory-connector.md
depth: 4
in_degree: 3
out_degree: 4
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to to a Harness project so you can pull artifacts in a pipeline.
* * *

## Add an Artifactory connectorDirect link to heading(add-an-artifactory-connector)

You can add an Artifactory connector at the project, org, or account scope. This procedure covers the project scope, and the process is the same for org and account. You can also add an Artifactory connector directly when configuring the Artifactory artifact source in a service.

Follow the interactive guide below for a step-by-step walkthrough:

Add an Artifactory connector in Harness

Perform the following steps to add an Artifactory connector:
1. Open your Harness project.
2. In **Project Settings**, select **Connectors**.
3. Click **New Connector**, then click **Artifactory**. The Artifactory Repository settings appear.

### OverviewDirect link to heading(overview)
1. In **Name**, enter a name for the connector. Optionally, add a description and tags. Click **Continue**.

### DetailsDirect link to heading(details)
1. Enter the **Artifactory Repository URL**.
2. In **Authentication**, select one of the following options:
  - **Username and Password**: Enter the **Username** for the account. For **Password**, create a new Harness Encrypted Text secret or use an existing one.
  - **Anonymous \(no credentials required\)**.
  - **OIDC Authentication**: Enter the provider name configured in your JFrog Artifactory instance. Optionally, add the audience value, and JFrog project key if your Artifactory resources are scoped to a specific project. Click **Continue**.

### Select Connectivity ModeDirect link to heading(select-connectivity-mode)
1. Under **Select Connectivity Mode**, select how you want Harness to connect to Artifactory:
  - **Connect through Harness Platform**: Use a direct, secure communication between Harness and Artifactory.
  - **Connect through a Harness Delegate**: Harness communicates with Artifactory through a Harness Delegate.

### Delegates SetupDirect link to heading(delegates-setup)
1. In **Delegates Setup**, use any delegate or enter [tags](../../../../harness-ai/use-harness-platform/delegates/delegate/manage-delegates/select-delegates-with-selectors.md) for the specific delegates that you want to allow to connect to this connector. Click **Save and Continue**.

### Test ConnectionDirect link to heading(test-connection)
1. Click **Finish** after the connection test succeeds. The connector is listed in **Connectors**.

### Sample YAMLDirect link to heading(sample-yaml)

YAML - Artifactory connector
* * *

## Next stepsDirect link to heading(next-steps)
- [Use delegate selectors](../../../../harness-ai/use-harness-platform/delegates/delegate/manage-delegates/select-delegates-with-selectors.md): control which delegates can connect to this connector.
- [Add a secret manager](../../../../harness-ai/troubleshooting-and-resources/tutorials/add-secrets-manager.md): store connector credentials in a secret manager.

| [Previous Add a Jenkins connector](../../../../harness-ai/use-harness-platform/connectors/artifact-repositories/add-a-jenkins-connector.md) | [Next Artifactory connector settings reference](../../../../harness-ai/use-harness-platform/connectors/artifact-repositories/add-an-artifactory-connector/artifactory-connector-settings-reference.md) |

Last updated 7 days ago

Was this helpful?
```
connector:
 name: your-artifactory-connector       # Display name for the connector in Harness
 identifier: yourartifactoryconnector     # Unique ID used in pipelines and API references
 description: ""             # Optional: brief description of this connector
 accountIdentifier: youraccountidentifier # Your Harness account ID
 type: Artifactory
 spec:
  artifactoryServerUrl: yourartifactoryurl # Base URL of your Artifactory instance (e.g. https://mycompany.jfrog.io/artifactory)
  auth:
   type: OidcAuthentication      # Authentication method: OidcAuthentication, UsernamePassword, or Anonymous
   spec:
    providerName: testprovider    # OIDC provider name configured in your Artifactory instance
  executeOnDelegate: true        # Set to false to connect through the Harness Platform instead of a delegate
  proxy: false             # Set to true if the delegate connects to Artifactory through an HTTP proxy
  ignoreTestConnection: false      # Set to true to skip the connection test and save the connector anyway
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

You connect Harness to Artifactory using a Harness Artifactory connector. This connector allows you to pull artifacts stored in your Artifactory repository for use in Harness pipelines.

This topic shows you how to add an Artifactory connector to Harness.

Go to [Artifactory Connector Settings Reference](../../../../harness-ai/use-harness-platform/connectors/artifact-repositories/add-an-artifactory-connector/artifactory-connector-settings-reference.md) to review settings and permissions.