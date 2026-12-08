---
title: "add-a-docker-registry-connector"
path: /harness-ai/use-harness-platform/connectors/artifact-repositories/add-a-docker-registry-connector.md
depth: 4
in_degree: 2
out_degree: 6
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to to a Harness project so you can pull container images in a pipeline.
* * *

## Add a Docker Registry connectorDirect link to heading(add-a-docker-registry-connector)

You can add a Docker Registry connector at the project, org, or account scope. This procedure covers the project scope, and the process is the same for org and account. You can also add a Docker Registry connector directly when configuring the artifact source in a service.

Follow the interactive guide below for a step-by-step walkthrough:

Add a Docker Registry connector in Harness

Perform the following steps to add a Docker Registry connector:
1. Open your Harness project.
2. In **Project Settings**, select **Connectors**.
3. Click **New Connector**, then click **Docker Registry**. The Docker Registry settings appear.

### OverviewDirect link to heading(overview)
1. In **Name**, enter a name for the connector. Optionally, add a description and tags. Click **Continue**.

### DetailsDirect link to heading(details)
1. Select a **Provider Type**.
2. Enter the **Docker Registry URL**.
3. In **Authentication**, select one of the following options:
  - **Username and Password**: Enter the **Username** for the account. For **Password**, create a new Harness Encrypted Text secret or use an existing one.
  - **Anonymous \(no credentials required\)**. Click **Continue**.

### Select Connectivity ModeDirect link to heading(select-connectivity-mode)
1. Under **Select Connectivity Mode**, select how you want Harness to connect to Docker:
  - **Connect through Harness Platform**: Use a direct, secure communication between Harness and Docker.
  - **Connect through a Harness Delegate**: Harness communicates with Docker through a Harness Delegate.

### Delegates SetupDirect link to heading(delegates-setup)
1. In **Delegates Setup**, use any delegate or enter [tags](../../../../harness-ai/use-harness-platform/delegates/delegate/manage-delegates/select-delegates-with-selectors.md) for the specific delegates that you want to allow to connect to this connector. Click **Save and Continue**.

### Connection TestDirect link to heading(connection-test)
1. Click **Finish** after the connection test succeeds. The connector is listed in **Connectors**.

### Sample YAMLDirect link to heading(sample-yaml)

The following example shows a YAML for the Docker Registry connector created in this guide.

YAML - Docker Registry connector
* * *

## Next stepsDirect link to heading(next-steps)
- [Connect to the Harness container image registry](../../../../harness-ai/use-harness-platform/connectors/artifact-repositories/add-a-docker-registry-connector/connect-to-harness-container-image-registry-using-docker-connector.md): Use a Docker Registry connector with the Harness Container Image Registry.
- [Connect to IBM Cloud Container Registry](../../../../harness-ai/use-harness-platform/connectors/artifact-repositories/add-a-docker-registry-connector/using-ibm-registry-to-create-a-docker-connector.md): Use a Docker Registry connector with the IBM Cloud Container Registry.

| [Previous Artifactory connector settings reference](../../../../harness-ai/use-harness-platform/connectors/artifact-repositories/add-an-artifactory-connector/artifactory-connector-settings-reference.md) | [Next Docker Registry connector settings reference](../../../../harness-ai/use-harness-platform/connectors/artifact-repositories/add-a-docker-registry-connector/docker-registry-connector-settings-reference.md) |

Last updated 7 days ago

Was this helpful?
```
connector:
 name: your-docker-connector     # Display name for the connector in Harness
 identifier: yourdockerconnector   # Unique ID used in pipelines and API references
 description: ""           # Optional: brief description of this connector
 accountIdentifier: youraccountidentifier # Your Harness account ID
 type: DockerRegistry
 spec:
  dockerRegistryUrl: yourdockerregistryurl # Base URL of your Docker registry (e.g. https://index.docker.io/v2/ for Docker Hub)
  providerType: DockerHub      # Registry provider: DockerHub, Harbor, Quay, Other
  auth:
   type: UsernamePassword      # Authentication method: UsernamePassword or Anonymous
   spec:
    username: username       # Username for the registry account
    passwordRef: password     # Reference to a Harness Encrypted Text secret containing the registry password or access token
  executeOnDelegate: true      # Set to false to connect through the Harness Platform instead of a delegate
  proxy: false            # Set to true if the delegate connects to the registry through an HTTP proxy
  ignoreTestConnection: false    # Set to true to skip the connection test and save the connector anyway
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

You connect Harness to a Docker container registry using a Harness Docker Registry connector. This connector is platform-agnostic and can be used to connect to any Docker container registry, so you can pull container images for use in Harness pipelines.

This topic shows you how to add a Docker Registry connector to Harness.

Go to [Docker Connector Settings Reference](../../../../harness-ai/use-harness-platform/connectors/artifact-repositories/add-a-docker-registry-connector/docker-registry-connector-settings-reference.md) to review settings and permissions.

**AWS and GCP registries**

Harness provides dedicated support for registries in AWS and GCP. Go to [Add an AWS Connector](../../../../harness-ai/use-harness-platform/connectors/cloud-providers/add-aws-connector.md) to connect an AWS registry, or go to [Google Cloud Platform \(GCP\) Connector Settings Reference](../../../../harness-ai/use-harness-platform/connectors/cloud-providers/connect-to-google-cloud-platform-gcp.md) to connect a GCP registry. For Azure ACR, use the steps below.