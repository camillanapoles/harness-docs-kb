---
title: "add-docker-connector"
path: /harness-platform/new-experience/harness-platform-resources/connectors/artifact-repositories/add-docker-connector.md
depth: 5
in_degree: 29
out_degree: 6
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to .
- Which are available: Username and Password, and Anonymous.
- How to and with a Docker connector.

## Before you beginDirect link to heading(before-you-begin)
- **Permissions**: Create and edit permissions on connectors at the scope where you add the connector.
- **Credentials**: If the registry needs authentication, a [Harness secret](../../../../../harness-platform/new-experience/harness-platform-resources/secrets/add-use-text-secrets.md) for the password or personal access token. For Docker Hub and GitHub Container Registry, use a personal access token with **Read, Write, Delete** permissions.
- **Registry permissions**: The registry user needs read permission on all repositories, plus permission to pull images and list images and tags.

Harness is subject to the rate limits of the registry, such as [Docker Hub limits](https://docs.docker.com/docker-hub/download-rate-limit/). To connect to Amazon ECR or Google Artifact Registry, use an or a [GCP connector](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/cloud-providers/add-gcp-connector.md).

## Add a Docker connectorDirect link to heading(add-a-docker-connector)

1

Go to **General Settings** -> **Connectors**.

2

Click **Create connector**, and then select **Docker**.

3

In **Name**, enter a name for the connector. Harness suggests an **Id** based on the name. To change it, click the pencil icon.

4

Select the registry provider card:
- **DockerHub**: Connect to Docker Hub. This card does not need an **Endpoint**.
- **Other**: Connect to a third-party registry. In **Endpoint**, enter the URL that you use for `docker login`. Go to for examples.

5

Optional: Enter the **Username**, and then click **Create or Select** in **Password** to reference a secret. Go to for the details.

6

In **Connection**, set how Harness reaches the registry. **Delegate** is **Off** by default. Turn it on to route traffic through a Harness Delegate. **Secure Tunnel** is **Disabled** by default. To use this connector with Harness Cloud build infrastructure, leave **Delegate** set to **Off**. Go to for the fields.

7

Optional: In **Metadata**, enter a **Description** and **Tags**.

8

Click **Create**. Harness tests the connection and saves the connector.

## Registry endpointsDirect link to heading(registry-endpoints)

For the **Other** provider, the endpoint depends on the registry.

Registry

Endpoint

GitHub Container Registry

The GHCR hostname and namespace, such as `https://ghcr.io/NAMESPACE`. The namespace is the name of a GitHub personal account or organization.

JFrog Artifactory Docker registry

Your JFrog instance URL, such as `https://mycompany.jfrog.io`.

Sonatype Nexus Docker registry

The Nexus instance URL, such as `<nexus-hostname>:<repository-port>` or `<subdomain>.<nexus-hostname>`.

Harbor, Quay, and others

The registry URL that you use for `docker login`, such as `https://registry.company.com`.

Harness ended the life of the Harness-hosted `app.harness` Docker registry on May 15, 2024. Edit any Docker connector that uses it, including the built-in Harness Docker connector \(`account.harnessImage`\), to use `https://registry.hub.docker.com`, the Harness project on Google Artifact Registry, or the Harness Elastic Container Registry public gallery.

## Authentication optionsDirect link to heading(authentication-options)

Harness authenticates with a registry user.

Field

Description

**Username**

The registry username.

**Password**

A Harness secret that holds the password or personal access token.

Leave **Username** and **Password** empty to pull images from public registries. Anonymous access can hit rate limits, such as Docker Hub rate limiting. With a Kubernetes deployment, remove `imagePullSecrets` from the container specification when you use anonymous access.

The Docker connector does not support OpenID Connect \(OIDC\) authentication.

## Connect to Harness Artifact RegistryDirect link to heading(connect-to-harness-artifact-registry)

To use the Docker connector with Harness Artifact Registry, select the **Other** provider and set **Endpoint** to `https://pkg.harness.io/`. Do not include the registry name in the URL, because it causes validation errors. Provide the fully qualified image name in the step configuration, such as `pkg.harness.io/<account-id>/harness/<registry-name>`.

## Pull Harness images with a Docker connectorDirect link to heading(pull-harness-images-with-a-docker-connector)

By default, Harness CI pulls the images that it needs from public registries, such as the [Harness project on GAR](https://us-docker.pkg.dev/gar-prod-setup/harness-public/harness/delegate), the [Harness ECR public gallery](https://gallery.ecr.aws/harness), and Docker Hub. The built-in **Harness Docker Connector** \(Id: `harnessImage`\) controls this behavior for your account. Use the following options to change it.

**RATE LIMITING**

To prevent rate limiting or throttling issues when pulling images, configure the built-in Harness Image Docker connector to use credentials instead of anonymous access, and pull images from GAR or ECR instead of Docker Hub.

If you use anonymous access on Harness Cloud build infrastructure, use GAR to avoid the ECR Public anonymous pull limit. ECR Public enforces this limit per source IP, and Harness Cloud runners run on GCP, so anonymous ECR pulls see the same limit as any other anonymous caller. This limit does not apply to credentialed ECR access.

### Configure Harness to always use credentials to pull Harness imagesDirect link to heading(configure-harness-to-always-use-credentials-to-pull-harness-images)

If your organization security policies do not allow anonymous connections to public image repositories, configure Harness to always use credentials to pull Harness images. This option changes the behavior for your entire account by editing the built-in **Harness Docker Connector**.

If you do not want to change the behavior for your entire account, go to .

Go to **Account Settings** -> **Connectors**, and then open the **Harness Docker Connector** \(Id: `harnessImage`\).

If there is no connector with the `harnessImage` identifier in your account, create a Docker connector with the exact **Id** of `harnessImage`. Harness gives precedence to the connector with the `harnessImage` identifier and uses it to pull the images.

Select the registry that provides the images:
- To pull [Harness images from GAR](https://us-docker.pkg.dev/gar-prod-setup/harness-public/harness/delegate), select the **Other** provider, and then enter `https://us-docker.pkg.dev/gar-prod-setup/harness-public` as the **Endpoint**.
- To pull [Harness images from ECR](https://gallery.ecr.aws/harness), select the **Other** provider, and then enter `https://public.ecr.aws/harness` as the **Endpoint**.
- To pull images from Docker Hub, select the **DockerHub** provider.

Enter the **Username**, and then reference a secret that contains a token for the registry in **Password**. The token needs **Read, Write, Delete** permissions.

Configure **Connection**. If you plan to use this connector with [Harness Cloud build infrastructure](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/set-up-build-infrastructure/use-harness-cloud-build-infrastructure.md), leave **Delegate** set to **Off** so the connector connects through the Harness Platform.

Save the connector and wait for the connection test to run. If the test fails, make sure the credentials are configured correctly and that the token has the necessary permissions.

### Use credentials to pull Harness images for specific stagesDirect link to heading(use-credentials-to-pull-harness-images-for-specific-stages)

To override the Harness image pull behavior in individual build stages, create a dedicated Docker connector and select it in those stages. This is useful when the build infrastructure cannot anonymously access the public repository, for example, when the infrastructure runs in a private cloud.

Create a Docker connector at the account scope, as described in . Although you select the connector at the stage scope, you must create it at the account scope.

For the registry, use the GAR, ECR, or Docker Hub values from , and provide a username and token with **Read, Write, Delete** permissions.

In the build stage, go to the , and then select your Docker connector in **Override Image Connector**. When the pipeline runs, Harness uses the connector to download the Harness images.

### Pull Harness images from a private registryDirect link to heading(pull-harness-images-from-a-private-registry)

Harness CI images are stored in a public container registry. If you do not want to pull the images directly from the public registry, you can download the images that you need, perform any necessary security checks, upload them to your private registry, and then configure your CI pipelines to pull the Harness CI images from your private registry.

Download the images that you need from the [Harness project on GAR](https://us-docker.pkg.dev/gar-prod-setup/harness-public/harness/delegate) or the [Harness ECR public gallery](https://gallery.ecr.aws/harness). Perform any tests or validations that your security policies require, and then store the images in your private registry.

Do not change the image names in your private registry. The image names must match the names that Harness specifies.

Recommended: . This is especially important if your registry automatically downloads the latest images from the public Harness registry. It ensures that your pipelines use image versions that you have validated. You must update this specification when you want to adopt a new version of an image.

Create a Docker connector at the account scope that connects to your private registry. Select the **Other** provider, enter the path of your container registry in **Endpoint**, and provide a username and token with **Read, Write, Delete** permissions.

In each build stage that pulls from your private registry, go to the , and then select your Docker connector in **Override Image Connector**. When the pipeline runs, Harness uses the connector to download the images from your private registry.

### Connector selection hierarchyDirect link to heading(connector-selection-hierarchy)

When Harness selects the connector to pull images, it follows this hierarchy:
1. A connector specified at the stage level, such as when you or .
2. If there is no stage-level connector, the account-level Harness Image connector \(Id: `account.harnessImage`\). It uses anonymous access by default, or you can .

## Next stepsDirect link to heading(next-steps)
- [Create and manage connectors](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/manage.md): Test, edit, and delete connectors.
- [Add an Artifactory connector](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/artifact-repositories/add-artifactory-connector.md): Connect to JFrog Artifactory.

| [Previous Add an Artifactory connector](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/artifact-repositories/add-artifactory-connector.md) | [Next Add a Nexus connector](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/artifact-repositories/add-nexus-connector.md) |

Last updated 6 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

A Docker connector lets Harness access a container registry. Use it to connect to Docker Hub, Harbor, Quay, GitHub Container Registry, and other Docker V2 compliant registries.