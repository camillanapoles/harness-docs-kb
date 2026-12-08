---
title: "sign-artifacts-with-harness-jenkins-ci-cd"
path: /software-supply-chain-assurance/use-scs/artifact-security/sign-verify/artifact-signing-and-verification-using-jenkins-ci-cd/sign-artifacts-with-harness-jenkins-ci-cd.md
depth: 5
in_degree: 2
out_degree: 6
images_b64: 0
---
## What will you learn in this topic?Direct link to heading(what-will-you-learn-in-this-topic)

By the end of this topic, you will be able to:
- Set up Harness Jenkins CI/CD integration for artifact signing from your SCS project.
- Configure artifact signing in your Jenkins pipeline for container images and local \(non-container\) artifacts.
- Configure keyless, key-based, or Secret Manager signing methods in your Jenkinsfile.
- Generate and associate cryptographic signatures with artifacts during Jenkins pipeline execution to establish their authenticity and integrity.

## Before you beginDirect link to heading(before-you-begin)

Make a note of the following before you proceed with signing artifacts using Jenkins CI/CD:
- Understand how to create Harness API keys using Personal API Keys or Service Account API Keys. Go to [Manage API Keys](../../../../../harness-platform/use-harness-platform/automation/api/manage-api-keys.md) and to create either key type.
- If you are using key-based or Secret Manager signing or verification, create or configure a Cosign key pair before configuring the pipeline. Go to [Quickstart Signing and Verifying with Cosign](https://docs.sigstore.dev/quickstart/quickstart-cosign/#quickstart-signing-and-verifying-with-cosign) to understand how to generate a local key pair or create one using a supported KMS provider. The key should be generated using Cosign of type `ecdsa-P256`. You do not need to install Cosign separately on your Jenkins agent if you are using the Harness SCS container image, which includes Cosign.
- If you plan to use Secret Manager attestation, store your signing key in a supported secret manager. Currently, Harness supports HashiCorp Vault. For Jenkins, configure the required key reference and Vault address using Jenkins credentials, and map them to the pipeline environment variables `KMS_KEY` and `VAULT_ADDR`, respectively. You do not need to configure a Harness Secret Manager connector. Go to [Add a HashiCorp Vault secret manager](../../../../../harness-platform/use-harness-platform/secrets/secrets-management/add-a-hashicorp-vault-secret-manager.md) to configure HashiCorp Vault.
- Ensure Docker is installed and configured in your environment to run Jenkins.
- Install the [Docker Pipeline plugin](https://plugins.jenkins.io/docker-workflow/) to run Harness SCS container images as steps in your Jenkins pipeline. Go to [Managing Plugins](https://www.jenkins.io/doc/book/managing/plugins/) to understand how to install plugins in Jenkins.
- If you plan to use keyless artifact signing, install the [OpenID Connect Provider Plugin](https://plugins.jenkins.io/oidc-provider/) to enable Jenkins to provide an OpenID Connect \(OIDC\) identity token for signing the artifact. Go to [Managing Plugins](https://www.jenkins.io/doc/book/managing/plugins/) to understand how to install plugins in Jenkins.

## Understand artifact signing with Harness Jenkins CI/CDDirect link to heading(understand-artifact-signing-with-harness-jenkins-ci-cd)

Harness SCS integrates with Jenkins by running containerized Harness SCS execution images as steps in your Jenkins pipeline. These execution images enable you to automate software supply chain security tasks within your Jenkins pipelines. You can sign software artifacts as part of your existing Jenkins workflows without requiring a dedicated Harness Jenkins plugin.

The artifact signing capability signs container images and local \(non-container\) artifacts during pipeline execution. Signing an artifact establishes its authenticity and integrity, allowing you to verify that the artifact has not been tampered with and that it originates from a trusted source. This helps establish trust in software artifacts as they move through the software supply chain.

Harness supports three signing methods: keyless, key-based, and Secret Manager. Keyless signing uses an OpenID Connect \(OIDC\) identity, eliminating the need to manage long-lived signing keys. Key-based signing uses a Cosign key pair that you manage. Secret Manager signing uses a signing key stored in a supported secret manager, such as HashiCorp Vault.

The following table provides a structured overview of why artifact signing is used, when you should sign artifacts, and how you can leverage signatures within Harness SCS to establish trust in your software artifacts.

Why use it?

When to use it?

How can you leverage it?

Establish the authenticity and integrity of software artifacts and help protect them against tampering.

When you want to sign container images or local \(non-container\) artifacts as part of your Jenkins pipeline.

Use artifact signatures to verify that artifacts originate from a trusted source and have not been modified before distribution or deployment.

## Set up Harness Jenkins CI/CDDirect link to heading(set-up-harness-jenkins-ci-cd)

Before configuring artifact signing in your Jenkins pipeline, set up Harness Jenkins CI/CD from your SCS project. The setup guides you through generating or selecting a Harness API key and provides a Jenkins pipeline snippet with your Harness account URL, account ID, organization ID, and project ID already populated. It also includes placeholders for Jenkins credentials and SLSA generation settings. Copy the snippet into your Jenkinsfile and update the remaining configuration values as needed.

To set up Harness Jenkins CI/CD, complete the following steps:
1. Navigate to the **Integrations** page under the **Manage** section from the sidebar navigation of your SCS account.
2. Click the `Add Integration` button to go to the **Configure Integration** page. Alternatively, you can access this page by clicking **Get Started > Get Started** from the sidebar navigation of your SCS account.
3. Scroll down to the Jenkins collapsible and click it to expand.
4. Click the `Configure` button under **Configure Jenkins CI/CD in your pipeline to generate SBOM and SLSA, and sign artifacts** to open the **Configure Integration** page, where the Artifact Security feature cards are displayed.
5. Click the **Sign Artifacts** card to open the **Sign Artifacts** sidepanel.
6. Click the `Go to Key Generation` button to create the Harness API key required to configure Harness Jenkins CI/CD.
  - Select **Using Service Account** from the dropdown to create the API key using a service account. Go to to create the key.
  - Select **Using Personal Account** from the dropdown to create a personal API key. Personal API keys are created at the account level and inherit the permissions assigned to your user account. Go to [Manage API Keys](../../../../../harness-platform/use-harness-platform/automation/api/add-and-manage-api-keys.md) to create a personal API key.
7. Click **Copy** in the upper-right corner of the code block to copy the generated Jenkins CI/CD configuration, and then paste it into your Jenkinsfile.

## Configure artifact signing in Jenkins CI/CDDirect link to heading(configure-artifact-signing-in-jenkins-ci-cd)

After setting up Harness Jenkins CI/CD, configure artifact signing in your `Jenkinsfile` using the Harness SCS execution image. Add the required Jenkins credentials, specify the target artifact, and configure the signing settings based on the signing method you want to use. During pipeline execution, the Harness SCS execution image signs the specified artifact and makes the signature available for verification.

Complete the following steps to configure artifact signing:
1.
2.
3.
4.
5.
6.
7.

### Step 1: Add the required Jenkins credentialsDirect link to heading(step-1-add-the-required-jenkins-credentials)

Before configuring the artifact signing stage, add the following credential to Jenkins. You can reference this credential in your `Jenkinsfile` using its credential ID.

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

For example, the `environment` block should look like this:

In this example:
- `HARNESS_ACCOUNT_ID`, `HARNESS_ORG_ID`, `HARNESS_PROJECT_ID`, and `HARNESS_ACCOUNT_URL` identify your Harness account and project scope.
- `HARNESS_API_KEY` references the API key stored in Jenkins Credentials. The pipeline uses this key to authenticate with Harness.

### Step 2: Specify the Harness SCS execution imageDirect link to heading(step-2-specify-the-harness-scs-execution-image)

Specify the Harness SCS artifact signing execution image in the `environment` block of your `Jenkinsfile`. This image contains the tooling required to run the artifact signing operation during pipeline execution.

Define the execution image using an environment variable so that you can reference it in the artifact signing stage.

For example, add the following variable to the `environment` block:

The `SSCA_IMAGE` variable specifies the Harness SCS artifact signing execution image. You can reference this variable in the `agent` configuration of the artifact signing stage to run the signing operation.

### Step 3: Specify the target artifactDirect link to heading(step-3-specify-the-target-artifact)

Before configuring the artifact signing stage, specify the target artifact to sign. The target can be a container image stored in a supported container registry or a local \(non-container\) artifact available in the Jenkins workspace.

The artifact signing stage uses the target details to identify the artifact to sign. For container images, specify the registry type and the complete image reference, including the registry, repository, and tag. For local artifacts, specify the artifact path and version in the Jenkins workspace.

#### Sign a container imageDirect link to heading(sign-a-container-image)

To sign a container image, ensure it is available in a supported container registry. Specify the registry type using `SOURCE_TYPE` and the complete image reference using `TARGET_IMAGE`. The artifact signing stage uses `SIGNING_SOURCE` to identify the image to sign.

Harness SCS supports the following container registries:
The registry-specific configuration is described below.

To sign an image stored in Docker Hub, specify the registry type and the complete image reference. Configure Docker Hub credentials in Jenkins to authenticate with the registry.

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

Identifies the container image to sign.

`${TARGET_IMAGE}`

The following example shows how to specify the Docker Hub image and credentials in the `environment` block of your `Jenkinsfile`:

Add a build and push stage to pull the base image, tag it with the target image reference, and push it to Docker Hub:

The `Build & push image` stage authenticates with Docker Hub using the configured credentials. It then pulls the `nginx:alpine` base image, tags it with the value of `TARGET_IMAGE`, and pushes the tagged image to Docker Hub. The image reference includes the Jenkins build number so that each pipeline execution publishes a uniquely tagged image. The artifact signing stage uses this same image reference as `SIGNING_SOURCE`.

In the artifact signing stage, set `SIGNING_SOURCE` to the target image:

Authenticate with Docker Hub using the configured credentials before running the artifact signing stage. For more information, go to [Docker Hub documentation](https://docs.docker.com/docker-hub/quickstart/).

To sign an image stored in Amazon ECR, specify the ECR registry URL, repository, AWS region, and image tag. Configure AWS credentials in Jenkins to authenticate with ECR.

`ecr`

`ECR_REGISTRY_FULL`

ECR registry URL and repository path.

`211125722538.dkr.ecr.us-east-1.amazonaws.com/scs-automation-test`

`ECR_REPO_NAME`

ECR repository name.

`scs-automation-test`

`AWS_REGION`

AWS region where the ECR repository is hosted.

`us-east-1`

Complete ECR image reference, including the repository and tag.

`${ECR_REGISTRY_FULL}:1-ecr-kl`

`${PLUGIN_IMAGE}`

Add the following variables to the `environment` block of your `Jenkinsfile`:

Add a build and push stage to create the image, authenticate with ECR, and push the image to the repository:

The `Build & push image` stage creates a Docker image and publishes it to the specified ECR repository. It first generates a Dockerfile using the `alpine:3.19` base image and adds the Jenkins build number as a label. The stage then retrieves an ECR authentication token using the AWS CLI and uses it to log in to the registry. If the repository does not already exist, the stage attempts to create it. Finally, it builds the image, tags it with the target image reference, and pushes it to ECR.

In the artifact signing stage, set `SIGNING_SOURCE` to the image reference used by the signing plugin. In the keyless ECR example, the pipeline uses `PLUGIN_IMAGE`:

The pipeline uses the AWS CLI to retrieve an ECR authentication token and log in to the registry before building and pushing the image. For more information, go to [Amazon ECR documentation](https://docs.aws.amazon.com/AmazonECR/latest/userguide/registry_auth.md).

To sign an image stored in ACR, specify the ACR login server, repository name, and image tag. Configure the Azure service principal credentials in Jenkins to authenticate with ACR.

`acr`

`ACR_LOGIN_SERVER`

`sscatest.azurecr.io`

`ACR_REPO_NAME`

Repository name in ACR.

`CLIENT_ID`

Azure service principal client ID.

Jenkins credential ID: `acr_client_id`

`CLIENT_SECRET`

Azure service principal client secret.

Jenkins credential ID: `acr_client_secret`

`TENANT_ID`

Azure tenant ID associated with the service principal.

Your Azure tenant ID

Complete ACR image reference, including the repository and tag.

`sscatest.azurecr.io/scs-automation-test:1-acr-kp`

Add a build and push stage to create the image, authenticate with ACR using the service principal credentials, and push the image to the repository:

The `Build & push image` stage creates the Docker image and publishes it to ACR. It first validates that the ACR login server is configured and generates a Dockerfile using the `alpine:3.19` base image. The stage then authenticates with ACR using the Azure service principal credentials configured in Jenkins. After authentication, it builds the image using `TARGET_IMAGE` as its tag and pushes the image to the specified ACR repository.

For more information, go to [Authenticate with an Azure container registry using a service principal](https://learn.microsoft.com/en-us/azure/container-registry/container-registry-auth-service-principal).

To sign an image stored in HAR, specify the HAR repository path and the complete image reference, including the registry URL and tag. Configure HAR credentials in Jenkins to authenticate with the registry.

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

Add a build and push stage to build the image, push it to Docker Hub, tag it for HAR, and push it to HAR:

The `Build & push image` stage builds the image and publishes it to HAR. It first authenticates with Docker Hub and builds the image using the `alpine:3.19` base image. The stage pushes this image to Docker Hub, which acts as the source registry in this example. It then authenticates with HAR, tags the image with the HAR repository reference, and pushes it to HAR. The resulting image is available in HAR for the subsequent artifact signing stage.

In the artifact signing stage, set `SIGNING_SOURCE` to the complete HAR image reference:

For more information about pushing container images to Harness Artifact Registry, go to [Artifact Registry and Continuous Integration](../../../../../artifact-registry/use-artifact-registry/platform-integrations/ci-ar-integrations.md).

#### Sign a local \(non-container\) artifactDirect link to heading(sign-a-local-non-container-artifact)

To sign a local \(non-container\) artifact, first prepare the artifact in the Jenkins workspace. Specify the artifact path and version in your `Jenkinsfile`. The path must point to the artifact that you want to sign.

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

Version assigned to the local artifact.

`v1`

Add a preparation stage to create the artifact in the Jenkins workspace. The following example creates a sample application directory and packages it as a ZIP file:

The `Prepare artifact` stage creates a sample application and packages it as a ZIP file in the Jenkins workspace. It first creates the application and artifacts directories, then writes the sample application's `package.json`, `package-lock.json`, and README files. The stage packages the application directory into `scs-sample-app.zip`. It uses the `zip` utility when available, falls back to the Java `jar` utility, and installs `zip` if neither is available. The resulting ZIP file is stored at the path specified by `ARTIFACT_WORKSPACE` and is used as the input to the artifact signing stage.

Ensure that the artifact is available at the specified path in the Jenkins workspace before running the artifact signing stage.

### Step 4: Include the artifact signing stageDirect link to heading(step-4-include-the-artifact-signing-stage)

Add an artifact signing stage to your `Jenkinsfile`. This stage runs the Harness SCS artifact-signing execution image and executes the signing command on the artifact specified in Step 3.

Configure the stage to use the `SIGNING_IMAGE` and `DOCKER_ARGS` variables defined earlier. Set `SIGNING_SOURCE` to the container image reference when signing a container artifact. For local artifacts, the signing stage uses the artifact details already defined in the pipeline, so you do not need to set `SIGNING_SOURCE`.

The following example shows the structure of an artifact signing stage for a container image:

The `agent` block runs the stage within the Harness SCS artifact-signing execution image. The `reuseNode true` setting allows the stage to reuse the existing Jenkins workspace, including artifacts prepared or pushed by an earlier stage.

The `SIGNING_SOURCE` variable identifies the container image to sign. Ensure it points to the same image reference built and pushed in the earlier stage.

The registry authentication and signing credentials depend on the registry and signing method you use. Configure these in the `steps` block as described in .

For local artifacts, use the same execution image and signing command, but omit the `SIGNING_SOURCE` environment variable. Ensure that the artifact path and related variables are available in the pipeline.

### Step 5: Configure the signing method in the JenkinsfileDirect link to heading(step-5-configure-the-signing-method-in-the-jenkinsfile)

Artifact signing establishes the authenticity and integrity of the target artifact. Harness SCS supports three signing methods: keyless, key-based, and Secret Manager.

To configure artifact signing, add the credentials and environment variables required by your selected signing method to the Jenkinsfile.

Configure the signing method that best fits how you manage signing keys:
- **:** Uses an OpenID Connect \(OIDC\) identity to sign the artifact. It does not require a long-lived signing key.
- **:** Uses a Cosign key pair. The private key and its password are provided through Jenkins Credentials.
- **:** Uses a signing key stored in a supported secret manager, such as HashiCorp Vault.

Keyless signing uses an OIDC identity to sign the target artifact. The Jenkins pipeline obtains an OIDC token and makes it available to the artifact signing command. The command uses this token to establish the signing identity.

Configure the following environment variables:

`OIDC_PROVIDER`

Specifies the OIDC provider used to obtain the signing identity. Set this to `non-harness` for the Jenkins configuration shown here.

`FULCIO_URL`

Specifies the Harness Fulcio certificate authority endpoint used to issue the signing certificate.

The `FULCIO_URL` must point to the Harness Fulcio endpoint configured for your Harness environment. For example:

Add the OIDC token to Jenkins Credentials and reference it in the pipeline using its credential ID.

`jenkins-oidc-id-token`

OIDC token used to establish the signing identity.

To add the credential, navigate to **Manage Jenkins > Credentials** and create a new credential. Store the OIDC token as a **Secret text** credential and use `jenkins-oidc-id-token` as its ID. For detailed instructions, go to [Using Credentials in Jenkins](https://www.jenkins.io/doc/book/using/using-credentials/).

The following example shows how to configure keyless signing in the artifact signing stage:
- `OIDC_PROVIDER` and `FULCIO_URL` specify the OIDC provider and Harness Fulcio endpoint.
- `withCredentials` retrieves the OIDC token from Jenkins Credentials and exposes it through `PLUGIN_NON_HARNESS_OIDC_TOKEN`.
- `SIGNING_SOURCE` identifies the container image to sign.
- `jenkins-sign` signs the specified artifact using the OIDC identity.

Key-based signing uses a Cosign key pair to sign the target artifact. Store the private key and its password in Jenkins Credentials before configuring the pipeline.

Configure the following Jenkins credentials:

`cosign-private-key`

Cosign private key used to sign the artifact.

`cosign-password`

Password for the Cosign private key.

To add the credentials, navigate to **Manage Jenkins > Credentials** and create two **Secret text** credentials. Store the private key using the ID `cosign-private-key` and its password using the ID `cosign-password`. For detailed instructions, go to [Using Credentials in Jenkins](https://www.jenkins.io/doc/book/using/using-credentials/).

The following example shows how to configure key-based signing in the artifact signing stage:
- `cosign-private-key` provides the Cosign private key through `SSCA_ARTIFACT_SIGNING_COSIGN_PRIVATE_KEY`.
- `cosign-password` provides the private key password through `SSCA_ARTIFACT_SIGNING_COSIGN_PASSWORD`.
- `SIGNING_SOURCE` identifies the container image to sign.
- `jenkins-sign` uses the provided Cosign key pair to sign the artifact.

Secret Manager signing uses a signing key stored in a supported secret manager. The Jenkins examples use HashiCorp Vault to retrieve the signing key.

`KMS_KEY`

Name or URI of the signing key stored in the secret manager.

`VAULT_ADDR`

Address of the HashiCorp Vault instance.

`VAULT_TOKEN`

Token used to authenticate with HashiCorp Vault.

Add the Vault token to Jenkins Credentials as a **Secret text** credential with the ID `vault-token`. For detailed instructions, go to [Using Credentials in Jenkins](https://www.jenkins.io/doc/book/using/using-credentials/).

The following example shows how to configure the Vault settings in the environment block of your Jenkinsfile:

The following example shows how to configure Secret Manager signing in the artifact signing stage:
- `VAULT_ADDR` specifies the HashiCorp Vault instance.
- `VAULT_TOKEN` provides the credential used to authenticate with Vault.
- `KMS_KEY` identifies the signing key stored in Vault.
- `SIGNING_SOURCE` identifies the container image to sign.
- `jenkins-sign` uses the configured secret manager key to sign the artifact.

### Step 6: Review the JenkinsfileDirect link to heading(step-6-review-the-jenkinsfile)

After configuring the target artifact and signing method, review your `Jenkinsfile` to ensure that all required variables, credentials, and pipeline stages are configured correctly.

The following example shows a Jenkins pipeline that builds and pushes a container image to Docker Hub, and then signs the image using keyless signing with Harness SCS.
- The `environment` block defines the Harness account details, API key, Docker Hub credentials, target image, and signing configuration.
- The `Build & push image` stage prepares the container image and pushes it to Docker Hub.
- The `SIGNING_IMAGE` variable specifies the Harness SCS artifact signing execution image.
- The `agent` block runs the signing stage inside the Harness SCS execution image. The `reuseNode true` setting allows the stage to access the existing Jenkins workspace.
- The `SIGNING_SOURCE` variable identifies the container image to sign. It must reference the same image that the build stage pushed to the registry.
- The `withCredentials` block retrieves the Jenkins OIDC token and exposes it as `PLUGIN_NON_HARNESS_OIDC_TOKEN` for keyless signing.
- The `jenkins-sign` command runs the artifact signing operation.

If you use key-based or Secret Manager signing, replace the keyless credential configuration with the corresponding configuration described in . For local artifacts, configure `SOURCE_TYPE`, `ARTIFACT_WORKSPACE`, `PLUGIN_WORKSPACE`, `ARTIFACT_NAME`, and `ARTIFACT_VERSION` as described in . Do not set `SIGNING_SOURCE` for local artifacts.

### Step 7: Run the pipelineDirect link to heading(step-7-run-the-pipeline)

Save your changes to the `Jenkinsfile` and run the Jenkins pipeline. During execution, the pipeline builds and pushes the target artifact to the configured registry, or prepares the local artifact. The Artifact Signing stage then runs the `jenkins-sign` command using the selected signing method to generate a signature for the specified artifact. Go to [Getting started with Pipeline](https://www.jenkins.io/doc/book/pipeline/getting-started/) to learn how to run a Jenkins pipeline.

After the pipeline completes, open the build and select **Console Output** to review the execution logs. Verify that the build and push stage completed successfully, where applicable, and that the Artifact Signing stage ran without errors. For more information, go to [Viewing build logs](https://www.jenkins.io/doc/book/blueocean/pipeline-run-details/).

The Artifact Details page displays the generated SLSA provenance and its associated security results. The provenance is also automatically recorded in the , providing an immutable audit trail of the artifact lifecycle and the associated GitLab CI/CD pipeline execution. Go to [Artifact Overview](../../../../../software-supply-chain-assurance/use-scs/artifact-security/overview.md) to navigate through artifacts.

## Example Jenkinsfile for artifact signingDirect link to heading(example-jenkinsfile-for-artifact-signing)

Example Jenkinsfile for a container image

The following example demonstrates how to build and push a container image to Docker Hub and sign it using Harness SCS with keyless signing.
- The `Build & push image` stage pulls the `nginx:alpine` image, tags it with the target image reference, and pushes it to Docker Hub.
- The `SIGNING_IMAGE` variable specifies the Harness SCS artifact signing execution image.
- The `SIGNING_SOURCE` variable identifies the container image to sign.
- The `withCredentials` block retrieves the Jenkins OIDC token and exposes it as `PLUGIN_NON_HARNESS_OIDC_TOKEN`.
- The `jenkins-sign` command runs the artifact signing operation.

You can adapt this example to use other supported container registries, local artifacts, or a different signing method by updating the target artifact configuration, registry authentication, and signing credentials.

Example Jenkinsfile for a local \(non-container\) artifact

The following example demonstrates how to prepare a local ZIP artifact in a Jenkins pipeline and sign it using Harness SCS with keyless signing.
- `SOURCE_TYPE = 'local'` specifies that the target is a non-container artifact.
- `ARTIFACT_WORKSPACE` specifies the artifact path in the Jenkins workspace.
- `PLUGIN_WORKSPACE` specifies the workspace path accessible to the Harness SCS execution image.
- `ARTIFACT_NAME` identifies the artifact file.
- `ARTIFACT_VERSION` specifies the artifact version.
- The `Prepare artifact` stage creates the sample application files and packages them into `scs-sample-app.zip`.
- The `SIGNING_IMAGE` variable specifies the Harness SCS artifact signing execution image.
- The `withCredentials` block retrieves the Jenkins OIDC token and exposes it as `PLUGIN_NON_HARNESS_OIDC_TOKEN`.
- The `jenkins-sign` command signs the local artifact.

Because the target is a local artifact, this example does not configure `SIGNING_SOURCE` or perform registry authentication.

## Next stepsDirect link to heading(next-steps)
- [Verify Artifacts with Jenkins CI/CD](../../../../../software-supply-chain-assurance/use-scs/artifact-security/sign-verify/artifact-signing-and-verification-using-jenkins-ci-cd/verify-artifacts-with-harness-jenkins-ci-cd.md) - Learn how to verify artifact signatures to confirm the authenticity and integrity of software artifacts before deployment.
- [Generate SLSA with Harness Jenkins CI/CD](../../../../../software-supply-chain-assurance/use-scs/artifact-security/slsa/slsa-using-jenkins-ci-cd/generate-slsa-using-harness-jenkins-ci-cd.md) - Learn how to generate and attest SLSA provenance for software artifacts during pipeline execution.
- [Verify SLSA with Jenkins CI/CD](../../../../../software-supply-chain-assurance/use-scs/artifact-security/slsa/slsa-using-jenkins-ci-cd/verify-slsa-using-harness-jenkins-ci-cd.md) - Learn how to verify SLSA provenance and validate the integrity of software artifacts before promotion or deployment.

| [Previous Artifact Signing and Verification using Jenkins CI/CD](../../../../../software-supply-chain-assurance/use-scs/artifact-security/sign-verify/artifact-signing-and-verification-using-jenkins-ci-cd.md) | [Next Verify Artifacts with Harness Jenkins CI/CD](../../../../../software-supply-chain-assurance/use-scs/artifact-security/sign-verify/artifact-signing-and-verification-using-jenkins-ci-cd/verify-artifacts-with-harness-jenkins-ci-cd.md) |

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
```bash
stage('Build & push image') {
steps {
sh '''
docker login -u "${DOCKER_USERNAME}" -p "${DOCKER_PASSWORD}"
docker pull nginx:alpine
docker tag nginx:alpine "${TARGET_IMAGE}"
docker push "${TARGET_IMAGE}"
echo "Pushed: ${TARGET_IMAGE}"
'''
}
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
ECR_REGISTRY_FULL = "${env.ECR_REGISTRY ?: '211125722538.dkr.ecr.us-east-1.amazonaws.com/scs-automation-test'}"
ECR_REPO_NAME = 'scs-automation-test'
AWS_REGION = "${env.AWS_REGION ?: 'us-east-1'}"

TARGET_IMAGE = "${ECR_REGISTRY_FULL}:${BUILD_NUMBER}-ecr-kl"
}
```
```bash
stage('Build & push image') {
steps {
sh '''
set -eux
ECR_REGISTRY="${ECR_REGISTRY_FULL}"
ECR_HOST="${ECR_REGISTRY%%/*}"
TARGET_IMAGE="${ECR_REGISTRY}:${BUILD_NUMBER}-ecr-kl"

printf 'FROM alpine:3.19\\nLABEL build="%s"\\n' "$BUILD_NUMBER" > Dockerfile

ECR_TOKEN=$(docker run --rm \

-e AWS_ACCESS_KEY_ID \

-e AWS_SECRET_ACCESS_KEY \

amazon/aws-cli:latest \

ecr get-login-password --region "$AWS_REGION")

echo "$ECR_TOKEN" | docker login --username AWS --password-stdin "$ECR_HOST"

docker run --rm \

ecr create-repository \

--repository-name scs-automation-test \

--region "$AWS_REGION" 2>/dev/null || true

docker build -t "$TARGET_IMAGE" .
docker push "$TARGET_IMAGE"
echo "$ECR_TOKEN" > "${WORKSPACE}/.ecr_token"
'''
}
}
```
```
environment {
SIGNING_SOURCE = "${PLUGIN_IMAGE}"
}
```
```
environment {
SOURCE_TYPE = 'acr'
ACR_LOGIN_SERVER = "${env.ACR_REGISTRY ?: 'sscatest.azurecr.io'}"
ACR_REPO_NAME = 'scs-automation-test'
CLIENT_ID = credentials('acr_client_id')
CLIENT_SECRET = credentials('acr_client_secret')
TENANT_ID = "${env.AZURE_TENANT_ID ?: 'your-azure-tenant-id'}"

TARGET_IMAGE = "${ACR_LOGIN_SERVER}/${ACR_REPO_NAME}:${BUILD_NUMBER}-acr-kl"
}
```
```php
stage('Build & push image') {
steps {
sh '''
set -eux
TARGET_IMAGE="${ACR_LOGIN_SERVER}/${ACR_REPO_NAME}:${BUILD_NUMBER}-acr-kl"

echo "$CLIENT_SECRET" | docker login "$ACR_LOGIN_SERVER" \

-u "$CLIENT_ID" --password-stdin

docker build -t "$TARGET_IMAGE" .
docker push "$TARGET_IMAGE"
'''
}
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
```bash
stage('Build & push image') {
steps {
withCredentials([
string(credentialsId: 'dockerhub_user', variable: 'DH_USER'),
string(credentialsId: 'dockerhub_pass', variable: 'DH_PASS')
]) {
sh '''
set -eux
printf 'FROM alpine:3.19\\nLABEL build="%s"\\n' "$BUILD_NUMBER" > Dockerfile

echo "$DH_PASS" | docker login -u "$DH_USER" --password-stdin

docker build -t "autosscauser/jenkins-scs-automation-test:${BUILD_NUMBER}-har-kl" .
docker push "autosscauser/jenkins-scs-automation-test:${BUILD_NUMBER}-har-kl"

echo "$DOCKER_PASSWORD" | docker login pkg.qa0.harness.io \

-u "$DOCKER_USERNAME" --password-stdin

docker tag \

"autosscauser/jenkins-scs-automation-test:${BUILD_NUMBER}-har-kl" \

"pkg.qa0.harness.io/${HAR_REPO_PATH}:${BUILD_NUMBER}-har-kl"

docker push "pkg.qa0.harness.io/${HAR_REPO_PATH}:${BUILD_NUMBER}-har-kl"
'''
}
}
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
```bash
stage('Prepare artifact') {
steps {
sh '''
set -eu
rm -rf "${WORKSPACE}/sample-app" "${WORKSPACE}/artifacts"
mkdir -p "${WORKSPACE}/sample-app" "${WORKSPACE}/artifacts"

cat > "${WORKSPACE}/sample-app/package.json" << 'PKGJSON'
{
"name": "scs-sample-app",
"version": "1.0.0",
"description": "Sample app for SCS non-container testing",
"dependencies": {
"express": "4.18.2",
"lodash": "4.17.21",
"axios": "1.6.2",
"moment": "2.29.4",
"uuid": "9.0.0"
}
}
PKGJSON

cat > "${WORKSPACE}/sample-app/package-lock.json" << 'LOCKJSON'
{
"name": "scs-sample-app",
"version": "1.0.0",
"lockfileVersion": 2,
"requires": true,
"packages": {
"": {
"name": "scs-sample-app",
"version": "1.0.0",
"dependencies": {
"express": "4.18.2",
"lodash": "4.17.21",
"axios": "1.6.2",
"moment": "2.29.4",
"uuid": "9.0.0"
}
}
}
}
LOCKJSON

echo "SCS Jenkins non-container keyless sample" > "${WORKSPACE}/sample-app/README.txt"

OUT="${WORKSPACE}/artifacts/scs-sample-app.zip"
if command -v zip >/dev/null 2>&1; then
(cd "${WORKSPACE}" && zip -r "$OUT" sample-app)
elif command -v jar >/dev/null 2>&1; then
(cd "${WORKSPACE}" && jar cf "$OUT" sample-app)
else
apt-get update -qq
apt-get install -y --no-install-recommends zip -qq
(cd "${WORKSPACE}" && zip -r "$OUT" sample-app)
fi

ls -la "$OUT"
'''
}
}
```
```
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
// Authenticate with the container registry.
// Configure the signing credentials.
sh '/bin/ssca-artifact-signing-plugin jenkins-sign'
}
}
```
```
environment {
OIDC_PROVIDER = 'non-harness'
FULCIO_URL = 'https://your-harness-account-url/gateway/harness-fulcio/'
}
```
```
stage('Artifact Signing - Sign') {
agent {
docker {
image "${SIGNING_IMAGE}"
args "${DOCKER_ARGS}"
reuseNode true
}
}

steps {
// Authenticate with the container registry, if required.
withCredentials([
string(
credentialsId: 'jenkins-oidc-id-token',
variable: 'PLUGIN_NON_HARNESS_OIDC_TOKEN'
)
]) {
sh '/bin/ssca-artifact-signing-plugin jenkins-sign'
}
}
}
```
```
stage('Artifact sign') {
agent {
docker {
image "${SIGNING_IMAGE}"
args "${DOCKER_ARGS}"
reuseNode true
}
}

steps {
// Authenticate with the container registry, if required.
withCredentials([
string(
credentialsId: 'cosign-private-key',
variable: 'SSCA_ARTIFACT_SIGNING_COSIGN_PRIVATE_KEY'
),
string(
credentialsId: 'cosign-password',
variable: 'SSCA_ARTIFACT_SIGNING_COSIGN_PASSWORD'
)
]) {
sh '/bin/ssca-artifact-signing-plugin jenkins-sign'
}
}
}
```
```
environment {
VAULT_ADDR = 'https://your-vault-address'
VAULT_TOKEN = credentials('vault-token')
KMS_KEY = 'your-cosign-signing-key'
}
```
  steps {
    // Authenticate with the container registry, if required.
    sh '/bin/ssca-artifact-signing-plugin jenkins-sign'
  }
}
```
```bash
pipeline {
  agent any

  environment {
    HARNESS_ACCOUNT_ID = 'your-account-id'
    HARNESS_ORG_ID   = 'your-org-id'
    HARNESS_PROJECT_ID = 'your-project-id'
    HARNESS_ACCOUNT_URL = 'https://your-account.harness.io'
    HARNESS_API_KEY   = credentials('harness-api-key')

    SOURCE_TYPE  = 'docker'
    DOCKER_USERNAME = credentials('dockerhub-user')
    DOCKER_PASSWORD = credentials('dockerhub-password')

    TARGET_IMAGE = "docker.io/your-username/your-image:${env.BUILD_NUMBER}"

    OIDC_PROVIDER = 'non-harness'
    FULCIO_URL = 'https://your-account.harness.io/gateway/harness-fulcio/'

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
      stages {
        stage('Artifact Signing - Sign') {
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
      }
    }
  }
}
```
SOURCE_TYPE = 'local'
ARTIFACT_VERSION = 'v1'
ARTIFACT_WORKSPACE = "${env.WORKSPACE}/artifacts/scs-sample-app.zip"
PLUGIN_WORKSPACE = "${env.WORKSPACE}/artifacts/scs-sample-app.zip"
ARTIFACT_NAME = "${env.WORKSPACE}/artifacts/scs-sample-app.zip"

SIGNING_IMAGE = 'harness/ssca-artifact-signing-plugin:0.68.2'
DOCKER_ARGS = '--entrypoint='
}

stages {
stage('Prepare artifact') {
steps {
sh '''
set -eu
rm -rf "${WORKSPACE}/sample-app" "${WORKSPACE}/artifacts"
mkdir -p "${WORKSPACE}/sample-app" "${WORKSPACE}/artifacts"

cat > "${WORKSPACE}/sample-app/package-lock.json" << 'LOCKJSON'
{
"name": "scs-sample-app",
"version": "1.0.0",
"lockfileVersion": 2,
"requires": true,
"packages": {
"": {
"name": "scs-sample-app",
"version": "1.0.0",
"dependencies": {
"express": "4.18.2",
"lodash": "4.17.21",
"axios": "1.6.2",
"moment": "2.29.4",
"uuid": "9.0.0"
}
},
"node_modules/express": { "version": "4.18.2", "resolved": "https://registry.npmjs.org/express/-/express-4.18.2.tgz" },
"node_modules/lodash": { "version": "4.17.21", "resolved": "https://registry.npmjs.org/lodash/-/lodash-4.17.21.tgz" },
"node_modules/axios": { "version": "1.6.2", "resolved": "https://registry.npmjs.org/axios/-/axios-1.6.2.tgz" },
"node_modules/moment": { "version": "2.29.4", "resolved": "https://registry.npmjs.org/moment/-/moment-2.29.4.tgz" },
"node_modules/uuid": { "version": "9.0.0", "resolved": "https://registry.npmjs.org/uuid/-/uuid-9.0.0.tgz" }
}
}
LOCKJSON

OUT="${WORKSPACE}/artifacts/scs-sample-app.zip"
if command -v zip >/dev/null 2>&1; then
(cd "${WORKSPACE}" && zip -r "$OUT" sample-app)
elif command -v jar >/dev/null 2>&1; then
(cd "${WORKSPACE}" && jar cf "$OUT" sample-app)
else
apt-get update -qq && apt-get install -y --no-install-recommends zip -qq
(cd "${WORKSPACE}" && zip -r "$OUT" sample-app)
fi
ls -la "$OUT"
'''
}
}

stage('Artifact Signing') {
stages {
stage('Artifact Signing - Sign') {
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
}
}
}
}
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Modern software development involves multiple tools and processes for building, storing, and distributing software artifacts. As artifacts move across development environments, registries, and deployment stages, establishing their authenticity and integrity becomes increasingly important. Without a reliable way to verify artifacts, it can be difficult to determine whether they originate from a trusted source or have been modified during distribution.

Harness Software Supply Chain Security \(SCS\) integrates with Jenkins to provide artifact signing capabilities during pipeline execution. Artifact signing helps establish trust in software artifacts by enabling verification of their authenticity and integrity. This allows you to incorporate artifact trust into your existing Jenkins workflows without separating the signing process from your build and distribution activities.

The artifact signing capability supports container images and local \(non-container\) artifacts. You can use it to establish the trustworthiness of artifacts produced by your build pipelines and verify their integrity before they are distributed or deployed. This helps reduce the risk of using tampered or untrusted artifacts and strengthens security across the software supply chain.