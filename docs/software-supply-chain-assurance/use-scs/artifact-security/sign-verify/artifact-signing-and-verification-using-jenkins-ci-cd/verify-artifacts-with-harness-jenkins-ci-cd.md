---
title: "verify-artifacts-with-harness-jenkins-ci-cd"
path: /software-supply-chain-assurance/use-scs/artifact-security/sign-verify/artifact-signing-and-verification-using-jenkins-ci-cd/verify-artifacts-with-harness-jenkins-ci-cd.md
depth: 5
in_degree: 2
out_degree: 5
images_b64: 0
---
## What will you learn in this topic?Direct link to heading(what-will-you-learn-in-this-topic)

By the end of this topic, you will be able to:
- Set up Harness Jenkins CI/CD integration for artifact verifcation from your SCS project.
- Configure artifact verification in your Jenkins pipeline for container images and local \(non-container\) artifacts.
- Configure keyless, key-based, or Secret Manager verification methods in your Jenkinsfile.
- Verify artifact signatures during Jenkins pipeline execution to validate the authenticity and integrity of artifacts before distribution or deployment.

## Before you beginDirect link to heading(before-you-begin)

Make a note of the following before you proceed with verifying SLSA provenance using Jenkins CI/CD:
- Ensure that you have already signed the target artifact using Harness SCS. Artifact verification validates the existing signature against the configured signing identity and verifies the artifact's authenticity and integrity. It does not generate a new signature. Go to [Sign Artifacts using Harness Jenkins CI/CD](../../../../../software-supply-chain-assurance/use-scs/artifact-security/sign-verify/artifact-signing-and-verification-using-jenkins-ci-cd/sign-artifacts-with-harness-jenkins-ci-cd.md) to learn how to sign artifacts using Jenkins CI/CD.
- Understand how to create Harness API keys using Personal API Keys or Service Account API Keys. Go to [Manage API Keys](../../../../../harness-platform/use-harness-platform/automation/api/manage-api-keys.md) and to create either key type.
- If you are using key-based or Secret Manager signing or verification, create or configure a Cosign key pair before configuring the pipeline. Go to [Quickstart Signing and Verifying with Cosign](https://docs.sigstore.dev/quickstart/quickstart-cosign/#quickstart-signing-and-verifying-with-cosign) to understand how to generate a local key pair or create one using a supported KMS provider. The key should be generated using Cosign of type `ecdsa-P256`. You do not need to install Cosign separately on your Jenkins agent if you are using the Harness SCS container image, which includes Cosign.
- If you plan to use Secret Manager verification, store your signing key in a supported secret manager. Currently, Harness supports HashiCorp Vault. For Jenkins, configure the required key reference and Vault address using Jenkins credentials, and map them to the pipeline environment variables `KMS_KEY` and `VAULT_ADDR`, respectively. You do not need to configure a Harness Secret Manager connector. Go to [Add a HashiCorp Vault secret manager](../../../../../harness-platform/use-harness-platform/secrets/secrets-management/add-a-hashicorp-vault-secret-manager.md) to configure HashiCorp Vault.
- Ensure Docker is installed and configured in your environment to run Jenkins.
- Install the [Docker Pipeline plugin](https://plugins.jenkins.io/docker-workflow/) to run Harness SCS container images as steps in your Jenkins pipeline. Go to [Managing Plugins](https://www.jenkins.io/doc/book/managing/plugins/) to understand how to install plugins in Jenkins.
- If you plan to use keyless artifact verification, install the [OpenID Connect Provider Plugin](https://plugins.jenkins.io/oidc-provider/) to enable Jenkins to provide an OpenID Connect \(OIDC\) identity token for verifying the signed artifact. Go to [Managing Plugins](https://www.jenkins.io/doc/book/managing/plugins/) to understand how to install plugins in Jenkins.

## Understand artifact verification with Harness Jenkins CI/CDDirect link to heading(understand-artifact-verification-with-harness-jenkins-ci-cd)

Harness SCS integrates with Jenkins by running containerized Harness SCS execution images as steps in your Jenkins pipeline. These execution images enable you to automate software supply chain security tasks within your Jenkins pipelines. You can verify software artifacts as part of your existing Jenkins workflows without requiring a dedicated Harness Jenkins plugin.

The artifact verification capability verifies container images and local \(non-container\) artifacts during pipeline execution. Verification checks the artifact's signature to verify its authenticity and integrity, allowing you to confirm that it has not been tampered with and that it originates from a trusted source. This helps prevent untrusted or modified artifacts from progressing through your software delivery pipeline.

Harness supports three verification methods: keyless, key-based, and Secret Manager. Keyless verification uses an OpenID Connect \(OIDC\) identity to validate the signing identity without requiring you to manage long-lived verification keys. Key-based verification uses the Cosign public key corresponding to the private key that signed the artifact. Secret Manager verification uses a key stored in a supported secret manager, such as HashiCorp Vault, to verify the artifact signature.

The following table provides a structured overview of why artifact verification is used, when you should verify artifacts, and how you can leverage verification within Harness SCS to establish trust in your software artifacts.

Why use it?

When to use it?

How can you leverage it?

Verify the authenticity and integrity of software artifacts and reduce the risk of using tampered or untrusted artifacts.

Before distributing or deploying an artifact, or when you need to confirm that an artifact was signed by a trusted identity.

Verify artifact signatures in your Jenkins pipeline using keyless, key-based, or Secret Manager verification.

Establish trust in artifacts produced by your build pipelines.

When artifacts move between build environments, registries, and deployment stages.

Integrate the Harness SCS verification execution image into your Jenkins workflow to validate signatures before artifacts progress through the software delivery lifecycle.

## Set up Harness Jenkins CI/CDDirect link to heading(set-up-harness-jenkins-ci-cd)

Before configuring artifact signing in your Jenkins pipeline, set up Harness Jenkins CI/CD from your SCS project. The setup guides you through generating or selecting a Harness API key and provides a Jenkins pipeline snippet with your Harness account URL, account ID, organization ID, and project ID already populated. It also includes placeholders for Jenkins credentials and SLSA generation settings. Copy the snippet into your Jenkinsfile and update the remaining configuration values as needed.

To set up Harness Jenkins CI/CD, complete the following steps:
1. Navigate to the **Integrations** page under the **Manage** section from the sidebar navigation of your SCS account.
2. Click the `Add Integration` button to go to the **Configure Integration** page. Alternatively, you can access this page by clicking **Get Started > Get Started** from the sidebar navigation of your SCS account.
3. Scroll down to the Jenkins collapsible and click it to expand.
4. Click the `Configure` button under **Configure Jenkins CI/CD in your pipeline to generate SBOM and SLSA, and sign artifacts** to open the **Configure Integration** page, where the Artifact Security feature cards are displayed.
5. Click the **Verify Artifacts** card to open the **Verify Artifacts** sidepanel.
6. Click the `Go to Key Generation` button to create the Harness API key required to configure Harness Jenkins CI/CD.
  - Select **Using Service Account** from the dropdown to create the API key using a service account. Go to to create the key.
  - Select **Using Personal Account** from the dropdown to create a personal API key. Personal API keys are created at the account level and inherit the permissions assigned to your user account. Go to [Manage API Keys](../../../../../harness-platform/use-harness-platform/automation/api/add-and-manage-api-keys.md) to create a personal API key.
7. Click **Copy** in the upper-right corner of the code block to copy the generated Jenkins CI/CD configuration, and then paste it into your Jenkinsfile.

## Configure artifact verification in Jenkins CI/CDDirect link to heading(configure-artifact-verification-in-jenkins-ci-cd)

After setting up Harness Jenkins CI/CD, configure artifact verification in your `Jenkinsfile` using the Harness SCS execution image. Add the required Jenkins credentials, specify the target artifact, and configure the verification settings based on the signing method used to sign the artifact. During pipeline execution, the Harness SCS execution image verifies the signature associated with the specified artifact to validate its authenticity and integrity.

Ensure the target artifact has been signed with Harness SCS before running the verification stage.

Complete the following steps to configure artifact verification:
1.
2.
3.
4.
5.
6.
7.

### Step 1: Add the required Jenkins credentialsDirect link to heading(step-1-add-the-required-jenkins-credentials)

Before configuring the artifact verification stage, add the following credential to Jenkins. You can reference this credential in your `Jenkinsfile` using its credential ID.

Credential ID

Description

Required

Example

`harness-api-key`

Harness Personal API Key or Service Account API Key used to authenticate with Harness.

Yes

To add the credential, navigate to **Manage Jenkins > Credentials** and create a new credential. Store the Harness API key as a **Secret text** credential and use `harness-api-key` as its ID. For detailed instructions, go to [Using Credentials in Jenkins](https://www.jenkins.io/doc/book/using/using-credentials/).

The Harness account ID, organization ID, project ID, and account URL are already populated in the `Jenkinsfile` snippet generated during Harness setup. You do not need to add these values separately.

After adding the credential, reference it in the `environment` block of your `Jenkinsfile` using its credential ID. The `credentials()` function makes the stored credential available to the pipeline through the specified environment variable. You do not need to enter the actual API key in the `Jenkinsfile`.

For example, the environment block should look like this:

In this example:
- `HARNESS_ACCOUNT_ID`, `HARNESS_ORG_ID`, `HARNESS_PROJECT_ID`, and `HARNESS_ACCOUNT_URL` identify your Harness account and project scope.
- `HARNESS_API_KEY` references the API key stored in Jenkins Credentials. The pipeline uses this key to authenticate with Harness.

### Step 2: Specify the Harness SCS execution imageDirect link to heading(step-2-specify-the-harness-scs-execution-image)

Specify the Harness SCS artifact signing execution image in the `environment` block of your `Jenkinsfile`. This image contains the tooling required to run the artifact verification operation during pipeline execution.

Define the execution image as an environment variable so you can reference it during the artifact verification stage.

For example, add the following variable to the `environment` block:

The `SSCA_IMAGE` variable specifies the Harness SCS artifact signing execution image. You can reference this variable in the `agent` configuration of the artifact verification stage to run the verification operation.

### Step 3: Specify the target artifactDirect link to heading(step-3-specify-the-target-artifact)

Before configuring the artifact verification stage, specify the target artifact to verify. The target can be a container image stored in a supported container registry or a local \(non-container\) artifact available in the Jenkins workspace.

The artifact verification stage uses the target details to identify the artifact whose signature must be verified. For container images, specify the registry type and the complete image reference, including the registry, repository, and tag. For local artifacts, specify the artifact path and version in the Jenkins workspace.

#### Verify a container imageDirect link to heading(verify-a-container-image)

To verify a container image, ensure it is available in a supported container registry. Specify the registry type using `SOURCE_TYPE` and the complete image reference using `TARGET_IMAGE`. The artifact verification stage uses `SIGNING_SOURCE` to identify the image to verify.

Harness SCS supports the following container registries:
To verify an image stored in Docker Hub, specify the registry type and the complete image reference. Configure Docker Hub credentials in Jenkins to authenticate with the registry.

Variable

`SOURCE_TYPE`

Identifies the container registry hosting the image.

`docker`

`DOCKER_USERNAME`

Docker Hub username used to authenticate with the registry.

Jenkins credential ID: `dockerhub_user`

`DOCKER_PASSWORD`

Docker Hub password or access token used to authenticate with the registry.

Jenkins credential ID: `dockerhub_pass`

Complete image reference, including the registry, repository, and tag.

`docker.io/autosscauser/jenkins-scs-automation-test:1-kl`

`SIGNING_SOURCE`

Identifies the container image to verify.

`${TARGET_IMAGE}`

Add the following variables to the `environment` block of your `Jenkinsfile`:

In the artifact verification stage, set `SIGNING_SOURCE` to the target image:

The verification stage uses the Docker Hub credentials to authenticate with the registry before running the verification command. Ensure that `TARGET_IMAGE` references the same image and tag that were used during signing. For more information, go to [Docker Hub documentation](https://docs.docker.com/docker-hub/quickstart/?utm_source=chatgpt.com).

To verify an image stored in ECR, specify the ECR registry endpoint, repository name, and complete image reference. Configure AWS credentials in Jenkins to authenticate with ECR.

`ecr`

`ECR_REGISTRY_FULL`

ECR registry endpoint and repository path.

`211125722538.dkr.ecr.us-east-1.amazonaws.com/scs-automation-test`

`ECR_REPO_NAME`

ECR repository containing the image.

`scs-automation-test`

`AWS_REGION`

AWS region where the ECR repository is hosted.

`us-east-1`

`AWS_ACCESS_KEY_ID`

AWS access key ID used to authenticate with ECR.

Jenkins credential ID: `aws_access_key_id`

`AWS_SECRET_ACCESS_KEY`

AWS secret access key used to authenticate with ECR.

Jenkins credential ID: `aws_secret_access_key`

`${ECR_REGISTRY_FULL}:1-ecr-kl`

Image reference used by the artifact verification stage.

`${PLUGIN_IMAGE}`

In the artifact verification stage, set `SIGNING_SOURCE` to the image reference and configure the ECR authentication details:

The verification stage uses the ECR authentication token generated during the pipeline execution to authenticate with the registry before running the verification command. Ensure that `PLUGIN_IMAGE` references the same image and tag that were used during signing. For more information, go to [Amazon ECR documentation](https://docs.aws.amazon.com/AmazonECR/latest/userguide/registry_auth.md).

To verify an image stored in ACR, specify the registry login server, repository name, and complete image reference. Configure the Azure service principal credentials in Jenkins to authenticate with ACR.

`acr`

`ACR_LOGIN_SERVER`

ACR registry login server.

`sscatest.azurecr.io`

`ACR_REPO_NAME`

ACR repository containing the image.

`CLIENT_ID`

Azure service principal client ID used to authenticate with ACR.

Jenkins credential ID: `acr_client_id`

`CLIENT_SECRET`

Azure service principal client secret used to authenticate with ACR.

Jenkins credential ID: `acr_client_secret`

`TENANT_ID`

Azure tenant ID associated with the service principal.

Your Azure tenant ID

`sscatest.azurecr.io/scs-automation-test:1-acr-kp`

`sscatest.azurecr.io/${ACR_REPO_NAME}:${BUILD_NUMBER}-acr-kp`

In the artifact verification stage, set `SIGNING_SOURCE` to the complete ACR image reference:

The verification stage uses the Azure service principal credentials to authenticate with ACR before running the verification command. Ensure that the image reference matches the image that was used during signing. For more information, go to [Azure Container Registry documentation](https://learn.microsoft.com/en-us/azure/container-registry/container-registry-authentication).

To verify an image stored in HAR, specify the HAR repository path and the complete image reference, including the registry URL and tag. Configure HAR credentials in Jenkins to authenticate with the registry.

`har`

HAR username used to authenticate with the registry.

Jenkins credential ID: `har_user`

HAR password or access token used to authenticate with the registry.

Jenkins credential ID: `har_pass`

`HAR_REPO_PATH`

HAR account, registry, and repository path.

`account-id/registry-name/repository-name`

Complete HAR image reference, including the registry URL and tag.

`pkg.harness.io/account-id/registry-name/repository-name:1-har-kl`

`HAR_REGISTRY_URL`

HAR registry URL where the container image is stored.

`your-har-registry-url`

In the artifact verification stage, set `SIGNING_SOURCE` to the complete HAR image reference:

The verification stage uses the HAR credentials to authenticate with the registry before running the verification command. Ensure that `TARGET_IMAGE` references the same image and tag that were used during signing. For more information about accessing and managing images in HAR, go to [Artifact Registry and Continuous Integration](../../../../../artifact-registry/use-artifact-registry/platform-integrations/ci-ar-integrations.md).

#### Verify a local \(non-container\) artifactDirect link to heading(verify-a-local-non-container-artifact)

To verify a local \(non-container\) artifact, ensure that the artifact is available in the Jenkins workspace. Specify the artifact path and version in your `Jenkinsfile`. The path must point to the artifact that you want to verify.

Identifies the artifact source.

`local`

`ARTIFACT_WORKSPACE`

Path to the local artifact in the Jenkins workspace.

`${WORKSPACE}/artifacts/scs-sample-app.zip`

`PLUGIN_WORKSPACE`

Workspace path used by the Harness SCS execution image.

`ARTIFACT_NAME`

Artifact name or path.

`ARTIFACT_VERSION`

`v1`

The following example shows how to specify the local artifact details in the `environment` block of your `Jenkinsfile`:

Ensure that the artifact is available at the specified path in the Jenkins workspace before running the artifact verification stage. The artifact path and version must match the values used during signing.

### Step 4: Include the artifact verification stageDirect link to heading(step-4-include-the-artifact-verification-stage)

Add an artifact verification stage to your `Jenkinsfile`. This stage runs the Harness SCS artifact signing execution image and executes the `jenkins-verify` command to verify the signature of the target artifact specified in .

Configure the stage to use the `SIGNING_IMAGE` and `DOCKER_ARGS` variables defined earlier. For container images, set `SIGNING_SOURCE` to the complete image reference. For local artifacts, the verification stage uses the artifact details already defined in the pipeline, so you do not need to set `SIGNING_SOURCE`.

The following example shows the structure of an artifact verification stage for a container image:

The `agent` block runs the verification stage within the Harness SCS artifact-signing execution image. The `reuseNode true` setting allows the stage to use the existing Jenkins workspace and access the artifact details configured in earlier stages.

The `SIGNING_SOURCE` variable identifies the container image whose signature must be verified. Ensure that it points to the same image reference, including the registry, repository, and tag, that was used during signing.

The registry authentication and verification credentials depend on the registry and signing method you use. Configure these in the `steps` block as described in Step 5.

For local artifacts, use the same execution image and verification command, but omit the `SIGNING_SOURCE` environment variable. Ensure that `SOURCE_TYPE`, `ARTIFACT_WORKSPACE`, `PLUGIN_WORKSPACE`, `ARTIFACT_NAME`, and `ARTIFACT_VERSION` are available in the pipeline and match the values used during signing.

### Step 5: Configure the verification method in the JenkinsfileDirect link to heading(step-5-configure-the-verification-method-in-the-jenkinsfile)

After including the artifact verification stage, configure the verification method in your `Jenkinsfile`. Harness SCS supports three verification methods: keyless, key-based, and Secret Manager.

Configure the required Jenkins credentials and environment variables based on the method used to sign the artifact. The verification method must correspond to the signing method used for the target artifact.
- **:** Uses the OpenID Connect \(OIDC\) identity associated with the signing operation to verify the artifact signature.
- **:** Uses the Cosign public key corresponding to the private key used to sign the artifact.
- **:** Uses the signing key stored in a supported secret manager, such as HashiCorp Vault, to verify the artifact signature.

To verify an artifact signed using keyless signing, configure the OIDC provider and Fulcio endpoint in your `Jenkinsfile`. You must also provide an OIDC token through a Jenkins credential.

`OIDC_PROVIDER`

OIDC provider used to obtain the signing identity.

`non-harness`

`FULCIO_URL`

Fulcio certificate authority endpoint used to verify the artifact signature.

Your Harness Fulcio endpoint

For example:

The `OIDC_PROVIDER` variable identifies the OIDC provider used for keyless verification. The `FULCIO_URL` variable specifies the Fulcio endpoint used by Harness SCS.

To provide the OIDC token, create the following credential in Jenkins:

`jenkins-oidc-id-token`

OIDC ID token used to authenticate the signing identity during verification.

To add the credential, navigate to **Manage Jenkins > Credentials** and create a new credential. Configure it as a **Secret text** credential and use `jenkins-oidc-id-token` as its ID. For detailed instructions, go to [Using Credentials in Jenkins](https://www.jenkins.io/doc/book/using/using-credentials/).

In the artifact verification stage, use the `withCredentials` block to make the OIDC token available to the Harness SCS execution image:
- `jenkins-oidc-id-token` references the Jenkins credential containing the OIDC ID token.
- `PLUGIN_NON_HARNESS_OIDC_TOKEN` makes the token available to the Harness SCS execution image.
- The `jenkins-verify` command verifies the artifact signature using the keyless verification configuration.

To verify an artifact signed using key-based signing, provide the Cosign public key corresponding to the private key used during signing. You do not need to provide the private key or its password for verification.

Create the following credential in Jenkins:

`cosign-public-key`

Cosign public key corresponding to the private key used to sign the artifact.

To add the credential, navigate to **Manage Jenkins > Credentials** and create a new credential. Store the Cosign public key as a **Secret text** credential and use `cosign-public-key` as its ID. For detailed instructions, go to [Using Credentials in Jenkins](https://www.jenkins.io/doc/book/using/using-credentials/).

In the artifact verification stage, use the `withCredentials` block to make the public key available to the Harness SCS execution image:
- `cosign-public-key` references the Jenkins credential containing the Cosign public key.
- `SSCA_ARTIFACT_VERIFICATION_COSIGN_PUBLIC_KEY` makes the public key available to the Harness SCS execution image.
- The `jenkins-verify` command uses the public key to verify the artifact signature.

To verify an artifact signed using a key stored in a supported secret manager, configure the key reference and the secret manager connection details in your `Jenkinsfile`. The following example uses HashiCorp Vault.

Configure the following variables in the `environment` block of your `Jenkinsfile`:

`KMS_KEY`

Name or reference of the signing key stored in the secret manager.

`SSCA_AUTOMATION_COSIGN_KEY`

`VAULT_ADDR`

HashiCorp Vault server address.

`https://your-vault-server`

`VAULT_TOKEN`

Authentication token used to access HashiCorp Vault.

Jenkins credential ID: `vault-token`

To add the Vault token credential, navigate to **Manage Jenkins > Credentials** and create a new credential. Store the Vault token as a Secret text credential and use `vault-token` as its ID. For detailed instructions, go to [Using Credentials in Jenkins](https://www.jenkins.io/doc/book/using/using-credentials/).

For example, add the following variables to the `environment` block:
- `VAULT_ADDR` specifies the HashiCorp Vault server address.
- `VAULT_TOKEN` retrieves the Vault authentication token from the Jenkins credential.
- `KMS_KEY` identifies the signing key stored in Vault.

The artifact verification stage uses these variables to access the signing key and verify the artifact signature:

The `jenkins-verify` command uses the configured Secret Manager details to verify the artifact. You do not need to add a separate Cosign public-key credential for this method.

### Step 6: Review the JenkinsfileDirect link to heading(step-6-review-the-jenkinsfile)

After configuring the target artifact and verification method, review your `Jenkinsfile` to ensure that all required variables, credentials, and pipeline stages are configured correctly.

The following example shows a Jenkins pipeline that builds and pushes a container image to Docker Hub, signs the image using keyless signing, and then verifies the signature using Harness SCS.
- The `environment` block defines the Harness account details, API key, Docker Hub credentials, target image, OIDC configuration, and Harness SCS execution image.
- The `Build & push image` stage prepares the container image and pushes it to Docker Hub.
- The `SIGNING_IMAGE` variable specifies the Harness SCS artifact signing execution image.
- The `Artifact Signing` stage runs the signing operation against the image specified by `SIGNING_SOURCE`.
- The `Artifact Verification` stage uses the same `SIGNING_SOURCE` value to identify the image whose signature must be verified.
- The `withCredentials` block exposes the Jenkins OIDC token as `PLUGIN_NON_HARNESS_OIDC_TOKEN` for keyless verification.
- The `jenkins-verify` command verifies the artifact signature using the configured keyless verification method.

### Step 7: Run the pipelineDirect link to heading(step-7-run-the-pipeline)

Save your changes to the `Jenkinsfile` and run the Jenkins pipeline. During execution, the pipeline builds and pushes the target artifact to the configured registry, or prepares the local artifact. The Artifact Verification stage then runs the `jenkins-verify` command using the selected verification method to verify the signature of the specified artifact. Ensure that the artifact was previously signed using the corresponding signing method. Go to [Getting started with Pipeline](../../../../../docs/continuous-integration/get-started/ci-pipeline-basics/index.md) to learn how to run a Jenkins pipeline.

After the pipeline completes, open the build and select **Console Output** to review the execution logs. Verify that the build and push stage completed successfully, where applicable, and that the Artifact Verification stage ran without errors. For more information, go to [Viewing build logs](../../../../../docs/continuous-integration/troubleshooting-ci/viewing-build-logs/index.md).

The Artifact Details page displays the generated SLSA provenance and its associated security results. The provenance is also automatically recorded in the , providing an immutable audit trail of the artifact lifecycle and the associated GitLab CI/CD pipeline execution. Go to [Artifact Overview](../../../../../software-supply-chain-assurance/use-scs/artifact-security/overview.md) to navigate through artifacts.

## Example Jenkinsfile for artifact verificationDirect link to heading(example-jenkinsfile-for-artifact-verification)

The following examples show how to configure artifact verification in Jenkins using Harness SCS. The first example verifies a container image stored in Docker Hub. The second example verifies a local \(non-container\) artifact.

Example Jenkinsfile for a container image

The following example shows a Jenkins pipeline that builds and pushes a container image to Docker Hub, signs it using keyless signing, and verifies the signature using Harness SCS.

Example Jenkinsfile for a local \(non-container\) artifact

The following example shows a Jenkins pipeline that prepares a local artifact in the Jenkins workspace, signs it using keyless signing, and verifies its signature using Harness SCS.

In both examples, the artifact verification stage uses the same artifact details and keyless identity configuration as the signing stage. For key-based or Secret Manager verification, replace the OIDC credential configuration with the corresponding verification configuration.

## Next stepsDirect link to heading(next-steps)
- [Generate SLSA with Harness Jenkins CI/CD](../../../../../software-supply-chain-assurance/use-scs/artifact-security/slsa/slsa-using-jenkins-ci-cd/generate-slsa-using-harness-jenkins-ci-cd.md) - Learn how to generate and attest SLSA provenance for software artifacts during pipeline execution.
- [Verify SLSA with Jenkins CI/CD](../../../../../software-supply-chain-assurance/use-scs/artifact-security/slsa/slsa-using-jenkins-ci-cd/verify-slsa-using-harness-jenkins-ci-cd.md) - Learn how to verify SLSA provenance and validate the integrity of software artifacts before promotion or deployment.

| [Previous Sign Artifacts with Harness Jenkins CI/CD](../../../../../software-supply-chain-assurance/use-scs/artifact-security/sign-verify/artifact-signing-and-verification-using-jenkins-ci-cd/sign-artifacts-with-harness-jenkins-ci-cd.md) | [Next Artifact Overview](../../../../../software-supply-chain-assurance/use-scs/artifact-security/overview.md) |

Last updated 6 days ago

Was this helpful?
SSCA_IMAGE = 'harness/ssca-artifact-signing-plugin:0.68.2'
}
```
```
environment {
SOURCE_TYPE = 'docker'
DOCKER_USERNAME = credentials('dockerhub_user')
DOCKER_PASSWORD = credentials('dockerhub_pass')

TARGET_IMAGE = "docker.io/autosscauser/jenkins-scs-automation-test:${env.BUILD_NUMBER}-kl"
}
```
```
environment {
SIGNING_SOURCE = "${TARGET_IMAGE}"
}
```
```
environment {
SOURCE_TYPE = 'ecr'

ECR_REGISTRY_FULL = "${env.ECR_REGISTRY ?: 'your-account-id.dkr.ecr.us-east-1.amazonaws.com/your-repository'}"
ECR_REPO_NAME = 'your-repository'
AWS_REGION = "${env.AWS_REGION ?: 'us-east-1'}"

AWS_ACCESS_KEY_ID = credentials('aws_access_key_id')
AWS_SECRET_ACCESS_KEY = credentials('aws_secret_access_key')

TARGET_IMAGE = "${ECR_REGISTRY_FULL}:${BUILD_NUMBER}-ecr-kl"
PLUGIN_IMAGE = "${ECR_REGISTRY_FULL}:${BUILD_NUMBER}-ecr-kl"
}
```
```
environment {
SIGNING_SOURCE = "${PLUGIN_IMAGE}"
DOCKER_USERNAME = 'AWS'
DOCKER_PASSWORD = readFile('.ecr_token').trim()
}
```
```
environment {
SOURCE_TYPE = 'acr'

ACR_LOGIN_SERVER = "${env.ACR_REGISTRY ?: 'sscatest.azurecr.io'}"
ACR_REPO_NAME = 'scs-automation-test'

CLIENT_ID = credentials('acr_client_id')
CLIENT_SECRET = credentials('acr_client_secret')
TENANT_ID = "${env.AZURE_TENANT_ID ?: 'your-tenant-id'}"

TARGET_IMAGE = "${ACR_LOGIN_SERVER}/${ACR_REPO_NAME}:${BUILD_NUMBER}-acr-kp"
}
```
```
environment {
SIGNING_SOURCE = "sscatest.azurecr.io/${ACR_REPO_NAME}:${BUILD_NUMBER}-acr-kp"
}
```
```
environment {
SOURCE_TYPE = 'har'
DOCKER_USERNAME = credentials('har_user')
DOCKER_PASSWORD = credentials('har_pass')

HAR_REPO_PATH = 'account-id/registry-name/repository-name'
HAR_REGISTRY_URL = 'your-har-registry-url'
TARGET_IMAGE = "${HAR_REGISTRY_URL}/${HAR_REPO_PATH}:${env.BUILD_NUMBER}-har-kl"
}
```
```
environment {
SOURCE_TYPE = 'local'
ARTIFACT_VERSION = 'v1'
ARTIFACT_WORKSPACE = "${env.WORKSPACE}/artifacts/scs-sample-app.zip"
PLUGIN_WORKSPACE = "${env.WORKSPACE}/artifacts/scs-sample-app.zip"
ARTIFACT_NAME = "${env.WORKSPACE}/artifacts/scs-sample-app.zip"
}
```
```
stage('Artifact Verification') {
agent {
docker {
image "${SIGNING_IMAGE}"
args "${DOCKER_ARGS}"
reuseNode true
}
}
environment {
SIGNING_SOURCE = "${TARGET_IMAGE}"
}
steps {
// Authenticate with the container registry.
// Configure the verification credentials.
sh '/bin/ssca-artifact-signing-plugin jenkins-verify'
}
}
```
```
environment {
OIDC_PROVIDER = 'non-harness'
FULCIO_URL = 'your-harness-fulcio-endpoint'
}
```
```
withCredentials([string(
credentialsId: 'jenkins-oidc-id-token',
variable: 'PLUGIN_NON_HARNESS_OIDC_TOKEN'
)]) {
sh '/bin/ssca-artifact-signing-plugin jenkins-verify'
}
```
```
withCredentials([
string(
credentialsId: 'cosign-public-key',
variable: 'SSCA_ARTIFACT_VERIFICATION_COSIGN_PUBLIC_KEY'
)
]) {
sh '/bin/ssca-artifact-signing-plugin jenkins-verify'
}
```
```
environment {
VAULT_ADDR = 'https://your-vault-server'
VAULT_TOKEN = credentials('vault-token')
KMS_KEY = 'SSCA_AUTOMATION_COSIGN_KEY'
}
```
```
stage('Artifact verify') {
agent {
docker {
image "${SIGNING_IMAGE}"
args "${DOCKER_ARGS}"
reuseNode true
}
}
steps {
sh '/bin/ssca-artifact-signing-plugin jenkins-verify'
}
}
```
```bash
pipeline {
agent any

environment {
HARNESS_ACCOUNT_ID = 'your-account-id'
HARNESS_ORG_ID = 'your-org-id'
HARNESS_PROJECT_ID = 'your-project-id'
HARNESS_ACCOUNT_URL = 'https://your-account.harness.io'
HARNESS_API_KEY = credentials('harness-api-key')

SOURCE_TYPE = 'docker'
DOCKER_USERNAME = credentials('dockerhub_user')
DOCKER_PASSWORD = credentials('dockerhub_pass')

TARGET_IMAGE = "docker.io/your-dockerhub-user/your-repository:${BUILD_NUMBER}"

OIDC_PROVIDER = 'non-harness'
FULCIO_URL = 'your-harness-fulcio-endpoint'

SIGNING_IMAGE = 'harness/ssca-artifact-signing-plugin:0.68.2'
DOCKER_ARGS = '-v /var/run/docker.sock:/var/run/docker.sock --entrypoint='
}

stages {
stage('Build & push image') {
steps {
sh '''
docker login -u "${DOCKER_USERNAME}" -p "${DOCKER_PASSWORD}"
docker pull nginx:alpine
docker tag nginx:alpine "${TARGET_IMAGE}"
docker push "${TARGET_IMAGE}"
'''
}
}

stage('Artifact Signing') {
agent {
docker {
image "${SIGNING_IMAGE}"
args "${DOCKER_ARGS}"
reuseNode true
}
}
environment {
SIGNING_SOURCE = "${TARGET_IMAGE}"
}
steps {
sh 'docker login -u "${DOCKER_USERNAME}" -p "${DOCKER_PASSWORD}"'
withCredentials([string(
credentialsId: 'jenkins-oidc-id-token',
variable: 'PLUGIN_NON_HARNESS_OIDC_TOKEN'
)]) {
sh '/bin/ssca-artifact-signing-plugin jenkins-sign'
}
}
}

stage('Artifact Verification') {
agent {
docker {
image "${SIGNING_IMAGE}"
args "${DOCKER_ARGS}"
reuseNode true
}
}
environment {
SIGNING_SOURCE = "${TARGET_IMAGE}"
}
steps {
sh 'docker login -u "${DOCKER_USERNAME}" -p "${DOCKER_PASSWORD}"'
withCredentials([string(
credentialsId: 'jenkins-oidc-id-token',
variable: 'PLUGIN_NON_HARNESS_OIDC_TOKEN'
)]) {
sh '/bin/ssca-artifact-signing-plugin jenkins-verify'
}
}
}
}
}
```
    SOURCE_TYPE    = 'local'
    ARTIFACT_WORKSPACE = "${env.WORKSPACE}/artifacts/scs-sample-app.zip"
    PLUGIN_WORKSPACE  = "${env.WORKSPACE}/artifacts/scs-sample-app.zip"
    ARTIFACT_NAME   = "${env.WORKSPACE}/artifacts/scs-sample-app.zip"
    ARTIFACT_VERSION  = "local-${env.BUILD_NUMBER}"

    SIGNING_IMAGE = 'harness/ssca-artifact-signing-plugin:0.68.2'
    DOCKER_ARGS  = '--entrypoint='
  }

  stages {
    stage('Build artifact') {
      steps {
        sh '''
          mkdir -p artifacts
          echo "Sample artifact build ${BUILD_NUMBER}" > artifacts/scs-sample-app.zip
          ls -la artifacts/scs-sample-app.zip
        '''
      }
    }

    stage('Artifact Signing') {
      agent {
        docker {
          image "${SIGNING_IMAGE}"
          args "${DOCKER_ARGS}"
          reuseNode true
        }
      }
      steps {
        withCredentials([string(
          credentialsId: 'jenkins-oidc-id-token',
          variable: 'PLUGIN_NON_HARNESS_OIDC_TOKEN'
        )]) {
          sh '/bin/ssca-artifact-signing-plugin jenkins-sign'
        }
      }
    }

    stage('Artifact Verification') {
      agent {
        docker {
          image "${SIGNING_IMAGE}"
          args "${DOCKER_ARGS}"
          reuseNode true
        }
      }
      steps {
        withCredentials([string(
          credentialsId: 'jenkins-oidc-id-token',
          variable: 'PLUGIN_NON_HARNESS_OIDC_TOKEN'
        )]) {
          sh '/bin/ssca-artifact-signing-plugin jenkins-verify'
        }
      }
    }
  }
}
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Modern software development involves multiple tools and processes for building, storing, and distributing software artifacts. As artifacts move across development environments, registries, and deployment stages, ensuring their authenticity and integrity becomes increasingly important. Without a reliable way to verify artifacts, it can be difficult to determine whether they originate from a trusted source or have been modified during distribution.

Harness Software Supply Chain Security \(SCS\) integrates with Jenkins to provide artifact verification capabilities during pipeline execution. Artifact verification helps establish trust in software artifacts by validating their signatures and confirming their authenticity and integrity. This allows you to incorporate artifact verification into your existing Jenkins workflows, verifying artifacts before they are distributed or deployed.

The artifact verification capability supports container images and local \(non-container\) artifacts. You can use it to verify artifacts produced by your build pipelines and ensure they have not been tampered with after signing. This helps reduce the risk of using untrusted or modified artifacts and strengthens security across the software supply chain.