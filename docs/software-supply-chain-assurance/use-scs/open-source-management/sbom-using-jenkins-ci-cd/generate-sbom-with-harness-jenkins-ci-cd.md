---
title: "generate-sbom-with-harness-jenkins-ci-cd"
path: /software-supply-chain-assurance/use-scs/open-source-management/sbom-using-jenkins-ci-cd/generate-sbom-with-harness-jenkins-ci-cd.md
depth: 4
in_degree: 5
out_degree: 5
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-will-you-learn-in-this-topic)

By the end of this topic, you will be able to:
- Set up Harness Jenkins CI/CD integration for SBOM generation from your SCS project.
- Configure SBOM generation in your Jenkins pipeline for supported artifacts.
- Specify the target artifact and configure the SBOM generation settings in your Jenkinsfile.
- Generate CycloneDX SBOMs and attest them during Jenkins pipeline execution to establish their authenticity and integrity.

## Before you beginDirect link to heading(before-you-begin)

Make a note of the following before you proceed with generating an SBOM using Jenkins CI/CD:
- Understand how to create Harness API keys using Personal API Keys or Service Account API Keys. Go to [Manage API Keys](../../../../harness-platform/use-harness-platform/automation/api/manage-api-keys.md) and to create either key type.
- If you are using key-based or Secret Manager signing or verification, create or configure a Cosign key pair before configuring the pipeline. Go to [Quickstart Signing and Verifying with Cosign](https://docs.sigstore.dev/quickstart/quickstart-cosign/#quickstart-signing-and-verifying-with-cosign) to understand how to generate a local key pair or create one using a supported KMS provider. The key should be generated using Cosign of type `ecdsa-P256`. You do not need to install Cosign separately on your Jenkins agent if you are using the Harness SCS container image, which includes Cosign.
- If you plan to use Secret Manager attestation, store your signing key in a supported secret manager. Currently, Harness supports HashiCorp Vault. For Jenkins, configure the required key reference and Vault address using Jenkins credentials, and map them to the pipeline environment variables `KMS_KEY` and `VAULT_ADDR`, respectively. You do not need to configure a Harness Secret Manager connector. Go to [Add a HashiCorp Vault secret manager](../../../../harness-platform/use-harness-platform/secrets/secrets-management/add-a-hashicorp-vault-secret-manager.md) to configure HashiCorp Vault.
- Ensure Docker is installed and configured in your environment to run Jenkins.
- Install the [Docker Pipeline plugin](https://plugins.jenkins.io/docker-workflow/) to run Harness SCS container images as steps in your Jenkins pipeline. Go to [Managing Plugins](https://www.jenkins.io/doc/book/managing/plugins/) to understand how to install plugins in Jenkins.
- If you plan to use keyless SBOM attestation, install the [OpenID Connect Provider Plugin](https://plugins.jenkins.io/oidc-provider/) to enable Jenkins to provide an OpenID Connect \(OIDC\) identity token for signing the generated SBOM. Go to [Managing Plugins](https://www.jenkins.io/doc/book/managing/plugins/) to understand how to install plugins in Jenkins.

## Understand SBOM generation with Harness Jenkins CI/CDDirect link to heading(understand-sbom-generation-with-harness-jenkins-ci-cd)

Harness SCS integrates with Jenkins by running containerized Harness SCS images as steps within your existing Jenkins pipeline. This enables you to automate SBOM generation and attestation within your Jenkins workflow without a dedicated Harness Jenkins plugin.

The SBOM generation capability creates an SBOM for your application during pipeline execution. The generated SBOM is uploaded to the SCS module, where you can review the software components included in your application. This helps you identify software dependencies, investigate vulnerabilities, review license information, and maintain visibility into your software supply chain.

You can also attest the generated SBOM to establish its authenticity and integrity. Harness Jenkins CI/CD supports **keyless, key-based, and Secret Manager attestation** methods. With keyless attestation, SCS uses an OpenID Connect \(OIDC\) identity, provided by the Jenkins OpenID Connect Provider Plugin, to obtain a signing certificate from Fulcio and sign the SBOM, eliminating the need for long-lived signing keys. With key-based attestation, SCS uses a cryptographic key that you manage through your preferred key management solution. With Secret Manager attestation, SCS uses a signing key stored in a supported secret manager.

Why use it?

When to use it?

How can you leverage it?

Generate an inventory of the software components used in your application.

When you want to automatically generate an SBOM as part of your Jenkins pipeline.

Use the generated SBOM to gain visibility into software dependencies, identify vulnerabilities, review license information, attest SBOMs, and support governance and compliance initiatives.

## Set up Harness Jenkins CI/CDDirect link to heading(set-up-harness-jenkins-ci-cd)

Before configuring SBOM generation in your Jenkins pipeline, set up Harness Jenkins CI/CD from your SCS project. The setup guides you through generating or selecting a Harness API key and provides a Jenkins pipeline snippet with your Harness account URL, account ID, organization ID, and project ID already populated. It also includes placeholders for Jenkins credentials and SBOM generation settings. Copy the snippet into your Jenkinsfile and update the remaining configuration values as needed.

To set up Harness Jenkins CI/CD, complete the following steps:
1. Navigate to the **Integrations** page under the **Manage** section from the sidebar navigation of your SCS account.
2. Click the `Add Integration` button to go to the **Configure Integration** page. Alternatively, you can access this page by clicking **Get Started > Get Started** from the sidebar navigation of your SCS account.
3. Scroll down to the Jenkins collapsible and click it to expand.
4. Click the `Configure` button under **Configure Jenkins CI/CD in your pipeline to generate SBOM and SLSA, and sign artifacts** to open the **Configure Integration** page, where the Artifact Security feature cards are displayed.
5. Click the **Generate SBOM** card to open the **SBOM Generation** sidepanel.
6. Click the `Go to Key Generation` button to create the Harness API key required to configure Harness Jenkins CI/CD.
  - Select **Using Service Account** from the dropdown to create the API key using a service account. Go to to create the key.
  - Select **Using Personal Account** from the dropdown to create a personal API key. Personal API keys are created at the account level and inherit the permissions assigned to your user account. Go to [Manage API Keys](../../../../harness-platform/use-harness-platform/automation/api/add-and-manage-api-keys.md) to create a personal API key.
7. Click **Copy** in the upper-right corner of the code block to copy the generated Jenkins CI/CD configuration, and then paste it into your Jenkinsfile.

## Configure SBOM generation in Jenkins CI/CDDirect link to heading(configure-sbom-generation-in-jenkins-ci-cd)

After setting up Harness Jenkins CI/CD, configure SBOM generation in your Jenkinsfile using the generated pipeline snippet. Add the required Jenkins credentials, configure the pipeline environment variables and SBOM generation settings, and run the pipeline. During pipeline execution, the Harness SCS container image analyzes the specified artifact, generates an SBOM, and uploads it to the SCS module. Configure the attestation settings in the pipeline to attest the generated SBOM.

Complete the following steps to configure SBOM generation:
1.
2.
3.
4.
5.
6.
7.

### Step 1: Add the required Jenkins variablesDirect link to heading(step-1-add-the-required-jenkins-variables)

Before configuring the SBOM Orchestration stage, add the following credentials to Jenkins. You can reference these credentials in your `Jenkinsfile` using their credential IDs.

Credential ID

Description

Required

Example

`harness-api-key`

Harness Personal API Key or Service Account API Key used to authenticate with Harness.

Yes

`dockerhub_user`

Username used to authenticate with Docker Hub when accessing a private container image.

Conditional

Docker Hub username

`dockerhub_pass`

Password or access token used to authenticate with Docker Hub when accessing a private container image.

Docker Hub password or access token

The Harness account ID, organization ID, project ID, and account URL are already populated in the `Jenkinsfile` snippet generated during Harness setup. You do not need to add these values separately.

After adding the credentials to Jenkins, reference them in the `environment` block of your `Jenkinsfile` using their credential IDs. The `credentials()` function makes the stored credentials available to the pipeline through the specified environment variables. You do not need to enter the actual credential values in the `Jenkinsfile`.

For example, the `environment` block should look like this:

In this example:
- `HARNESS_ACCOUNT_ID`, `HARNESS_ORG_ID`, `HARNESS_PROJECT_ID`, and `HARNESS_ACCOUNT_URL` identify the Harness account, organization, and project where the SBOM will be uploaded. These values are populated in the generated Jenkinsfile configuration.
- `HARNESS_API_KEY` references the Harness API key used to authenticate with Harness.
- `DOCKER_USERNAME` and `DOCKER_PASSWORD` reference the Docker Hub credentials used to access a private container image.

Docker Hub credentials are required only when you use a private Docker Hub image. Credentials for other container registries, such as Azure Container Registry \(ACR\), Amazon Elastic Container Registry \(ECR\), and Harness Artifact Registry \(HAR\), are covered in .

### Step 2: Specify the Harness SCS execution imageDirect link to heading(step-2-specify-the-harness-scs-execution-image)

Harness SCS uses containerized execution images to run the SBOM generation process within your Jenkins pipeline. These images provide the execution environment and the SBOM generation tool required to analyze the specified target.

Specify the execution image in the `environment` block of your `Jenkinsfile`. The image you configure depends on the SBOM generation tool you want to use:

Variable

`SSCA_IMAGE`

Specifies the Harness SCS execution image used for SBOM generation with the standard SSCA plugin.

`harness/ssca-plugin:0.68.2`

`CDXGEN_IMAGE`

Specifies the Harness SCS execution image used for SBOM generation with cdxgen.

`harness/ssca-cdxgen-plugin:0.68.2`

For example, to use the Syft image, add the following variable to your `Jenkinsfile`:

If you use cdxgen, specify the `CDXGEN_IMAGE` variable instead.

Specify the image corresponding to the SBOM generation tool you plan to use. The execution image is different from the target container image or local artifact for which you generate the SBOM. The target is configured separately in .

### Step 3: Prepare the target for SBOM generationDirect link to heading(step-3-prepare-the-target-for-sbom-generation)

Before configuring the SBOM Orchestration stage, prepare the target that you want Harness SCS to analyze. The target can be a container image stored in a supported container registry, a local \(non-container\) artifact, or a source code repository.

For container images, build the image and push it to the registry. Configure the registry-specific credentials and image reference in your `Jenkinsfile` so that the Harness SCS execution image can access the target during SBOM generation.

#### Generate SBOM for a container imageDirect link to heading(generate-sbom-for-a-container-image)

Harness SCS supports SBOM generation for container images stored in the following registries:
Select the registry where your container image is stored and configure the corresponding variables and credentials in your `Jenkinsfile`.

To generate an SBOM for an image stored in Docker Hub, configure the source type as `docker`. Provide your Docker Hub username and password or access token using Jenkins credentials.

`SOURCE_TYPE`

Set to `docker` to identify Docker Hub as the image registry.

`DOCKER_USERNAME`

Docker Hub username used to authenticate with the registry.

`DOCKER_PASSWORD`

Docker Hub password or access token used to authenticate with the registry.

`TARGET_IMAGE`

Complete image reference, including the registry, repository, and tag.

For example:

To build and push the container image to Docker Hub, add a build stage to your `Jenkinsfile`. The stage uses the configured Docker Hub credentials to authenticate with the registry. It then builds the image from the `Dockerfile` in the Jenkins workspace and pushes the image using the reference specified in `TARGET_IMAGE`.

To generate an SBOM for an image stored in Amazon ECR, configure the source type as `ecr`. Provide the ECR registry address, repository name, AWS region, and AWS credentials.

Set to `ecr` to identify Amazon ECR as the image registry.

`ECR_REGISTRY_FULL`

ECR registry address, including the AWS account ID, region, and repository path.

`ECR_REPO_NAME`

Name of the ECR repository where the image is stored.

`AWS_REGION`

AWS region in which the ECR repository is hosted.

`AWS_ACCESS_KEY_ID`

AWS access key ID used to authenticate with AWS.

`AWS_SECRET_ACCESS_KEY`

AWS secret access key used to authenticate with AWS.

Complete image reference, including the ECR registry, repository, and tag.

To build and push the container image to Amazon ECR, add a build stage to your `Jenkinsfile`. The stage uses the AWS credentials and region configured for the registry. It retrieves an authentication token from ECR, logs in to the registry, builds the image, and pushes it to the specified repository. Go to [Pushing a Docker image to an Amazon ECR private repository](https://docs.aws.amazon.com/AmazonECR/latest/userguide/docker-push-ecr-image.md) for instructions.

To generate an SBOM for an image stored in Azure Container Registry, configure the source type as `acr`. Provide the ACR login server, repository name, and Azure service principal credentials.

Set to `acr` to identify Azure Container Registry as the image registry.

`ACR_LOGIN_SERVER`

Login server address of your Azure Container Registry.

`ACR_REPO_NAME`

Name of the repository where the image is stored.

`CLIENT_ID`

Client ID of the Azure service principal used to authenticate with ACR.

`CLIENT_SECRET`

Client secret of the Azure service principal.

`TENANT_ID`

Microsoft Entra tenant ID associated with the service principal.

Complete image reference, including the ACR login server, repository, and tag.

To authenticate with ACR, use the Azure service principal credentials configured in Jenkins. The service principal must have permission to push images to the registry. Use the credentials to authenticate with ACR, then build and push the container image to the configured repository. Go to [Authenticate with Azure Container Registry using a service principal](https://learn.microsoft.com/en-us/azure/container-registry/container-registry-auth-service-principal) for instructions.

To generate an SBOM for a container image stored in Harness Artifact Registry \(HAR\), configure the source type as `har`. Provide the HAR repository path and credentials to authenticate with the registry.

The supplied Jenkinsfile uses Docker Hub as an intermediate registry. It first builds the container image and pushes it to Docker Hub. It then authenticates with HAR, tags the image with the HAR repository reference, and pushes the image to HAR.

Configure the following variables in the `environment` block:

Set to `har` to identify Harness Artifact Registry as the image registry.

Username used to authenticate with HAR.

Password or token used to authenticate with HAR.

`HAR_REPO_PATH`

HAR repository path, including the account identifier, registry name, and repository name.

`HAR_REGISTRY_URL`

HAR registry URL where the container image is stored.

Add a build stage to prepare and publish the image:
- Build the container image and push it to Docker Hub.
- Authenticate with HAR using the configured HAR credentials.
- Tag the Docker Hub image with the HAR repository reference.
- Push the tagged image to HAR.

For more information about pushing container images to Harness Artifact Registry, go to [Artifact Registry and Continuous Integration](../../../../artifact-registry/use-artifact-registry/platform-integrations/ci-ar-integrations.md).

The SBOM Orchestration stage uses the image stored in HAR as its target. Specify the HAR image reference through the `SBOM_SOURCE` variable in the stage's `environment` block.

Do not configure `TARGET_IMAGE` at the pipeline-level `environment` block for this workflow. The HAR image reference is constructed using `SBOM_SOURCE` in the SBOM Orchestration stage.

To build and push the container image to HAR, add a build stage to your `Jenkinsfile`. The stage uses the HAR credentials configured in Jenkins to authenticate with the registry. It then builds the image and pushes it to the specified HAR repository.

#### Generate an SBOM for a local artifactDirect link to heading(generate-an-sbom-for-a-local-artifact)

To generate an SBOM for a non-container artifact, first build the artifact in your Jenkins pipeline. The artifact must be available in the Jenkins workspace so that the SBOM Orchestration stage can access and analyze it.

Set `SOURCE_TYPE` to `local` and specify the artifact path and version. Use the following variables to identify the artifact:

`ARTIFACT_WORKSPACE`

Path to the artifact in the Jenkins workspace.

`PLUGIN_WORKSPACE`

Workspace path used by the Harness SCS execution image to access the artifact.

`ARTIFACT_NAME`

Name or path identifying the artifact.

`ARTIFACT_VERSION`

Version identifier for the artifact.

Make sure the artifact is built and placed at the specified path before the SBOM Orchestration stage runs.

#### Generate an SBOM for a source code repositoryDirect link to heading(generate-an-sbom-for-a-source-code-repository)

To generate an SBOM directly from a source code repository, clone the repository into the Jenkins workspace before running the SBOM Orchestration stage. This allows Harness SCS to analyze the repository contents and identify the software components and dependencies declared in the source code.

Set `SOURCE_TYPE` to `repository` and configure the repository URL, branch or tag, and the local path where the repository is cloned.

`REPO_URL`

URL of the source code repository.

`REPO_VARIANT`

Name of the branch or tag to analyze.

`REPO_VARIANT_TYPE`

Specifies whether the repository reference is a branch or tag.

Local path where the repository is cloned in the Jenkins workspace.

`REPO_PATH`

Optional path to a specific directory within the repository to analyze.

Add a stage before SBOM orchestration to clone the repository:

If the repository is private, configure the required Git credentials and use them when cloning the repository.

### Step 4: Include the SBOM Orchestration stageDirect link to heading(step-4-include-the-sbom-orchestration-stage)

After preparing the target, add the SBOM Orchestration stage to your `Jenkinsfile`. This stage runs the Harness SCS orchestration command to analyze the target and generate an SBOM. It supports container images, local \(non-container\) artifacts, and source code repositories.

In the stage, the `agent` block specifies the Harness SCS execution image configured in . The `environment` block defines the target to analyze, the SBOM generation tool, the output format, and the destination for the generated SBOM.

The `jenkins-orchestrate` command uses these settings to generate the SBOM. Depending on the target type, it analyzes the specified container image, local artifact, or repository and uploads the generated SBOM to Harness SCS.

The following example shows how to configure the SBOM Orchestration stage using Syft:
- `SBOM_SOURCE` specifies the target to analyze. Set it to the container image reference, local artifact path, or repository location prepared in .
- `PLUGIN_MODE` is set to `generation` to generate an SBOM.
- `SBOM_TOOL` specifies Syft as the SBOM generation tool.
- `SBOM_FORMAT` specifies CycloneDX JSON as the output format.
- `PLUGIN_SBOMDESTINATION` is set to `harness` to upload the generated SBOM to Harness SCS.

To use cdxgen instead of Syft, set `SBOM_TOOL` to `cdxgen` and use the `CDXGEN_IMAGE` configured in .

### Step 5: Configure SBOM attestation in the JenkinsfileDirect link to heading(step-5-configure-sbom-attestation-in-the-jenkinsfile)

SBOM attestation allows you to verify the authenticity and integrity of a generated SBOM. Harness SCS supports three attestation methods: keyless, key-based, and Secret Manager.

To enable attestation, set `ATTEST_SBOM` to `true` in the SBOM Orchestration stage. Then, configure the required credentials and environment variables based on the attestation method you want to use.

Configure the attestation method that best fits how you manage signing keys:
- **Keyless attestation**: Uses an OpenID Connect \(OIDC\) identity to sign the SBOM without requiring a long-lived signing key.
- **Key-based attestation**: Uses a Cosign key pair, with the private key and its password provided through Jenkins Credentials.
- **Secret Manager attestation**: Uses a signing key stored in a supported secret manager, such as HashiCorp Vault.

Keyless attestation uses an OIDC identity to sign the generated SBOM. It does not require you to manage a long-lived signing key. The Jenkins pipeline obtains an OIDC token and makes it available to the orchestration command. The command uses this token to establish the signing identity.

Configure the following environment variables:

`ATTEST_SBOM`

Enables SBOM attestation. Set this to true.

`OIDC_PROVIDER`

Specifies the OIDC provider used to obtain the signing identity. Set this to non-harness for the Jenkins configuration shown here.

`FULCIO_URL`

Specifies the Fulcio certificate authority endpoint used to issue the signing certificate.

Add the OIDC token to Jenkins Credentials and reference it in the pipeline using its credential ID.

`jenkins-oidc-id-token`

OIDC token used to establish the signing identity.

The following example shows how to configure keyless attestation in the SBOM Orchestration stage:

The `withCredentials` block makes the OIDC token available to the orchestration command through `PLUGIN_NON_HARNESS_OIDC_TOKEN`. Use the Fulcio endpoint configured for your environment.

Key-based attestation uses a Cosign key pair to sign the generated SBOM. You provide the private key and its password through Jenkins Credentials. The orchestration command uses these credentials to sign the SBOM.

Add the following credentials to Jenkins:

`cosign-private-key`

Cosign private key used to sign the SBOM attestation.

`cosign-password`

Password used to access the Cosign private key.

The following example shows how to configure key-based attestation in the SBOM Orchestration stage:

The `withCredentials` block exposes the Cosign private key and password to the orchestration command through the specified environment variables. The command uses the key material to sign the generated SBOM.

Secret Manager attestation uses a signing key stored in a supported secret manager. In the following example, the signing key is stored in HashiCorp Vault. The orchestration command accesses the key using the configured Vault address, authentication token, and key reference.

`vault-token`

Authentication token used to access HashiCorp Vault.

`VAULT_ADDR`

Specifies the address of the HashiCorp Vault server.

Provides the authentication token for accessing Vault.

`KMS_KEY`

Specifies the reference to the signing key stored in Vault.

The following example shows how to configure Secret Manager attestation in the SBOM Orchestration stage:

In this example, `VAULT_TOKEN` references the token stored in Jenkins Credentials. `KMS_KEY` identifies the signing key in Vault, which the orchestration command uses to sign the generated SBOM.

### Step 6: Review the JenkinsfileDirect link to heading(step-6-review-the-jenkinsfile)

After configuring the required Jenkins credentials and environment variables, your `Jenkinsfile` should resemble the following example. This example builds and pushes a container image to Docker Hub, then generates an SBOM in Harness SCS using Syft in CycloneDX JSON format. It also attests the generated SBOM using Cosign with a key pair. The Harness account details are specified in the `environment` block, `HARNESS_API_KEY` references the API key stored in Jenkins Credentials, and the Cosign credentials are made available to the orchestration command through `withCredentials`.

### Step 7: Run the pipelineDirect link to heading(step-7-run-the-pipeline)

Save your `Jenkinsfile` changes and run the Jenkins pipeline. During execution, the pipeline builds and pushes the target image to the configured registry. The SBOM Orchestration stage then analyzes the target, generates an SBOM, and uploads it to the SCS module. If attestation is enabled, the orchestration command also signs the generated SBOM using the configured attestation method. Go to [Getting started with Pipeline](https://www.jenkins.io/doc/book/pipeline/getting-started/) to learn how to run a Jenkins pipeline.

After the pipeline completes, open the build and select **Console Output** to review the execution logs and verify that the SBOM Orchestration stage completed successfully. Within **Console Output**, refer to the **SBOM Orchestration** section and click the **Harness Artifact Details** link to view the generated artifact in SCS. For more information, go to [Running a Pipeline](https://www.jenkins.io/doc/book/pipeline/running-pipelines/).

The Artifact Details page displays the generated SBOM and its associated security results. The SBOM is also automatically recorded in the , providing an immutable audit trail of the artifact lifecycle and the associated Jenkins CI/CD pipeline execution. Go to [Artifact Overview](../../../../software-supply-chain-assurance/use-scs/artifact-security/overview.md) to navigate through artifacts.

## Example Jenkinsfile for SBOM generationDirect link to heading(example-jenkinsfile-for-sbom-generation)

Example Jenkinsfile for a container image

The following example demonstrates how to configure the SBOM Orchestration stage in a Jenkins pipeline to generate an SBOM for a container image. The pipeline first builds the image and pushes it to Docker Hub. The SBOM Orchestration stage then analyzes the image using Syft and uploads the generated SBOM to Harness SCS. The example also shows how to enable key-based attestation using a Cosign key pair stored in Jenkins Credentials.

Example Jenkinsfile for a non-container artifact

The following example demonstrates how to generate an SBOM for a non-container artifact, such as a JAR file. The pipeline first builds the artifact and makes it available in the Jenkins workspace. The SBOM Orchestration stage then analyzes the artifact using the configured SBOM generation tool and uploads the generated SBOM to Harness SCS.

Example Jenkinsfile for a source code repository

The following example demonstrates how to generate an SBOM for a source code repository. The pipeline checks out the specified repository and prepares the codebase for analysis. The SBOM Orchestration stage then analyzes the repository using the configured SBOM generation tool and uploads the generated SBOM to Harness SCS.

## Next stepsDirect link to heading(next-steps)
- [Ingest SBOM with Jenkins CI/CD](../../../../software-supply-chain-assurance/use-scs/open-source-management/sbom-using-jenkins-ci-cd/ingest-sbom-with-harness-jenkins-ci-cd.md): Learn how to upload existing SBOMs generated by external tools or build processes to Harness SCS.
- [Enforce SBOM Policies with Jenkins CI/CD](../../../../software-supply-chain-assurance/use-scs/open-source-management/sbom-using-jenkins-ci-cd/enforce-policies-with-harness-jenkins-ci-cd.md): Learn how to verify SBOM attestations and enforce software supply chain policies during pipeline execution.

| [Previous SBOM using Jenkins CI/CD](../../../../software-supply-chain-assurance/use-scs/open-source-management/sbom-using-jenkins-ci-cd.md) | [Next Ingest SBOM with Harness Jenkins CI/CD](../../../../software-supply-chain-assurance/use-scs/open-source-management/sbom-using-jenkins-ci-cd/ingest-sbom-with-harness-jenkins-ci-cd.md) |

Last updated 6 days ago

Was this helpful?
DOCKER_USERNAME = credentials('dockerhub_user')
DOCKER_PASSWORD = credentials('dockerhub_pass')
}
```
```
environment {
SSCA_IMAGE = 'harness/ssca-plugin:0.68.2'
}
```
```
environment {
SOURCE_TYPE = 'docker'
DOCKER_USERNAME = credentials('dockerhub_user')
DOCKER_PASSWORD = credentials('dockerhub_pass')
TARGET_IMAGE = "docker.io/your-username/your-image:${env.BUILD_NUMBER}"
}
```
```php
stage('Build and push image') {
steps {
sh '''
echo "$DOCKER_PASSWORD" | docker login \

-u "$DOCKER_USERNAME" --password-stdin
docker build -t "$TARGET_IMAGE" .
docker push "$TARGET_IMAGE"
'''
}
}
```
```
environment {
SOURCE_TYPE = 'ecr'
ECR_REGISTRY_FULL = '123456789012.dkr.ecr.us-east-1.amazonaws.com/scs-automation-test'
ECR_REPO_NAME = 'scs-automation-test'
AWS_REGION = 'us-east-1'
AWS_ACCESS_KEY_ID = credentials('aws_access_key_id')
AWS_SECRET_ACCESS_KEY = credentials('aws_secret_access_key')
TARGET_IMAGE = "${ECR_REGISTRY_FULL}:${BUILD_NUMBER}"
}
```
```bash
stage('Build and push image') {
steps {
sh '''
aws ecr get-login-password --region "$AWS_REGION" | \

docker login \

--username AWS \

--password-stdin "$ECR_REGISTRY"

```
environment {
  SOURCE_TYPE   = 'acr'
  ACR_LOGIN_SERVER = 'yourregistry.azurecr.io'
  ACR_REPO_NAME  = 'scs-automation-test'
  CLIENT_ID    = credentials('acr_client_id')
  CLIENT_SECRET  = credentials('acr_client_secret')
  TENANT_ID    = 'your-tenant-id'
  TARGET_IMAGE   = "${ACR_LOGIN_SERVER}/${ACR_REPO_NAME}:${BUILD_NUMBER}"
}
```
```bash
stage('Build and push image') {
  steps {
    sh '''
      az login --service-principal \

        --username "$CLIENT_ID" \

        --password "$CLIENT_SECRET" \

        --tenant "$TENANT_ID"

      az acr login --name "$ACR_NAME"

```
environment {
SOURCE_TYPE = 'har'
DOCKER_USERNAME = credentials('har_user')
DOCKER_PASSWORD = credentials('har_pass')
HAR_REPO_PATH = 'account-id/registry-name/repository-name'
HAR_REGISTRY_URL = 'your-har-registry-url'
}
```
```
environment {
SBOM_SOURCE = "${HAR_REGISTRY_URL}/${HAR_REPO_PATH}:${BUILD_NUMBER}-har-kp"
}
```
        "$HAR_REGISTRY" \

        -u "$DOCKER_USERNAME" \

        --password-stdin

```
environment {
SOURCE_TYPE = 'local'
ARTIFACT_WORKSPACE = "${env.WORKSPACE}/artifacts/application.zip"
PLUGIN_WORKSPACE = "${env.WORKSPACE}/artifacts/application.zip"
ARTIFACT_NAME = "${env.WORKSPACE}/artifacts/application.zip"
ARTIFACT_VERSION = "1.0-${env.BUILD_NUMBER}"
}
```
```
environment {
SOURCE_TYPE = 'repository'
REPO_URL = 'https://github.com/your-org/your-repository.git'
REPO_VARIANT = 'main'
REPO_VARIANT_TYPE = 'branch'
REPO_CLONED_CODEBASE = "${env.WORKSPACE}/repo"
REPO_PATH = 'npm'
}
```
```php
stage('Clone repository') {
steps {
sh '''
git clone --depth 1 -b "$REPO_VARIANT" \

"$REPO_URL" "$REPO_CLONED_CODEBASE"
'''
}
}
```
```
stage('SBOM orchestrate') {
agent {
docker {
image "${SSCA_IMAGE}"
args "${DOCKER_ARGS}"
reuseNode true
}
}
environment {
SBOM_SOURCE = "${TARGET_IMAGE}"
PLUGIN_MODE = 'generation'
SBOM_TOOL = 'Syft'
SBOM_FORMAT = 'cyclonedx-json'
PLUGIN_SBOMDESTINATION = 'harness'
}
steps {
sh '/bin/ssca-plugin jenkins-orchestrate'
}
}
```
```
environment {
SBOM_SOURCE = "${TARGET_IMAGE}"
PLUGIN_MODE = 'generation'
SBOM_TOOL = 'Syft'
SBOM_FORMAT = 'cyclonedx-json'
PLUGIN_SBOMDESTINATION = 'harness'
ATTEST_SBOM = 'true'
OIDC_PROVIDER = 'non-harness'
FULCIO_URL = 'https://your-fulcio-endpoint'
}
steps {
withCredentials([
string(
credentialsId: 'jenkins-oidc-id-token',
variable: 'PLUGIN_NON_HARNESS_OIDC_TOKEN'
)
]) {
sh '/bin/ssca-plugin jenkins-orchestrate'
}
}
```
```
environment {
SBOM_SOURCE = "${TARGET_IMAGE}"
PLUGIN_MODE = 'generation'
SBOM_TOOL = 'Syft'
SBOM_FORMAT = 'cyclonedx-json'
PLUGIN_SBOMDESTINATION = 'harness'
ATTEST_SBOM = 'true'
}
steps {
withCredentials([
string(
credentialsId: 'cosign-private-key',
variable: 'SSCA_ORCHESTRATION_COSIGN_PRIVATE_KEY'
),
string(
credentialsId: 'cosign-password',
variable: 'SSCA_ORCHESTRATION_COSIGN_PASSWORD'
)
]) {
sh '/bin/ssca-plugin jenkins-orchestrate'
}
}
```
```
environment {
SBOM_SOURCE = "${TARGET_IMAGE}"
PLUGIN_MODE = 'generation'
SBOM_TOOL = 'Syft'
SBOM_FORMAT = 'cyclonedx-json'
PLUGIN_SBOMDESTINATION = 'harness'
ATTEST_SBOM = 'true'
VAULT_ADDR = 'https://your-vault-server'
VAULT_TOKEN = credentials('vault-token')
KMS_KEY = 'your-vault-key-reference'
}
steps {
sh '/bin/ssca-plugin jenkins-orchestrate'
}
```
```bash
pipeline {
agent any

environment {
// Harness account details
HARNESS_ACCOUNT_ID = 'your-account-id'
HARNESS_ORG_ID = 'your-org-id'
HARNESS_PROJECT_ID = 'your-project-id'
HARNESS_ACCOUNT_URL = 'https://your-account.harness.io'
HARNESS_API_KEY = credentials('harness-api-key')

// Docker Hub credentials and target image
SOURCE_TYPE = 'docker'
DOCKER_USERNAME = credentials('dockerhub_user')
DOCKER_PASSWORD = credentials('dockerhub_pass')
TARGET_IMAGE = "docker.io/your-username/your-repository:${env.BUILD_NUMBER}"

// Harness SCS execution image
SSCA_IMAGE = 'harness/ssca-plugin:0.68.2'
DOCKER_ARGS = '-v /var/run/docker.sock:/var/run/docker.sock --entrypoint='
}

stages {
stage('Build and push image') {
steps {
sh '''
echo "$DOCKER_PASSWORD" | docker login \

-u "$DOCKER_USERNAME" --password-stdin

docker build -t "$TARGET_IMAGE" .
docker push "$TARGET_IMAGE"
'''
}
}

stage('SBOM Orchestration') {
agent {
docker {
image "${SSCA_IMAGE}"
args "${DOCKER_ARGS}"
reuseNode true
}
}

environment {
SBOM_SOURCE = "${TARGET_IMAGE}"
PLUGIN_MODE = 'generation'
SBOM_TOOL = 'Syft'
SBOM_FORMAT = 'cyclonedx-json'
PLUGIN_SBOMDESTINATION = 'harness'
ATTEST_SBOM = 'true'
}

steps {
withCredentials([
string(
credentialsId: 'cosign-private-key',
variable: 'SSCA_ORCHESTRATION_COSIGN_PRIVATE_KEY'
),
string(
credentialsId: 'cosign-password',
variable: 'SSCA_ORCHESTRATION_COSIGN_PASSWORD'
)
]) {
sh '''
echo "$DOCKER_PASSWORD" | docker login \

/bin/ssca-plugin jenkins-orchestrate
'''
}
}
}
}
}
```
  environment {
    HARNESS_ACCOUNT_ID = 'your-account-id'
    HARNESS_ORG_ID   = 'your-org-id'
    HARNESS_PROJECT_ID = 'your-project-id'
    HARNESS_ACCOUNT_URL = 'https://your-account.harness.io'
    HARNESS_API_KEY   = credentials('harness-api-key')

    SOURCE_TYPE   = 'docker'
    DOCKER_USERNAME = credentials('dockerhub_user')
    DOCKER_PASSWORD = credentials('dockerhub_pass')
    TARGET_IMAGE  = "docker.io/your-username/your-repository:${env.BUILD_NUMBER}"

    SSCA_IMAGE = 'harness/ssca-plugin:0.68.2'
    DOCKER_ARGS = '-v /var/run/docker.sock:/var/run/docker.sock --entrypoint='
  }

    SOURCE_TYPE    = 'local'
    ARTIFACT_WORKSPACE = "${env.WORKSPACE}/artifacts/sample-app.zip"
    PLUGIN_WORKSPACE  = "${env.WORKSPACE}/artifacts/sample-app.zip"
    ARTIFACT_NAME   = "${env.WORKSPACE}/artifacts/sample-app.zip"
    ARTIFACT_VERSION  = "sample-app-${env.BUILD_NUMBER}"

    SSCA_IMAGE = 'harness/ssca-plugin:0.68.2'
    DOCKER_ARGS = '--entrypoint='
  }

  stages {
    stage('Build artifact') {
      steps {
        sh '''
          set -eu
          mkdir -p "${WORKSPACE}/sample-app" "${WORKSPACE}/artifacts"

          cat > "${WORKSPACE}/sample-app/package.json" << 'EOF'
{
 "name": "sample-app",
 "version": "1.0.0",
 "dependencies": {
  "express": "4.18.2",
  "lodash": "4.17.21"
 }
}
EOF

          echo "Sample application" > "${WORKSPACE}/sample-app/README.txt"

          jar cf "${ARTIFACT_WORKSPACE}" \

            -C "${WORKSPACE}" sample-app

          ls -la "${ARTIFACT_WORKSPACE}"
        '''
      }
    }

      environment {
        PLUGIN_MODE      = 'generation'
        SBOM_TOOL       = 'Syft'
        SBOM_FORMAT      = 'cyclonedx-json'
        PLUGIN_SBOMDESTINATION = 'harness'
        ATTEST_SBOM      = 'false'
      }

      steps {
        sh '/bin/ssca-plugin jenkins-orchestrate'
      }
    }
  }
}
```
SOURCE_TYPE = 'repository'
REPO_URL = 'https://your-git-server.com/org/repository.git'
REPO_VARIANT = 'main'
REPO_VARIANT_TYPE = 'branch'
REPO_CLONED_CODEBASE = "${env.WORKSPACE}/repo"

PLUGIN_SBOMDESTINATION = 'harness'

stages {
stage('Clone repository') {
steps {
sh '''
set -eu

rm -rf "${REPO_CLONED_CODEBASE}"

git clone --depth 1 -b "${REPO_VARIANT}" \

"https://x-api-key:${HARNESS_API_KEY}@your-git-server.com/org/repository.git" \

"${REPO_CLONED_CODEBASE}"

git -C "${REPO_CLONED_CODEBASE}" \

remote set-url origin "${REPO_URL}"

ls -la "${REPO_CLONED_CODEBASE}"
'''
}
}

environment {
PLUGIN_MODE = 'generation'
SBOM_TOOL = 'Syft'
SBOM_FORMAT = 'cyclonedx-json'
ATTEST_SBOM = 'false'
}

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Software applications incorporate open-source and third-party components that can introduce security vulnerabilities and license compliance risks. Maintaining an inventory of these components is essential for understanding your software's composition and identifying potential risks across the software supply chain.

Harness Software Supply Chain Security \(SCS\) integrates with Jenkins by running containerized Harness SCS images as steps in your existing Jenkins pipeline. This enables you to generate a Software Bill of Materials \(SBOM\) during pipeline execution and upload it to Harness SCS, where you can review the components used in your application and gain visibility into your software supply chain.