---
title: "add-an-http-helm-repo-connector"
path: /harness-ai/use-harness-platform/connectors/artifact-repositories/add-an-http-helm-repo-connector.md
depth: 4
in_degree: 5
out_degree: 7
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to to a Harness project so you can pull Helm charts in a pipeline.
* * *

## Add an HTTP Helm connectorDirect link to heading(add-an-http-helm-connector)

You can add an HTTP Helm connector at the project, org, or account scope. This procedure covers the project scope, and the process is the same for org and account. You can also add an HTTP Helm connector directly when configuring a Helm chart manifest in a service.

Follow the interactive guide below for a step-by-step walkthrough:

Add an HTTP Helm connector in Harness

Perform the following steps to add an HTTP Helm Repo connector:
1. Open your Harness project.
2. In **Project Settings**, select **Connectors**.
3. Click **New Connector**, then click **HTTP Helm Repo**. The HTTP Helm Repo settings appear.

### OverviewDirect link to heading(overview)

Name the connector.
1. In **Name**, enter a name for the connector. Optionally, add a description and tags. Click **Continue**.

### DetailsDirect link to heading(details)

Configure the connection details for the HTTP Helm repository.
1. Enter the **Helm Repository URL**.
2. In **Authentication**, select one of the following options:
  - **Username and Password**: Enter the **Username** for the account. For **Password**, create a new Harness Encrypted Text secret or use an existing one.
  - **Anonymous \(no credentials required\)**. Click **Continue**.

### Delegates setupDirect link to heading(delegates-setup)

Select which delegates can use this connector.
1. In **Delegates Setup**, use any delegate or enter [tags](../../../../harness-ai/use-harness-platform/delegates/delegate/manage-delegates/select-delegates-with-selectors.md) for the specific delegates that you want to allow to connect to this connector. Click **Save and Continue**.

### Test connectionDirect link to heading(test-connection)

Verify that Harness can connect using the settings you entered.
1. Click **Finish** after the connection test succeeds. The connector is listed in **Connectors**.

### Sample YAMLDirect link to heading(sample-yaml)

The following example shows a YAML for the HTTP Helm Repo connector created in this guide.

YAML - HTTP Helm Repo connector
* * *

## Next stepsDirect link to heading(next-steps)
- [Artifact repository connectors](../../../../harness-ai/use-harness-platform/connectors/artifact-repositories/artifact-repositories-connectors-overview.md): learn about the other artifact repository connectors Harness supports.
- [Connect to an OCI Helm registry](../../../../harness-ai/use-harness-platform/connectors/artifact-repositories/add-an-oci-helm-registry-connector.md): connect to a Helm chart repository hosted on an OCI-compliant registry instead of an HTTP server.
- [Deploy Helm Charts](../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/helm/deploy-helm-charts.md): use the Helm charts pulled by this connector as manifests in a pipeline.
- [Use delegate selectors](../../../../harness-ai/use-harness-platform/delegates/delegate/manage-delegates/select-delegates-with-selectors.md): control which delegates can connect to this connector.
- [Add a secret manager](../../../../harness-ai/troubleshooting-and-resources/tutorials/add-secrets-manager.md): store connector credentials in a secret manager.

| [Previous Connect to IBM cloud container registry](../../../../harness-ai/use-harness-platform/connectors/artifact-repositories/add-a-docker-registry-connector/using-ibm-registry-to-create-a-docker-connector.md) | [Next HTTP Helm repository connector settings reference](../../../../harness-ai/use-harness-platform/connectors/artifact-repositories/add-an-http-helm-repo-connector/http-helm-repo-connector-settings-reference.md) |

Last updated 5 days ago

Was this helpful?
```
connector:
 name: your-helm-connector          # Display name for the connector in Harness
 identifier: yourhelmconnector       # Unique ID used in pipelines and API references
 description: ""           # Optional: brief description of this connector
 accountIdentifier: youraccountidentifier # Your Harness account ID
 type: HttpHelmRepo
 spec:
  helmRepoUrl: yourhelmrepourl   # Base URL of your HTTP Helm repository (e.g. https://charts.example.com)
  auth:
   type: Anonymous         # Authentication method: Anonymous or UsernamePassword
  ignoreTestConnection: false    # Set to true to skip the connection test and save the connector anyway
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

You connect Harness to an HTTP Helm repository using a Harness HTTP Helm connector. This connector allows you to pull Helm charts from your repository for use as manifests in Harness pipelines.

This topic shows you how to add an HTTP Helm connector to Harness. For details on settings and permissions, go to [HTTP Helm repository connector settings reference](../../../../harness-ai/use-harness-platform/connectors/artifact-repositories/add-an-http-helm-repo-connector/http-helm-repo-connector-settings-reference.md).

**Helm charts use the Manifests section**

Since Harness lets you use the `<+artifact.image>` expression in your Helm Chart Values YAML files, Helm charts are added to a service's **Manifests** section, not its **Artifacts** section. If you use that expression, Harness pulls the image you add to the service's **Artifacts** section. Go to [Deploy Helm Charts](../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/helm/deploy-helm-charts.md) to learn how to deploy Helm charts using this expression.