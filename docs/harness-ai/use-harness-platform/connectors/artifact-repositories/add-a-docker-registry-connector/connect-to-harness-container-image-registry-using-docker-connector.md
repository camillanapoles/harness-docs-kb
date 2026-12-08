---
title: "connect-to-harness-container-image-registry-using-docker-connector"
path: /harness-ai/use-harness-platform/connectors/artifact-repositories/add-a-docker-registry-connector/connect-to-harness-container-image-registry-using-docker-connector.md
depth: 5
in_degree: 6
out_degree: 7
images_b64: 1
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to .
- How to .
- How to .
- How to .
* * *

## Before you beginDirect link to heading(before-you-begin)

Confirm the following before you configure how Harness pulls its container images:
- **Permissions**: To configure any of the options in this topic, you need [permissions](../../../../../harness-ai/use-harness-platform/platform-access-control/permissions-reference.md) to create, edit, and view connectors at the account .

**Rate limiting**

To prevent rate limiting or throttling issues when pulling images, configure the built-in Harness Image Docker connector to use credentials \(instead of anonymous access\) and pull images from GAR or ECR \(instead of Docker Hub\). For instructions, go to .

If you use anonymous access on Harness Cloud build infrastructure, use GAR to avoid ECR Public's anonymous pull limit. Public ECR enforces this limit per source IP, and Harness Cloud runners run on GCP, so anonymous ECR pulls see the same limit as any other anonymous caller. This limit does not apply to credentialed ECR access. Go to for details.
* * *

## Which option do you need?Direct link to heading(which-option-do-you-need)

Use the following table to match your situation to the option that addresses it:

Situation

Scope of change

Go to

Hitting Docker Hub rate limits and want to stay anonymous

Account-wide

Security policy disallows anonymous pulls entirely

Only one build infrastructure/stage cannot pull anonymously \(e.g., private cloud\)

Single stage

Need full control over image provenance, or air-gapped environment

All four options are built on the same underlying action: **create or edit a Docker connector.** The steps below cover that shared procedure once. Each option after it only calls out what is different \(registry URL, auth type, and where the connector lives\).

## Create or edit a Docker connectorDirect link to heading(create-or-edit-a-docker-connector)

Use this procedure for any of the four options. Where a step differs by option, it is called out inline in that option's section below.
1. Go to your Harness Account.
2. In **Account Settings**, under Account-level resources, select **Connectors**.
3. Do one of the following:
  - **Edit the built-in connector**: Select the connector with Id `harnessImage`. Harness gives this Id precedence for pulling its own images.
  - **Create a new connector**: If the connector with Id `harnessImage` does not exist, create a new Docker connector with the exact Id.
4. Click **Edit details**.

### OverviewDirect link to heading(overview)
1. Click **Continue** to go to the **Details** settings.

### DetailsDirect link to heading(details)
1. Select a **Provider Type**, and enter the **Docker Registry URL** \(see the option-specific table below\).
2. In **Authentication**, select one of the following options:
  - **Username and Password**: Enter the **Username** for the account. For **Password**, create a new Harness Encrypted Text secret or use an existing one.
  - **Anonymous \(no credentials required\)**. For more details, see the option-specific table below. Click **Continue**.

### Select Connectivity ModeDirect link to heading(select-connectivity-mode)
1. Under **Select Connectivity Mode**, select how you want Harness to connect to Docker:
  - **Connect through Harness Platform**: Use a direct, secure communication between Harness and Docker.
  - **Connect through a Harness Delegate**: Harness communicates with Docker through a Harness Delegate.

### Delegates SetupDirect link to heading(delegates-setup)
1. In **Delegates Setup**, use any delegate or enter [tags](../../../../../harness-ai/use-harness-platform/delegates/delegate/manage-delegates/select-delegates-with-selectors.md) for the specific delegates that you want to allow to connect to this connector. Click **Save and Continue**.

### Connection TestDirect link to heading(connection-test)
1. Click **Finish** after the connection test succeeds. The connector is listed in **Connectors**.

## Pull images anonymously from GAR or ECRDirect link to heading(pull-images-anonymously-from-gar-or-ecr)

By default, Harness pulls Harness images from GAR with anonymous access. You can also pull Harness images with anonymous access from GAR or ECR. This option changes the behavior for your entire account by editing the configuration of the built-in **Harness Docker Connector**. This is useful if you experience rate limiting issues when pulling from Docker Hub.

**ECR does not avoid rate limiting on Harness Cloud**

If you use [Harness Cloud build infrastructure](../../../../../continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/use-harness-cloud-build-infrastructure.md), switching anonymous access to ECR does not resolve rate limiting. Public ECR enforces its own fixed anonymous pull limit per source IP, and Harness Cloud runners run on GCP, so they receive no AWS-side preferential treatment and hit the same limit as any other anonymous caller. GAR is the only anonymous option that avoids this limit on Harness Cloud.

If you do not want to change the behavior for your entire account, follow the steps in to modify the behavior for specific stages only.

Follow the steps in , using the following configurations:
- For **Provider Type**:
 - To pull [Harness images from GAR](https://us-docker.pkg.dev/gar-prod-setup/harness-public/harness/delegate): **Other \(Docker V2 compliant\)**.
 - To pull [Harness images from ECR](https://gallery.ecr.aws/harness): **Other \(Docker V2 compliant\)**.
 - To revert back to Docker Hub: **Docker Hub**.
- For **Docker Registry URL**:
 - To pull [Harness images from GAR](https://us-docker.pkg.dev/gar-prod-setup/harness-public/harness/delegate): `https://us-docker.pkg.dev/gar-prod-setup/harness-public`.
 - To pull [Harness images from ECR](https://gallery.ecr.aws/harness): `https://public.ecr.aws/harness`.
 - To revert back to Docker Hub: `https://registry.hub.docker.com`.

**Anonymous access to public Docker registries**

Harness now supports anonymous access to all public Docker registries, including Amazon ECR and Artifactory Public. You can now pull images without requiring authentication. If you use Harness Cloud build infrastructure, go to to understand rate limiting behavior before choosing a registry.

## Configure Harness to always use credentials to pull Harness imagesDirect link to heading(configure-harness-to-always-use-credentials-to-pull-harness-images)

If you do not want to connect anonymously, you can configure Harness to always use credentials, instead of anonymous access, to pull the Harness images. This option changes the behavior for your entire account by editing the credentials of the built-in **Harness Docker Connector**. This is useful if your organization's security policies do not allow anonymous connections to public image repos.

If you do not want to change the behavior for your entire account, you can .
- For **Provider Type**:
 - To pull [Harness images from GAR](https://us-docker.pkg.dev/gar-prod-setup/harness-public/harness/delegate): **Other \(Docker V2 compliant\)**.
 - To pull [Harness images from ECR](https://gallery.ecr.aws/harness): **Other \(Docker V2 compliant\)**.
 - To revert back to Docker Hub: **Docker Hub**.
- For **Docker Registry URL**:
 - To pull [Harness images from GAR](https://us-docker.pkg.dev/gar-prod-setup/harness-public/harness/delegate): `https://us-docker.pkg.dev/gar-prod-setup/harness-public`.
 - To pull [Harness images from ECR](https://gallery.ecr.aws/harness): `https://public.ecr.aws/harness`.
 - To revert back to Docker Hub: `https://registry.hub.docker.com`.
- For **Authentication**, select **Username and Password**.
 - Enter your **Username**.
 - For **Password**, select or create a Harness secret to store the access token for your repository. The token needs **Read, Write, and Delete** permissions.

## Use credentials to pull Harness images for specific stagesDirect link to heading(use-credentials-to-pull-harness-images-for-specific-stages)

If you do not want to connect anonymously, you can configure Harness to use credentials, instead of anonymous access, to pull the Harness images for specific stages in your pipelines. This option lets you override the Harness image pull behavior in individual by creating a dedicated [Docker connector](../../../../../harness-ai/use-harness-platform/connectors/artifact-repositories/add-a-docker-registry-connector/docker-registry-connector-settings-reference.md) you can use for these specific use cases. This is useful when the delegate for that stage's build infrastructure cannot anonymously access the public repo. For example, if the build infrastructure is running in a private cloud.

If you want to change the behavior for your entire account, you can .

In the **Build** stage, where you want to use your Docker connector, go to the , and select your Docker connector in the **Override Image Connector** field.

## Pull Harness images from a private registryDirect link to heading(pull-harness-images-from-a-private-registry)

Harness CI images are stored in a public container registry. If you do not want to pull the images directly from the public registry, you can download the images you need, perform any necessary security checks, upload them to your private registry, and then configure your CI pipelines to pull the Harness CI images from your private registry.

You can also [use a private registry for STO scanner images](../../../../../security-testing-orchestration/troubleshooting-and-resources/sto-use-cases/set-up-sto-pipelines/configure-pipeline-to-use-sto-images-from-private-registry.md).

### Download Harness images to your registryDirect link to heading(download-harness-images-to-your-registry)
1. Download the images you need from the [Harness project on GAR](https://us-docker.pkg.dev/gar-prod-setup/harness-public/harness/delegate) or the [Harness ECR public gallery](https://gallery.ecr.aws/harness), perform any tests or validations necessary for your organization's security policies, and then store the images in your private registry.
Do not change the image names in your private registry. The image names must match the names specified by Harness.
2. **Recommended**: . This is recommended especially if your registry automatically downloads the latest images from the public Harness registry. This ensures your pipelines use specific image versions that you have validated, rather than automatically using the latest version. You must update this specification when you want to adopt a new version of an image.

### Create a Docker connector for your registryDirect link to heading(create-a-docker-connector-for-your-registry)
- For **Provider Type**, select **Other \(Docker V2 compliant\)**.
- For **Docker Registry URL**, enter the path for your container registry.
- For **Authentication**, select **Username and Password**.
 - Enter your **Username**.
 - For **Password**, select or create a Harness secret to store the access token for your repository. The token needs **Read, Write, and Delete** permissions.

Configure your pipelines to download Harness images from your private registry. In each **Build** stage where you want to pull from your private registry, go to the , and select your Docker connector in the **Override Image Connector** field.

When the pipeline runs, Harness will use the specified connector to download images from your private registry.

![][img-1]

Override Image Connector field in the Build stage Infrastructure settings

### Authentication considerations for Amazon ECR private repositoriesDirect link to heading(authentication-considerations-for-amazon-ecr-private-repositories)

You can configure a Docker connector in Harness to authenticate and pull images from your private registry. You can either create your own Docker connector or use the built-in account-level Harness Docker connector \(`harnessImage`\). When configuring a Docker connector to access an Amazon ECR private repository, you must provide a username and password for authentication. According to [AWS documentation](https://docs.aws.amazon.com/AmazonECR/latest/userguide/registry_auth.md#registry-auth-token), the authentication token obtained via the `aws ecr get-login-password` command is valid for 12 hours. Therefore, to maintain uninterrupted access, you need to update the connector with a new token every 12 hours. This requirement applies only to private ECR repositories. For public ECR repositories, you can configure the connector to use anonymous access, which does not require token-based authentication.

## Connector selection hierarchyDirect link to heading(connector-selection-hierarchy)

When selecting the connector to use to pull images, Harness follows this hierarchy:
1. Check for a connector specified at the stage level, such as when or .
2. If there is no stage-level connector, use the account-level Harness Image connector \(ID: `account.harnessImage`\), which can use the default anonymous access configuration or you can configure it to .

## End of life notice: app.harness Docker registryDirect link to heading(end-of-life-notice-appharness-docker-registry)

[Harness images](../../../../../continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/harness-ci.md) are available on Docker Hub, the [Harness project on GAR](https://us-docker.pkg.dev/gar-prod-setup/harness-public/harness/delegate), and the [Harness ECR public gallery](https://gallery.ecr.aws/harness). In a continuation of this effort, and to improve stability when pulling Harness-required images, Harness deprecated the Harness-hosted `app.harness` Docker registry effective 15 Feb 2024. The registry end point will be end of life on 15 May 2024.

The end of life could impact you if:
- Your built-in Harness Docker connector \(`account.harnessImage`\) is configured to use the `app.harness` Docker registry. To avoid errors when the deprecation takes place, modify the target image registry by following the steps in .
- You , and you are currently pulling the latest images from the `app.harness` Docker registry. To avoid errors post end of life, make sure you are pulling images from the [Harness project on GAR](https://us-docker.pkg.dev/gar-prod-setup/harness-public/harness/delegate) or the [Harness ECR public gallery](https://gallery.ecr.aws/harness).
- You have other Docker connectors configured to the `app.harness` Docker registry. Edit these connectors to use `https://registry.hub.docker.com` instead.

### Sample YAMLDirect link to heading(sample-yaml)

The following example shows the complete YAML for the connector created in this guide, that uses your credentials to pull Harness images from ECR.

YAML - Docker ECR connector

## Troubleshoot Harness imagesDirect link to heading(troubleshoot-harness-images)

Go to the [CI Knowledge Base](../../../../../continuous-integration/troubleshooting-and-resources/ci-articles-and-faqs/continuous-integration-faqs.md) for questions and issues related to Harness-required images, connectors, and pipeline initialization, such as:
* * *

## Next stepsDirect link to heading(next-steps)
- [Docker Connector Settings Reference](../../../../../harness-ai/use-harness-platform/connectors/artifact-repositories/add-a-docker-registry-connector/docker-registry-connector-settings-reference.md): review all available settings for a Docker connector.
- [Use delegate selectors](../../../../../harness-ai/use-harness-platform/delegates/delegate/manage-delegates/select-delegates-with-selectors.md): control which delegates can connect to a Docker connector.

| [Previous Docker Registry connector settings reference](../../../../../harness-ai/use-harness-platform/connectors/artifact-repositories/add-a-docker-registry-connector/docker-registry-connector-settings-reference.md) | [Next Connect to IBM cloud container registry](../../../../../harness-ai/use-harness-platform/connectors/artifact-repositories/add-a-docker-registry-connector/using-ibm-registry-to-create-a-docker-connector.md) |

Last updated 7 days ago

Was this helpful?
```
When the pipeline runs, Harness will use the specified connector to download Harness images.

![Override Image Connector field in the Build stage Infrastructure settings](../../../.gitbook/assets/connect-to-harness-container-image-registry-using-docker-connector-49.png)
```
```
connector:
 name: your-docker-ecr-connector   # Display name for the connector in Harness
 identifier: yourdockerecrconnector  # Unique ID used in pipelines and API references; use "harnessImage" to override the built-in connector
 description: ""           # Optional: brief description of this connector
 accountIdentifier: youraccountidentifier # Your Harness account ID
 orgIdentifier: default        # Org where this connector is created; use "default" for the default org
 projectIdentifier: yourprojectidentifier # Project where this connector is created
 type: DockerRegistry
 spec:
  dockerRegistryUrl: yourdockerregistryurl # Registry URL: https://public.ecr.aws/harness (ECR), https://us-docker.pkg.dev/gar-prod-setup/harness-public (GAR), or your private registry URL
  providerType: Other        # Provider type: DockerHub, or Other (Docker V2 compliant) for GAR, ECR, and private registries
  auth:
   type: UsernamePassword      # Authentication method: UsernamePassword or Anonymous
   spec:
    username: username       # Username for the registry; use "AWS" for ECR or "_json_key_base64" for GCR with a JSON key
    passwordRef: password     # Reference to a Harness Encrypted Text secret containing the registry password or access token (note: ECR tokens expire every 12 hours)
  delegateSelectors:
   - your-delegate-selector     # Tag of the delegate that runs operations for this connector
  executeOnDelegate: true      # Set to false to connect through the Harness Platform instead of a delegate
  proxy: false            # Set to true if the delegate connects to the registry through an HTTP proxy
  ignoreTestConnection: false    # Set to true to skip the connection test and save the connector anyway
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

When you run a Harness pipeline, the Harness Delegate makes an anonymous outbound connection, through a [Docker connector](../../../../../harness-ai/use-harness-platform/connectors/artifact-repositories/add-a-docker-registry-connector/docker-registry-connector-settings-reference.md), to pull the required Harness images used for backend processes, such as [Harness CI images](../../../../../continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/harness-ci.md), from the public registry where they are stored.

By default, Harness uses the built-in Harness Image Docker connector \(Id: `harnessImage`\) with anonymous access to pull these images from a public Docker Hub container registry. This topic shows you four ways to modify that default behavior.

<!-- BASE64_IMAGES_START -->
[img-1]: data:image/png;base64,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
