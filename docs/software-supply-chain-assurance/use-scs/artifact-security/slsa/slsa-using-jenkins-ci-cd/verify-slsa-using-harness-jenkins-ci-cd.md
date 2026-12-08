---
title: "verify-slsa-using-harness-jenkins-ci-cd"
path: /software-supply-chain-assurance/use-scs/artifact-security/slsa/slsa-using-jenkins-ci-cd/verify-slsa-using-harness-jenkins-ci-cd.md
depth: 5
in_degree: 6
out_degree: 6
images_b64: 0
---
## What will you learn in this topic?Direct link to heading(what-will-you-learn-in-this-topic)

By the end of this topic, you will be able to:
- Set up Harness Jenkins CI/CD integration from your SCS project.
- Configure SLSA provenance verification in your Jenkins pipeline.
- Specify the target artifact and configure the verification settings in your Jenkinsfile.
- Verify existing SLSA provenance during Jenkins pipeline execution to validate its authenticity against the configured signing identity.

## Before you beginDirect link to heading(before-you-begin)

Make a note of the following before you proceed with verifying SLSA provenance using Jenkins CI/CD:
- Ensure that you have already generated and attested SLSA provenance for the target artifact using Harness SCS. SLSA verification validates the existing provenance against the configured signing identity and verifies its authenticity. It does not generate new provenance. Go to [Generate SLSA using Harness Jenkins CI/CD](../../../../../software-supply-chain-assurance/use-scs/open-source-management/slsa-using-jenkins-ci-cd/generate-slsa-with-harness-jenkins-ci-cd.md) to learn how to generate and attest SLSA provenance using Jenkins CI/CD.
- Understand how to create Harness API keys using Personal API Keys or Service Account API Keys. Go to [Manage API Keys](../../../../../harness-platform/use-harness-platform/automation/api/manage-api-keys.md) and to create either key type.
- If you are using key-based or Secret Manager signing or verification, create or configure a Cosign key pair before configuring the pipeline. Go to [Quickstart Signing and Verifying with Cosign](https://docs.sigstore.dev/quickstart/quickstart-cosign/#quickstart-signing-and-verifying-with-cosign) to understand how to generate a local key pair or create one using a supported KMS provider. The key should be generated using Cosign of type `ecdsa-P256`. You do not need to install Cosign separately on your Jenkins agent if you are using the Harness SCS container image, which includes Cosign.
- If you plan to use Secret Manager verification, store your signing key in a supported secret manager. Currently, Harness supports HashiCorp Vault. For Jenkins, configure the required key reference and Vault address using Jenkins credentials, and map them to the pipeline environment variables `KMS_KEY` and `VAULT_ADDR`, respectively. You do not need to configure a Harness Secret Manager connector. Go to [Add a HashiCorp Vault secret manager](../../../../../harness-platform/use-harness-platform/secrets/secrets-management/add-a-hashicorp-vault-secret-manager.md) to configure HashiCorp Vault.
- Ensure Docker is installed and configured in your environment to run Jenkins.
- Install the [Docker Pipeline plugin](https://plugins.jenkins.io/docker-workflow/) to run Harness SCS container images as steps in your Jenkins pipeline. Go to [Managing Plugins](https://www.jenkins.io/doc/book/managing/plugins/) to understand how to install plugins in Jenkins.
- If you plan to use keyless SLSA verification, install the [OpenID Connect Provider Plugin](https://plugins.jenkins.io/oidc-provider/) to enable Jenkins to provide an OpenID Connect \(OIDC\) identity token for verifying the attested SLSA. Go to [Managing Plugins](https://www.jenkins.io/doc/book/managing/plugins/) to understand how to install plugins in Jenkins.

## Understand SLSA verification with Harness Jenkins CI/CDDirect link to heading(understand-slsa-verification-with-harness-jenkins-ci-cd)

Harness SCS integrates with Jenkins by running containerized SCS execution images as steps in your Jenkins pipelines. This enables you to automate software supply chain security tasks as part of your Jenkins workflows, helping you build, verify, and govern software artifacts without adding custom implementation to your CI/CD process.

SLSA verification validates the provenance associated with a container image or local artifact during pipeline execution. It checks whether the provenance was signed using a trusted identity or verification key and whether the artifact originated from the expected build process. This helps you identify artifacts with missing, invalid, or untrusted provenance before they proceed through subsequent stages of your pipeline.

Harness supports keyless, key-based, and Secret Manager verification methods. By verifying provenance as part of your Jenkins workflow, you can establish trust in software artifacts, strengthen software supply chain security, and ensure that only artifacts with valid provenance are promoted or deployed.

The following table provides a structured overview of why SLSA provenance verification is important, when it should be performed, and how it can be leveraged within Harness SCS to validate the authenticity and integrity of software artifacts.

Why use it?

When to use it?

How can you leverage it?

Verify the authenticity and integrity of software artifacts using SLSA provenance.

When you want to ensure that artifacts originate from a trusted build process before promotion or deployment.

Run SLSA provenance verification in your Jenkins pipeline to prevent artifacts with invalid or untrusted provenance from progressing through your delivery workflow.

## Set up Harness Jenkins CI/CDDirect link to heading(set-up-harness-jenkins-ci-cd)

Before configuring SLSA generation in your Jenkins pipeline, set up Harness Jenkins CI/CD from your SCS project. The setup guides you through generating or selecting a Harness API key and provides a Jenkins pipeline snippet with your Harness account URL, account ID, organization ID, and project ID already populated. It also includes placeholders for Jenkins credentials and SLSA generation settings. Copy the snippet into your Jenkinsfile and update the remaining configuration values as needed.

To set up Harness Jenkins CI/CD, complete the following steps:
1. Navigate to the **Integrations** page under the **Manage** section from the sidebar navigation of your SCS account.
2. Click the `Add Integration` button to go to the **Configure Integration** page. Alternatively, you can access this page by clicking **Get Started > Get Started** from the sidebar navigation of your SCS account.
3. Scroll down to the Jenkins collapsible and click it to expand.
4. Click the `Configure` button under **Configure Jenkins CI/CD in your pipeline to generate SBOM and SLSA, and sign artifacts** to open the **Configure Integration** page, where the Artifact Security feature cards are displayed.
5. Click the **Verify SLSA** card to open the **SLSA Verification** sidepanel.
6. Click the `Go to Key Generation` button to create the Harness API key required to configure Harness Jenkins CI/CD.
  - Select **Using Service Account** from the dropdown to create the API key using a service account. Go to to create the key.
  - Select **Using Personal Account** from the dropdown to create a personal API key. Personal API keys are created at the account level and inherit the permissions assigned to your user account. Go to [Manage API Keys](../../../../../harness-platform/use-harness-platform/automation/api/add-and-manage-api-keys.md) to create a personal API key.
7. Click **Copy** in the upper-right corner of the code block to copy the generated Jenkins CI/CD configuration, and then paste it into your Jenkinsfile.

## Configure SLSA verification in Jenkins CI/CDDirect link to heading(configure-slsa-verification-in-jenkins-ci-cd)

After setting up Harness Jenkins CI/CD, configure SLSA verification in your `Jenkinsfile` using the Harness SCS execution image. Add the required Jenkins credentials, specify the target artifact, and configure the SLSA verification settings. Select the verification method that matches the method used to sign the SLSA provenance. During pipeline execution, the Harness SCS execution image verifies the provenance associated with the specified target artifact and validates it against the configured signing identity or verification key.

Complete the following steps to configure SLSA verification:
1.
2.
3.
4.
5.
6.
7. Run the pipeline

### Step 1: Add the required Jenkins credentialsDirect link to heading(step-1-add-the-required-jenkins-credentials)

Before configuring the SLSA Verification stage, add the following credential to Jenkins. You can reference this credential in your `Jenkinsfile` using its credential ID.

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

Harness SCS uses a containerized execution image to verify SLSA provenance within your Jenkins pipeline. This image provides the execution environment and commands required to verify the provenance associated with the specified target artifact.

Specify the Harness SCS execution image in the `environment` block of your `Jenkinsfile`.

Variable

`SLSA_IMAGE`

Harness SCS execution image used to run the SLSA verification operation.

`harness/slsa-plugin:0.68.2`

The following example shows how to specify the execution image:

Use the same `SLSA_IMAGE` when configuring the SLSA verification stage in Step 4. The stage uses this image to run the SLSA provenance verification operation.

### Step 3: Specify the target artifactDirect link to heading(step-3-specify-the-target-artifact)

Before configuring the SLSA Verification stage, specify the target artifact for which you want to verify SLSA provenance. The target can be a container image stored in a supported container registry or a non-container \(local\) artifact.

The SLSA Verification stage uses the target details to identify the artifact and verify its associated provenance. Ensure that you have already generated and attested SLSA provenance for the target artifact using Harness SCS.

For container images, configure a build and push stage in your `Jenkinsfile` to build and push the image to the target registry. The image must be available in the registry before the SLSA attestation and verification stages run. Use the same image reference, including the registry, repository, and tag, in the build, attestation, and verification stages. Configure the registry-specific credentials in Jenkins so that the pipeline can authenticate with the registry.

For local artifacts, ensure that the artifact is available in the Jenkins workspace and specify its path and version in your `Jenkinsfile`.

#### Verify SLSA for a container imageDirect link to heading(verify-slsa-for-a-container-image)

To verify SLSA provenance for a container image, specify the container registry hosting the image and its complete image reference in your `Jenkinsfile`. Use the `SLSA_SOURCE` variable to identify the image whose provenance you want to verify.

Harness SCS supports the following container registries in the Jenkins examples:
The registry-specific configuration is described below.

To verify SLSA provenance for an image stored in Docker Hub, configure your Docker Hub credentials in Jenkins. Specify the Docker Hub repository and image tag using the `TARGET_IMAGE` variable.

`SOURCE_TYPE`

Identifies the container registry hosting the image.

`docker`

`DOCKER_USERNAME`

Docker Hub username used to authenticate with the registry.

Jenkins credential ID: `dockerhub_user`

`DOCKER_PASSWORD`

Docker Hub password or access token used to authenticate with the registry.

Jenkins credential ID: `dockerhub_pass`

Complete Docker Hub image reference, including the repository and tag.

`docker.io/autosscauser/jenkins-scs-automation-test:1-kl`

The following example shows how to specify the Docker Hub image and credentials in the `environment` block of your `Jenkinsfile`:

Configure a build and push stage to build the image and push it to Docker Hub. The following example uses the `TARGET_IMAGE` variable defined above:

Use the same image reference for `SLSA_SOURCE` in both the SLSA attestation and verification stages:

Before running the verification command, authenticate with Docker Hub using the configured credentials:

To verify SLSA provenance for an image stored in Amazon ECR, configure AWS credentials in Jenkins. Specify the ECR registry, repository, and image tag. The pipeline uses the AWS CLI to retrieve an authentication token and log in to ECR before running the verification stage.

`ecr`

`ECR_REGISTRY_FULL`

ECR registry URL and repository path.

`211125722538.dkr.ecr.us-east-1.amazonaws.com/scs-automation-test`

`AWS_REGION`

AWS region where the ECR repository is hosted.

`us-east-1`

`AWS_ACCESS_KEY_ID`

AWS access key ID used to authenticate with ECR.

Jenkins credential ID: `aws_access_key_id`

`AWS_SECRET_ACCESS_KEY`

AWS secret access key used to authenticate with ECR.

Jenkins credential ID: `aws_secret_access_key`

`SLSA_SOURCE`

Complete ECR image reference, including the repository and tag.

`${ECR_REGISTRY_FULL}:1-ecr-kms`

The following example shows how to specify the ECR image and credentials in the `environment` block of your `Jenkinsfile`:

Configure a build and push stage to build the image and push it to ECR. Authenticate with ECR using the AWS CLI before pushing the image. Ensure that the image reference used in this stage matches `SLSA_SOURCE`.

Add the following build and push stage after configuring the ECR variables. It authenticates with ECR using the AWS CLI, creates the repository if it does not exist, builds the image, and pushes it to ECR.

The pipeline saves the ECR authentication token in `${WORKSPACE}/.ecr_token`. The subsequent SLSA attestation and verification stages use this token to authenticate with ECR.

Before running the verification stage, authenticate with ECR again so that the verification stage can access the image. Use the same image reference for which SLSA provenance was generated.

To verify SLSA provenance for an image stored in Azure Container Registry \(ACR\), configure your ACR service principal credentials in Jenkins. Specify the ACR login server, repository name, and image tag to identify the target image.

`acr`

`ACR_LOGIN_SERVER`

ACR login server hosting the image.

`sscatest.azurecr.io`

`ACR_REPO_NAME`

Name of the ACR repository containing the image.

`scs-automation-test`

`CLIENT_ID`

Azure service principal client ID used to authenticate with ACR.

Jenkins credential ID: `acr_client_id`

`CLIENT_SECRET`

Azure service principal client secret used to authenticate with ACR.

Jenkins credential ID: `acr_client_secret`

`TENANT_ID`

Azure tenant ID associated with the service principal.

Your Azure tenant ID

Complete ACR image reference, including the repository and tag.

`sscatest.azurecr.io/scs-automation-test:1-acr-kl`

The following example shows how to specify the ACR image and credentials in the `environment` block of your `Jenkinsfile`:

Configure a build and push stage to build the image and push it to ACR. Authenticate with ACR using the configured service principal credentials before building and pushing the image:

Before running the verification command, authenticate with ACR using the configured service principal credentials:

To verify SLSA provenance for an image stored in HAR, configure the HAR credentials in Jenkins. Specify the HAR repository path and use the complete image reference, including the registry URL and tag, in the SLSA verification stage.

`har`

HAR username used to authenticate with the registry.

Jenkins credential ID: `har_user`

HAR password or access token used to authenticate with the registry.

Jenkins credential ID: `har_pass`

`HAR_REPO_PATH`

HAR account, registry, and repository path.

`account-id/registry-name/repository-name`

Complete HAR image reference, including the registry URL and tag.

`pkg.harness.io/account-id/registry-name/repository-name:1-har-kms`

`HAR_REGISTRY_URL`

HAR registry URL where the container image is stored.

`your-har-registry-url`

The following example shows how to specify the HAR image and credentials in the `environment` block of your `Jenkinsfile`:

Add the following build and push stage:

Authenticate with HAR using the configured credentials before pushing the image. Ensure that the image reference matches `SLSA_SOURCE` in the attestation and verification stages.

Before running the verification stage, authenticate with HAR using the configured credentials:

The verification stage must use the same HAR image reference for which SLSA provenance was generated.

#### Verify SLSA provenance for a non-container artifactDirect link to heading(verify-slsa-provenance-for-a-non-container-artifact)

To verify SLSA provenance for a local \(non-container\) artifact, ensure that the artifact is available in the Jenkins workspace. Specify the artifact path and version in your `Jenkinsfile`.

Specify the following artifact details:

Identifies the artifact source.

`local`

`ARTIFACT_WORKSPACE`

Path to the local artifact in the Jenkins workspace.

`${WORKSPACE}/artifacts/scs-sample-app.zip`

`PLUGIN_WORKSPACE`

Workspace path used by the Harness SCS execution image.

`ARTIFACT_NAME`

Artifact name or path associated with the provenance.

`ARTIFACT_VERSION`

Version associated with the local artifact.

`local-orch-kp-${BUILD_NUMBER}`

The following example shows how to specify the local artifact details in the `environment` block of your `Jenkinsfile`:

Ensure that the local artifact is available at the specified workspace path before running the SLSA Verification stage. The artifact details must match those used when generating its SLSA provenance.

### Step 4: Include the SLSA verification stageDirect link to heading(step-4-include-the-slsa-verification-stage)

After preparing the target artifact and configuring its registry or workspace details, add the SLSA Verification stage to your `Jenkinsfile`. This stage runs the Harness SCS command to verify the SLSA provenance associated with the specified artifact.

In the stage, the `agent` block specifies the Harness SLSA execution image configured in . Use `SLSA_IMAGE` for this stage. Do not use `SSCA_IMAGE` or `SIGNING_IMAGE`, as the SLSA Verification stage runs in its own execution image.

The `environment` block identifies the target artifact and enables SLSA verification. For container images, provide the complete image reference through `SLSA_SOURCE`. For local artifacts, use the artifact path and version configured in . Set `VERIFY_SLSA` to `true` to enable provenance verification.

The following example shows the structure of the SLSA Verification stage for a container image:
- `agent` specifies the Harness SLSA execution image that runs the provenance verification command.
- `SLSA_IMAGE` identifies the execution image as `harness/slsa-plugin:0.68.2`.
- `DOCKER_ARGS` provides the Docker execution arguments configured in Step 2.
- `SLSA_SOURCE` specifies the complete container image reference configured in Step 3.
- `VERIFY_SLSA` enables SLSA provenance verification.
- `jenkins-verify` runs the SLSA verification operation.

Before running the verification command, authenticate with the container registry hosting the target image. Use the registry credentials and login command configured in . The ECR, ACR, and HAR examples must authenticate with their respective registries before running the command.

For a local artifact, configure the stage with the local artifact details:

For local artifacts, the verification stage uses the artifact path and version configured in . Ensure that the artifact is available at the specified workspace path when the verification stage runs.

### Step 5: Configure the SLSA verification methodDirect link to heading(step-5-configure-the-slsa-verification-method)

SLSA verification validates the authenticity and integrity of the generated provenance. Harness SCS supports three verification methods: keyless, key-based, and Secret Manager.

To configure SLSA verification, keep `VERIFY_SLSA` set to `true` in the SLSA Verification stage. Then, configure the credentials and environment variables required by your selected verification method.

Configure the verification method that corresponds to the attestation method used when generating the SLSA provenance:
- **:** Uses an OpenID Connect \(OIDC\) identity to verify the signing identity associated with the provenance.
- **:** Uses the Cosign public key corresponding to the private key used to sign the SLSA provenance.
- **:** Uses the signing key stored in a supported secret manager, such as HashiCorp Vault.

Keyless verification uses an OIDC identity to verify the signing identity associated with the generated SLSA provenance. The Jenkins pipeline obtains an OIDC token and makes it available to the SLSA verification command.

Use the same OIDC provider and Harness Fulcio endpoint configured during SLSA attestation.

Add the OIDC token to Jenkins Credentials and reference it in the pipeline using its credential ID.

`jenkins-oidc-id-token`

OIDC token used to establish the verification identity.

To add the credential, navigate to **Manage Jenkins > Credentials** and create a new credential. Store the OIDC token as a **Secret text** credential and use `jenkins-oidc-id-token` as its ID. For detailed instructions, go to [Using Credentials in Jenkins](https://www.jenkins.io/doc/book/using/using-credentials/).

The following example shows how to configure keyless verification in the SLSA Verification stage:
- `jenkins-oidc-id-token` provides the OIDC token stored in Jenkins Credentials.
- `withCredentials` retrieves the OIDC token and exposes it through `PLUGIN_NON_HARNESS_OIDC_TOKEN`.
- `VERIFY_SLSA` enables SLSA provenance verification.
- `jenkins-verify` verifies the SLSA provenance using the OIDC identity.

Key-based verification uses the Cosign public key corresponding to the private key used during SLSA attestation. Store the public key in Jenkins Credentials before configuring the pipeline.

Configure the following Jenkins credential:

`cosign-public-key`

Cosign public key used to verify the SLSA provenance signature.

To add the credential, navigate to **Manage Jenkins > Credentials** and create a new credential. Store the public key as a **Secret text** credential and use `cosign-public-key` as its ID. For detailed instructions, go to [Using Credentials in Jenkins](https://www.jenkins.io/doc/book/using/using-credentials/).

The following example shows how to configure key-based verification in the SLSA Verification stage:
- `cosign-public-key` provides the Cosign public key through `SSCA_SLSA_VERIFICATION_COSIGN_PUBLIC_KEY`.
- `VERIFY_SLSA` enables SLSA provenance verification.
- `jenkins-verify` verifies the SLSA provenance using the provided public key.

Ensure that the public key corresponds to the private key used to generate the SLSA attestation.

Secret Manager verification uses the signing key stored in a supported secret manager. The Jenkins examples use HashiCorp Vault to retrieve the signing key.

Configure the following environment variables:

`VERIFY_SLSA`

Enables SLSA provenance verification. Set this to `true`.

`KMS_KEY`

Name or URI of the signing key stored in the secret manager.

`VAULT_ADDR`

Address of the HashiCorp Vault instance.

`VAULT_TOKEN`

Token used to authenticate with HashiCorp Vault.

Add the Vault token to Jenkins Credentials as a **Secret text** credential with the ID `vault-token`. For detailed instructions, go to [Using Credentials in Jenkins](https://www.jenkins.io/doc/book/using/using-credentials/).

The following example shows how to configure the Vault settings in the environment block of your `Jenkinsfile`:

The following example shows how to configure Secret Manager verification in the SLSA Verification stage:
- `VAULT_ADDR` specifies the HashiCorp Vault instance.
- `VAULT_TOKEN` provides the credential used to authenticate with Vault.
- `KMS_KEY` identifies the signing key stored in Vault.
- `VERIFY_SLSA` enables SLSA provenance verification.
- `jenkins-verify` verifies the SLSA provenance using the configured secret manager key.

### Step 6: Review the JenkinsfileDirect link to heading(step-6-review-the-jenkinsfile)

After configuring the target artifact and the SLSA Verification stage, review your `Jenkinsfile` to ensure that all required settings and stages are included. The pipeline must build and push the target image or generate the local artifact before running the SLSA Verification stage. Ensure that SLSA provenance has already been generated and attested for the same artifact.

The following example shows the key sections of a Jenkins pipeline configured to verify SLSA provenance for a container image:
- `environment` **block:** Defines the Harness account details, API key, SLSA execution image, target image, and Docker execution arguments.
- **Build and push image stage:** Builds the container image and pushes it to the configured registry. The image reference must match `TARGET_IMAGE` and the artifact for which SLSA provenance was generated.
- `agent` **block:** Specifies the Harness SLSA execution image used to verify provenance.
- `SLSA_SOURCE`**:** Identifies the container image whose SLSA provenance is being verified.
- `VERIFY_SLSA`**:** Enables SLSA provenance verification.
- `jenkins-verify`**:** Runs the SLSA verification operation.

Before running the verification command, authenticate with the container registry using the credentials configured for that registry in . For ECR, ACR, HAR, and Docker Hub, include the corresponding registry login command in the verification stage.

If you configure a verification method in , include its corresponding credentials and environment variables in the pipeline. For local artifacts, use the artifact build stage and the artifact details configured in instead of the container image reference.

### Step 7: Run the pipelineDirect link to heading(step-7-run-the-pipeline)

Save your changes to the `Jenkinsfile` and run the Jenkins pipeline. During execution, the pipeline builds and pushes the target artifact or prepares the local artifact in the Jenkins workspace. The SLSA Verification stage then runs the `jenkins-verify` command to verify the SLSA provenance associated with the specified artifact.

Ensure that SLSA provenance has already been generated and attested for the target artifact using Harness SCS. The verification stage uses the configured verification method to validate the provenance before the artifact proceeds through subsequent pipeline stages. Go to [Getting started with Pipeline](https://www.jenkins.io/doc/book/pipeline/getting-started/) to learn how to run a Jenkins pipeline.

After the pipeline completes, open the build and select **Console Output** to review the execution logs. Verify that the build and push stage completed successfully and that the SLSA Verification stage ran without errors. For more information, go to [Viewing build logs](https://www.jenkins.io/doc/book/blueocean/pipeline-run-details/).

After successful verification, open the corresponding artifact in Harness SCS to review its artifact details and associated security results. You can also review the artifact's lifecycle and related pipeline execution in the [Chain of Custody](../../../../../docs/software-supply-chain-assurance/index.md) view.

## Example Jenkinsfile for SLSA verificationDirect link to heading(example-jenkinsfile-for-slsa-verification)

Example Jenkinsfile for a container image

The following example uses Docker Hub to demonstrate SLSA verification for a container image. It builds and pushes the image, generates and attests its SLSA provenance, and then verifies the provenance.
- **Build and push image / Build artifact:** Prepares the target artifact before SLSA attestation and verification.
- `SLSA_IMAGE`**:** Specifies the Harness SLSA execution image, `harness/slsa-plugin:0.68.2`.
- `SLSA_SOURCE`**:** Identifies the container image whose provenance is being verified. For local artifacts, the artifact details are provided through the pipeline environment.
- `VERIFY_SLSA`**:** Enables SLSA provenance verification.
- `jenkins-attest`**:** Generates and attests SLSA provenance for the target artifact.
- `jenkins-verify`**:** Verifies the generated SLSA provenance using the configured verification method.
- `withCredentials`**:** Retrieves the OIDC token from Jenkins Credentials and exposes it through `PLUGIN_NON_HARNESS_OIDC_TOKEN`.

For key-based or Secret Manager verification, replace the OIDC credential configuration with the corresponding settings described in . For other container registries, use the registry-specific authentication configuration described in .

Example Jenkinsfile for a local artifact

The following example demonstrates SLSA verification for a local artifact. It creates the artifact in the Jenkins workspace, generates and attests its SLSA provenance, and then verifies the provenance.

## Next stepsDirect link to heading(next-steps)
- [Generate SBOM with Jenkins CI/CD](../../../../../software-supply-chain-assurance/use-scs/open-source-management/sbom-using-jenkins-ci-cd/generate-sbom-with-harness-jenkins-ci-cd.md): Generate, attest, and upload SBOMs to Harness SCS during pipeline execution.
- [Enforce SBOM policies with Jenkins CI/CD](../../../../../software-supply-chain-assurance/use-scs/open-source-management/sbom-using-jenkins-ci-cd/enforce-policies-with-harness-jenkins-ci-cd.md): Verify SBOM attestations and enforce software supply chain policies during pipeline execution.
- [Ingest SBOM with Jenkins CI/CD](../../../../../software-supply-chain-assurance/use-scs/open-source-management/sbom-using-jenkins-ci-cd/ingest-sbom-with-harness-jenkins-ci-cd.md): Upload existing SBOMs generated by external tools or build processes to Harness SCS.

| [Previous Generate SLSA using Harness Jenkins CI/CD](../../../../../software-supply-chain-assurance/use-scs/artifact-security/slsa/slsa-using-jenkins-ci-cd/generate-slsa-using-harness-jenkins-ci-cd.md) | [Next Open Source Management](../../../../../software-supply-chain-assurance/use-scs/open-source-management.md) |

Last updated 6 days ago

Was this helpful?
```
environment {
  SLSA_IMAGE = 'harness/slsa-plugin:0.68.2'
}
```
```
environment {
  SOURCE_TYPE   = 'docker'
  DOCKER_USERNAME = credentials('dockerhub_user')
  DOCKER_PASSWORD = credentials('dockerhub_pass')

  TARGET_IMAGE = "docker.io/autosscauser/jenkins-scs-automation-test:${env.BUILD_NUMBER}-kl"
}
```
```php
stage('Build & push image') {
  steps {
    sh '''
      set -eux
      echo "$DOCKER_PASSWORD" | docker login -u "$DOCKER_USERNAME" --password-stdin
      printf 'FROM alpine:3.19\\nLABEL build="%s"\\n' "$BUILD_NUMBER" > Dockerfile
      docker build -t "$TARGET_IMAGE" .
      docker push "$TARGET_IMAGE"
    '''
  }
}
```
```bash
sh 'echo "$DOCKER_PASSWORD" | docker login -u "$DOCKER_USERNAME" --password-stdin'
```
```
environment {
  SOURCE_TYPE      = 'ecr'
  ECR_REGISTRY_FULL   = '211125722538.dkr.ecr.us-east-1.amazonaws.com/scs-automation-test'
  AWS_REGION      = 'us-east-1'
  AWS_ACCESS_KEY_ID   = credentials('aws_access_key_id')
  AWS_SECRET_ACCESS_KEY = credentials('aws_secret_access_key')

  SLSA_SOURCE = "${ECR_REGISTRY_FULL}:${BUILD_NUMBER}-ecr-kms"
}
```
```bash
stage('Build & push image') {
  steps {
    sh '''
      set -eux
      ECR_REGISTRY="${ECR_REGISTRY_FULL}"
      test -n "$ECR_REGISTRY"
      ECR_HOST="${ECR_REGISTRY%%/*}"
      TARGET_IMAGE="${ECR_REGISTRY}:${BUILD_NUMBER}-ecr-kms"

      printf 'FROM alpine:3.19\\nLABEL build="%s"\\n' "$BUILD_NUMBER" > Dockerfile

      ECR_TOKEN=$(docker run --rm \

        -e AWS_ACCESS_KEY_ID \

        -e AWS_SECRET_ACCESS_KEY \

        amazon/aws-cli:latest \

        ecr get-login-password --region "$AWS_REGION")

      echo "$ECR_TOKEN" | docker login \

        --username AWS --password-stdin "$ECR_HOST"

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
  ACR_LOGIN_SERVER = "${env.ACR_REGISTRY ?: 'sscatest.azurecr.io'}"
  ACR_REPO_NAME  = 'scs-automation-test'
  SOURCE_TYPE   = 'acr'
  CLIENT_ID    = credentials('acr_client_id')
  CLIENT_SECRET  = credentials('acr_client_secret')
  TENANT_ID    = "${env.AZURE_TENANT_ID ?: 'your-tenant-id'}"

  TARGET_IMAGE = "${ACR_LOGIN_SERVER}/${ACR_REPO_NAME}:${BUILD_NUMBER}-acr-kl"
}
```
```php
stage('Build & push image') {
  steps {
    sh '''
      set -eux
      TARGET_IMAGE="${ACR_LOGIN_SERVER}/${ACR_REPO_NAME}:${BUILD_NUMBER}-acr-kl"
      printf 'FROM alpine:3.19\\nLABEL build="%s"\\n' "$BUILD_NUMBER" > Dockerfile
      echo "$CLIENT_SECRET" | docker login "$ACR_LOGIN_SERVER" -u "$CLIENT_ID" --password-stdin
      docker build -t "$TARGET_IMAGE" .
      docker push "$TARGET_IMAGE"
    '''
  }
}
```
```php
sh 'echo "$CLIENT_SECRET" | docker login "$ACR_LOGIN_SERVER" -u "$CLIENT_ID" --password-stdin'
```
```
environment {
  SOURCE_TYPE   = 'har'
  DOCKER_USERNAME = credentials('har_user')
  DOCKER_PASSWORD = credentials('har_pass')

  HAR_REPO_PATH = 'account-id/registry-name/repository-name'
  HAR_REGISTRY_URL = 'your-har-registry-url'
  SLSA_SOURCE  = "${HAR_REGISTRY_URL}/${HAR_REPO_PATH}:${BUILD_NUMBER}-har-kms"
}
```
```bash
stage('Build & push image') {
  steps {
    withCredentials([
      string(credentialsId: 'dockerhub_user', variable: 'DH_USER'),
      string(credentialsId: 'dockerhub_pass', variable: 'DH_PASS'),
      string(credentialsId: 'har_user', variable: 'HAR_USER'),
      string(credentialsId: 'har_pass', variable: 'HAR_PASS')
    ]) {
      sh '''
        set -eux
        printf 'FROM alpine:3.19\\nLABEL build="%s"\\n' "$BUILD_NUMBER" > Dockerfile

        echo "$DH_PASS" | docker login \

          -u "$DH_USER" --password-stdin

        docker build -t "autosscauser/jenkins-scs-automation-test:${BUILD_NUMBER}-har-kms" .
        docker push "autosscauser/jenkins-scs-automation-test:${BUILD_NUMBER}-har-kms"

        echo "$HAR_PASS" | docker login pkg.qa0.harness.io \

          -u "$HAR_USER" --password-stdin

        TARGET_IMAGE="pkg.qa0.harness.io/${HAR_REPO_PATH}:${BUILD_NUMBER}-har-kms"

        docker tag \

          "autosscauser/jenkins-scs-automation-test:${BUILD_NUMBER}-har-kms" \

          "$TARGET_IMAGE"

        docker push "$TARGET_IMAGE"
      '''
    }
  }
}
```
```bash
sh '''
  echo "$DOCKER_PASSWORD" | docker login pkg.qa0.harness.io \

    -u "$DOCKER_USERNAME" --password-stdin
'''
```
```
environment {
  SOURCE_TYPE    = 'local'
  ARTIFACT_WORKSPACE = "${env.WORKSPACE}/artifacts/scs-sample-app.zip"
  PLUGIN_WORKSPACE  = "${env.WORKSPACE}/artifacts/scs-sample-app.zip"
  ARTIFACT_NAME   = "${env.WORKSPACE}/artifacts/scs-sample-app.zip"
  ARTIFACT_VERSION  = "local-orch-kp-${env.BUILD_NUMBER}"
}
```
```
stage('SLSA verify') {
  agent {
    docker {
      image "${SLSA_IMAGE}"
      args "${DOCKER_ARGS}"
      reuseNode true
    }
  }

  steps {
    sh '/bin/slsa-plugin jenkins-verify'
  }
}
```
steps {
withCredentials([
string(
credentialsId: 'cosign-public-key',
variable: 'SSCA_SLSA_VERIFICATION_COSIGN_PUBLIC_KEY'
)
]) {
sh '/bin/slsa-plugin jenkins-verify'
}
}
}
```
```
environment {
VAULT_ADDR = 'https://vault.example.com'
VAULT_TOKEN = credentials('vault-token')
KMS_KEY = 'your-cosign-signing-key'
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

SLSA_IMAGE = 'harness/slsa-plugin:0.68.2'
TARGET_IMAGE = 'your-registry/your-repository:your-tag'
DOCKER_ARGS = '-v /var/run/docker.sock:/var/run/docker.sock --entrypoint='
}

stages {
stage('Build and push image') {
steps {
// Build and push the target image to the configured registry.
}
}

stage('SLSA Verification') {
agent {
docker {
image "${SLSA_IMAGE}"
args "${DOCKER_ARGS}"
reuseNode true
}
}

environment {
SLSA_SOURCE = "${TARGET_IMAGE}"
VERIFY_SLSA = 'true'
}

steps {
// Authenticate with the container registry before verification.
sh '/bin/slsa-plugin jenkins-verify'
}
}
}
}
```
    SOURCE_TYPE  = 'docker'
    DOCKER_USERNAME = credentials('dockerhub_user')
    DOCKER_PASSWORD = credentials('dockerhub_pass')

    TARGET_IMAGE = "docker.io/your-dockerhub-user/your-repository:${env.BUILD_NUMBER}"

    OIDC_PROVIDER = 'non-harness'
    FULCIO_URL  = 'https://your-account.harness.io/gateway/harness-fulcio/'

    SLSA_IMAGE = 'harness/slsa-plugin:0.68.2'
    DOCKER_ARGS = '-v /var/run/docker.sock:/var/run/docker.sock --entrypoint='
  }

  stages {
    stage('Build and push image') {
      steps {
        sh '''
          docker login -u "${DOCKER_USERNAME}" -p "${DOCKER_PASSWORD}"
          docker build -t "${TARGET_IMAGE}" .
          docker push "${TARGET_IMAGE}"
        '''
      }
    }

    stage('SLSA Attestation') {
      agent {
        docker {
          image "${SLSA_IMAGE}"
          args "${DOCKER_ARGS}"
          reuseNode true
        }
      }

      environment {
        SLSA_SOURCE = "${TARGET_IMAGE}"
        ATTEST_SLSA = 'true'
      }

      steps {
        sh 'docker login -u "${DOCKER_USERNAME}" -p "${DOCKER_PASSWORD}"'
        withCredentials([
          string(
            credentialsId: 'jenkins-oidc-id-token',
            variable: 'PLUGIN_NON_HARNESS_OIDC_TOKEN'
          )
        ]) {
          sh '/bin/slsa-plugin jenkins-attest'
        }
      }
    }

      steps {
        sh 'docker login -u "${DOCKER_USERNAME}" -p "${DOCKER_PASSWORD}"'
        withCredentials([
          string(
            credentialsId: 'jenkins-oidc-id-token',
            variable: 'PLUGIN_NON_HARNESS_OIDC_TOKEN'
          )
        ]) {
          sh '/bin/slsa-plugin jenkins-verify'
        }
      }
    }
  }
}
```bash
SOURCE_TYPE = 'local'
ARTIFACT_VERSION = "local-verification-${env.BUILD_NUMBER}"
ARTIFACT_WORKSPACE = "${env.WORKSPACE}/artifacts/scs-sample-app.zip"
PLUGIN_WORKSPACE = "${env.WORKSPACE}/artifacts/scs-sample-app.zip"
ARTIFACT_NAME = "${env.WORKSPACE}/artifacts/scs-sample-app.zip"

SLSA_IMAGE = 'harness/slsa-plugin:0.68.2'
DOCKER_ARGS = '--entrypoint='
}

stages {
stage('Build artifact') {
steps {
sh '''
set -eux
mkdir -p "${WORKSPACE}/artifacts"
echo "Sample application artifact" > "${ARTIFACT_WORKSPACE}"
ls -la "${ARTIFACT_WORKSPACE}"
'''
}
}

environment {
ATTEST_SLSA = 'true'
}

steps {
withCredentials([
string(
credentialsId: 'jenkins-oidc-id-token',
variable: 'PLUGIN_NON_HARNESS_OIDC_TOKEN'
)
]) {
sh '/bin/slsa-plugin jenkins-attest'
}
}
}

environment {
VERIFY_SLSA = 'true'
}

steps {
withCredentials([
string(
credentialsId: 'jenkins-oidc-id-token',
variable: 'PLUGIN_NON_HARNESS_OIDC_TOKEN'
)
]) {
sh '/bin/slsa-plugin jenkins-verify'
}
}
}
}
}
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Modern software supply chains rely on provenance to establish how software artifacts were built and where they originated. However, generating provenance alone is not enough. Without verifying its authenticity, organizations cannot determine whether an artifact was produced by a trusted build process or whether its provenance was modified or forged before deployment.

Harness Supply Chain Security \(SCS\) integrates with Jenkins by running containerized SCS execution images as steps in your Jenkins pipeline. This enables you to automate SLSA provenance verification for container images and local artifacts during pipeline execution, before they are promoted or deployed. By validating the provenance against trusted signing identities, you can establish confidence in your software artifacts and strengthen the security of your software supply chain.