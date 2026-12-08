---
title: "generate-slsa-using-harness-jenkins-ci-cd"
path: /software-supply-chain-assurance/use-scs/artifact-security/slsa/slsa-using-jenkins-ci-cd/generate-slsa-using-harness-jenkins-ci-cd.md
depth: 5
in_degree: 5
out_degree: 7
images_b64: 0
---
## What will you learn in this topic?Direct link to heading(what-will-you-learn-in-this-topic)

By the end of this topic, you will be able to:
- Set up Harness Jenkins CI/CD integration from your SCS project.
- Configure SLSA provenance generation in your Jenkins pipeline.
- Specify the target artifact and configure the provenance generation settings in your Jenkinsfile.
- Generate and attest SLSA provenance during Jenkins pipeline execution to establish the origin and build details of your artifacts.

## Before you beginDirect link to heading(before-you-begin)

Make a note of the following before you proceed with generating SLSA using Jenkins CI/CD:
- Understand how to create Harness API keys using Personal API Keys or Service Account API Keys. Go to [Manage API Keys](../../../../../harness-platform/use-harness-platform/automation/api/manage-api-keys.md) and to create either key type.
- If you are using key-based or Secret Manager signing or verification, create or configure a Cosign key pair before configuring the pipeline. Go to [Quickstart Signing and Verifying with Cosign](https://docs.sigstore.dev/quickstart/quickstart-cosign/#quickstart-signing-and-verifying-with-cosign) to understand how to generate a local key pair or create one using a supported KMS provider. The key should be generated using Cosign of type `ecdsa-P256`. You do not need to install Cosign separately on your Jenkins agent if you are using the Harness SCS container image, which includes Cosign.
- If you plan to use Secret Manager attestation, store your signing key in a supported secret manager. Currently, Harness supports HashiCorp Vault. For Jenkins, configure the required key reference and Vault address using Jenkins credentials, and map them to the pipeline environment variables `KMS_KEY` and `VAULT_ADDR`, respectively. You do not need to configure a Harness Secret Manager connector. Go to [Add a HashiCorp Vault secret manager](../../../../../harness-platform/use-harness-platform/secrets/secrets-management/add-a-hashicorp-vault-secret-manager.md) to configure HashiCorp Vault.
- Ensure Docker is installed and configured in your environment to run Jenkins.
- Install the [Docker Pipeline plugin](https://plugins.jenkins.io/docker-workflow/) to run Harness SCS container images as steps in your Jenkins pipeline. Go to [Managing Plugins](https://www.jenkins.io/doc/book/managing/plugins/) to understand how to install plugins in Jenkins.
- If you plan to use keyless SLSA attestation, install the [OpenID Connect Provider Plugin](https://plugins.jenkins.io/oidc-provider/) to enable Jenkins to provide an OpenID Connect \(OIDC\) identity token for signing the generated SLSA. Go to [Managing Plugins](https://www.jenkins.io/doc/book/managing/plugins/) to understand how to install plugins in Jenkins.

## Understand SLSA generation with Harness Jenkins CI/CDDirect link to heading(understand-slsa-generation-with-harness-jenkins-ci-cd)

Harness SCS integrates with Jenkins by running containerized Harness SCS execution images as steps in your Jenkins pipeline. These execution images enable you to automate software supply chain security tasks within your Jenkins pipelines. You can generate and attest SLSA provenance without requiring a dedicated Harness Jenkins plugin.

The SLSA generation capability generates provenance for container images and local \(non-container\) artifacts during pipeline execution. The provenance records information about the artifact and its build process. Harness SCS associates the generated provenance with the target artifact, helping you establish its origin and traceability.

You can also configure attestation to establish the authenticity and integrity of the generated provenance. Harness supports three attestation methods: keyless, key-based, and Secret Manager. Keyless attestation uses an OpenID Connect \(OIDC\) identity without requiring a long-lived signing key. Key-based attestation uses a Cosign key pair, while Secret Manager attestation uses a signing key stored in a supported secret manager, such as HashiCorp Vault.

The following table provides a structured overview of why SLSA provenance is generated, when it should be generated, and how it can be leveraged within Harness SCS to establish the origin and integrity of software artifacts.

Why use it?

When to use it?

How can you leverage it?

Generate verifiable provenance that records information about an artifact and its build process.

When you want to generate and attest SLSA provenance for container images or local \(non-container\) artifacts as part of your Jenkins pipeline.

Use the generated provenance to establish artifact origin, trace its build process, verify its authenticity and integrity, and support software supply chain security and compliance initiatives.

## Set up Harness Jenkins CI/CDDirect link to heading(set-up-harness-jenkins-ci-cd)

Before configuring SLSA generation in your Jenkins pipeline, set up Harness Jenkins CI/CD from your SCS project. The setup guides you through generating or selecting a Harness API key and provides a Jenkins pipeline snippet with your Harness account URL, account ID, organization ID, and project ID already populated. It also includes placeholders for Jenkins credentials and SLSA generation settings. Copy the snippet into your Jenkinsfile and update the remaining configuration values as needed.

To set up Harness Jenkins CI/CD, complete the following steps:
1. Navigate to the **Integrations** page under the **Manage** section from the sidebar navigation of your SCS account.
2. Click the `Add Integration` button to go to the **Configure Integration** page. Alternatively, you can access this page by clicking **Get Started > Get Started** from the sidebar navigation of your SCS account.
3. Scroll down to the Jenkins collapsible and click it to expand.
4. Click the `Configure` button under **Configure Jenkins CI/CD in your pipeline to generate SBOM and SLSA, and sign artifacts** to open the **Configure Integration** page, where the Artifact Security feature cards are displayed.
5. Click the **Generate SLSA** card to open the **SLSA Generation** sidepanel.
6. Click the `Go to Key Generation` button to create the Harness API key required to configure Harness Jenkins CI/CD.
  - Select **Using Service Account** from the dropdown to create the API key using a service account. Go to to create the key.
  - Select **Using Personal Account** from the dropdown to create a personal API key. Personal API keys are created at the account level and inherit the permissions assigned to your user account. Go to [Manage API Keys](../../../../../harness-platform/use-harness-platform/automation/api/add-and-manage-api-keys.md) to create a personal API key.
7. Click **Copy** in the upper-right corner of the code block to copy the generated Jenkins CI/CD configuration, and then paste it into your Jenkinsfile.

## Configure SLSA generation in Jenkins CI/CDDirect link to heading(configure-slsa-generation-in-jenkins-ci-cd)

After setting up Harness Jenkins CI/CD, configure SLSA generation in your `Jenkinsfile` using the Harness SCS execution image. Add the required Jenkins credentials, specify the target artifact, and configure the SLSA generation settings. You can also configure attestation to sign the generated SLSA provenance. During pipeline execution, the Harness SCS execution image generates provenance for the specified target and makes it available in the SCS module.

Complete the following steps to configure SLSA generation:
1.
2.
3.
4.
5.
6.
7.

SLSA generation supports container images and local \(non-container\) artifacts. For local artifacts, ensure that the artifact is available in the Jenkins workspace before the SLSA generation stage runs.

### Step 1: Add the required Jenkins credentialsDirect link to heading(step-1-add-the-required-jenkins-credentials)

Before configuring the SLSA Generation stage, add the following credential to Jenkins. You can reference this credential in your `Jenkinsfile` using its credential ID.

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

Additional credentials required for SLSA attestation depend on the attestation method you select. Configure them in if you use key-based or Secret Manager attestation.

### Step 2: Specify the Harness SCS execution imageDirect link to heading(step-2-specify-the-harness-scs-execution-image)

Harness SCS uses a containerized execution image to generate SLSA provenance within your Jenkins pipeline. This image provides the execution environment and commands required to generate provenance for the specified target artifact.

Specify the Harness SCS execution image in the `environment` block of your `Jenkinsfile`.

Variable

`SSCA_IMAGE`

Harness SCS execution image used to run the SLSA generation operation.

`harness/slsa-plugin:0.68.2`

The following example shows how to specify the execution image:

Use the same `SLSA_IMAGE` when configuring the SLSA generation stage in Step 4. The stage uses this image to run the SLSA provenance generation operation.

### Step 3: Specify the target artifactDirect link to heading(step-3-specify-the-target-artifact)

Before configuring the SLSA Generation stage, specify the target artifact for which you want to generate SLSA provenance. The target can be a container image stored in a supported container registry or a local \(non-container\) artifact.

The SLSA Generation stage uses the target details to identify the artifact and generate its provenance. For container images, configure the registry-specific credentials in Jenkins and specify the complete image reference, including the registry, repository, and tag. You must also build and push the image to the registry before running the SLSA Generation stage. For local artifacts, build the artifact and make it available in the Jenkins workspace. Specify its path and version in your `Jenkinsfile`.

#### Generate SLSA provenance for a container imageDirect link to heading(generate-slsa-provenance-for-a-container-image)

To generate SLSA provenance for a container image, add a build stage to your Jenkins pipeline. This stage builds the image, authenticates with the selected container registry, and pushes the image to the registry. The SLSA Generation stage then uses the same image reference to generate provenance.

Harness SCS supports the following container registries:
The registry-specific configuration is described below.

To generate SLSA provenance for an image stored in Docker Hub, configure Docker Hub credentials in Jenkins. Specify the complete image reference using the `TARGET_IMAGE` variable.

`SOURCE_TYPE`

Identifies the container registry hosting the image.

`docker`

`DOCKER_USERNAME`

Docker Hub username used to authenticate with the registry.

Jenkins credential ID: `dockerhub_user`

`DOCKER_PASSWORD`

Docker Hub password or access token used to authenticate with the registry.

Jenkins credential ID: `dockerhub_pass`

`TARGET_IMAGE`

Complete image reference, including the registry, repository, and tag.

`docker.io/autosscauser/jenkins-scs-automation-test:1-kl`

The following example shows how to specify the Docker Hub image and credentials in the `environment` block of your `Jenkinsfile`:

Add a build stage to build and push the image to Docker Hub:

The stage authenticates with Docker Hub using the configured credentials. It then builds the image from the Dockerfile in the Jenkins workspace and pushes the image to Docker Hub. Use the same `TARGET_IMAGE` reference in the SLSA Generation stage. For more information, go to [Docker Hub documentation](https://docs.docker.com/).

To generate SLSA provenance for an image stored in Amazon ECR, configure AWS credentials in Jenkins. Specify the ECR registry, repository, and image tag. The pipeline uses the AWS CLI to retrieve an authentication token and log in to ECR.

`ecr`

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

Complete ECR image reference, including the repository and tag.

`${ECR_REGISTRY_FULL}:1-ecr-kp`

The following example shows how to specify the ECR image and credentials in the `environment` block of your `Jenkinsfile`:

Add a build stage to build and push the image to ECR:

The stage uses the AWS CLI to retrieve an ECR authentication token and authenticate with the registry. It then builds the image and pushes it to the specified ECR repository. Use the same `TARGET_IMAGE` reference in the SLSA Generation stage. For more information, go to [Amazon ECR documentation](https://docs.aws.amazon.com/AmazonECR/latest/userguide/docker-push-ecr-image.md).

To generate SLSA provenance for an image stored in ACR, configure the Azure service principal credentials in Jenkins. Specify the ACR login server, repository name, and image tag.

`acr`

`ACR_LOGIN_SERVER`

`sscatest.azurecr.io`

`ACR_REPO_NAME`

Repository name in ACR.

`scs-automation-test`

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

The following example shows how to specify the ACR image and credentials in the `environment` block of your `Jenkinsfile`:

Add a build stage to build and push the image to ACR:

The stage authenticates with Azure using the configured service principal credentials. It then logs in to ACR, builds the image, and pushes it to the specified repository. Use the same `TARGET_IMAGE` reference in the SLSA Generation stage. For more information, go to [Authenticate with an Azure container registry using a service principal](https://learn.microsoft.com/en-us/azure/container-registry/container-registry-auth-service-principal).

To generate SLSA provenance for an image stored in HAR, configure the HAR credentials in Jenkins. Specify the HAR repository path and the complete image reference, including the registry URL and tag.

`har`

HAR username used to authenticate with the registry.

Jenkins credential ID: `har_user`

HAR password or access token used to authenticate with the registry.

Jenkins credential ID: `har_pass`

`HAR_REPO_PATH`

HAR account, registry, and repository path.

`account-id/registry-name/repository-name`

Complete HAR image reference, including the registry URL and tag.

`pkg.harness.io/account-id/registry-name/repository-name:1-har-kp`

`HAR_REGISTRY_URL`

HAR registry URL where the container image is stored.

`your-har-registry-url`

The following example shows how to specify the HAR image and credentials in the `environment` block of your `Jenkinsfile`:

Add a build stage to build and push the image to HAR:

The stage authenticates with HAR using the configured credentials. It then builds the image and pushes it to the specified HAR repository. Use the same `TARGET_IMAGE` reference in the SLSA Generation stage. For more information, go to [Harness Artifact Registry](../../../../../artifact-registry/use-artifact-registry/platform-integrations/ci-ar-integrations.md).

#### Generate SLSA provenance for a non-container artifactDirect link to heading(generate-slsa-provenance-for-a-non-container-artifact)

To generate SLSA provenance for a local \(non-container\) artifact, add a build stage to your Jenkins pipeline to generate the artifact and store it in the Jenkins workspace. Specify the artifact path and version in your `Jenkinsfile`.

For example, the following stage builds a JAR file and stores it in the workspace:

Specify the following artifact details:

Identifies the artifact source.

`local`

`ARTIFACT_WORKSPACE`

Path to the local artifact in the Jenkins workspace.

`${WORKSPACE}/artifacts/payment-service.jar`

`PLUGIN_WORKSPACE`

Workspace path used by the Harness SCS execution image.

`ARTIFACT_NAME`

Artifact name or path associated with the provenance.

`payment-service`

`ARTIFACT_VERSION`

Version associated with the local artifact.

`local-build-${BUILD_NUMBER}`

The following example shows how to specify the local artifact details in the `environment` block of your `Jenkinsfile`:

Ensure that the artifact is available in the Jenkins workspace before running the SLSA Generation stage. The artifact path and version must identify the artifact for which you want to generate SLSA provenance.

### Step 4: Include the SLSA generation stageDirect link to heading(step-4-include-the-slsa-generation-stage)

After building the target artifact, add the SLSA generation stage to your `Jenkinsfile`. For container images, the image must be built and pushed to the target registry before this stage runs. For local artifacts, the artifact must be available in the Jenkins workspace.

The SLSA generation stage runs the Harness SLSA execution image configured in Step 2. The `agent` block specifies this image, and the `environment` block enables SLSA provenance generation. For container images, `SLSA_SOURCE` identifies the complete image reference.

The `/bin/slsa-plugin jenkins-attest` command generates and attests SLSA provenance for the specified artifact. Configure the stage according to the target type you want to attest.

For a container image, set `SLSA_SOURCE` to the complete image reference, including the registry, repository, and tag. Authenticate with the container registry before running the SLSA generation command.

The following example shows how to configure the SLSA generation stage for a container image:
- `agent` specifies the Harness SLSA execution image configured in Step 2.
- `SLSA_SOURCE` specifies the complete container image reference. It must match the image built and pushed earlier in the pipeline.
- `ATTEST_SLSA` enables SLSA provenance generation.
- `docker login` authenticates with the container registry using the credentials configured in Jenkins. Use the appropriate authentication command for your registry.
- `jenkins-attest` runs the SLSA provenance generation and attestation operation.

For a local artifact, ensure that the artifact is available in the Jenkins workspace before running the SLSA generation stage. The pipeline-level environment variables `SOURCE_TYPE`, `ARTIFACT_WORKSPACE`, `PLUGIN_WORKSPACE`, `ARTIFACT_NAME`, and `ARTIFACT_VERSION` identify the local artifact.

The following example shows how to configure the SLSA generation stage for a local artifact:
- `agent` specifies the Harness SLSA execution image configured in Step 2.
- `ATTEST_SLSA` enables SLSA provenance generation.
- The artifact details are inherited from the pipeline-level environment variables configured for the local artifact.
- `jenkins-attest` runs the SLSA provenance generation and attestation operation.

The SLSA generation stage must use the same target artifact that was built and specified earlier in the pipeline. Configure the required signing credentials or secret manager settings based on the attestation method you use.

### Step 5: Configure SLSA attestation in the Jenkinsfile \(optional\)Direct link to heading(step-5-configure-slsa-attestation-in-the-jenkinsfile-optional)

SLSA attestation establishes the authenticity and integrity of the generated provenance. Harness SCS supports three attestation methods: keyless, key-based, and Secret Manager.

To configure SLSA attestation, keep `ATTEST_SLSA` set to `true` in the SLSA Generation stage. Then, configure the credentials and environment variables required by your selected attestation method.

Configure the attestation method that best fits how you manage signing keys:
- : Uses an OpenID Connect \(OIDC\) identity to sign the generated SLSA provenance. It does not require a long-lived signing key.
- : Uses a Cosign key pair. The private key and its password are provided through Jenkins Credentials.
- : Uses a signing key stored in a supported secret manager, such as HashiCorp Vault.

SLSA attestation is optional. If you do not configure an attestation method, the SLSA Generation stage does not generate an attestation.

Keyless attestation uses an OIDC identity to sign the generated SLSA provenance. The Jenkins pipeline obtains an OIDC token and makes it available to the SLSA attestation command. The command uses this token to establish the signing identity.

Configure the following environment variables:

`ATTEST_SLSA`

Enables SLSA attestation. Set this to `true`.

`OIDC_PROVIDER`

Specifies the OIDC provider used to obtain the signing identity. Set this to `non-harness` for the Jenkins configuration shown here.

`FULCIO_URL`

Specifies the Harness Fulcio certificate authority endpoint used to issue the signing certificate.

The `FULCIO_URL` must point to the Harness Fulcio endpoint configured for your Harness environment. For example:

Add the OIDC token to Jenkins Credentials and reference it in the pipeline using its credential ID.

`jenkins-oidc-id-token`

OIDC token used to establish the signing identity.

To add the credential, navigate to **Manage Jenkins > Credentials** and create a new credential. Store the OIDC token as a **Secret text** credential and use `jenkins-oidc-id-token` as its ID. For detailed instructions, go to [Using Credentials in Jenkins](https://www.jenkins.io/doc/book/using/using-credentials/).

The following example shows how to configure keyless attestation in the SLSA Generation stage:
- `OIDC_PROVIDER` and `FULCIO_URL` specify the OIDC provider and Harness Fulcio endpoint.
- `withCredentials` retrieves the OIDC token from Jenkins Credentials and exposes it through `PLUGIN_NON_HARNESS_OIDC_TOKEN`.
- `ATTEST_SLSA` enables SLSA attestation.
- `jenkins-attest` generates and attests the SLSA provenance using the OIDC identity.

Key-based attestation uses a Cosign key pair to sign the generated SLSA provenance. Store the private key and its password in Jenkins Credentials before configuring the pipeline.

Configure the following Jenkins credentials:

`cosign-private-key`

Cosign private key used to sign the SLSA provenance.

`cosign-password`

Password for the Cosign private key.

To add the credentials, navigate to **Manage Jenkins > Credentials** and create two **Secret text** credentials. Store the private key using the ID `cosign-private-key` and its password using the ID `cosign-password`. For detailed instructions, go to [Using Credentials in Jenkins](https://www.jenkins.io/doc/book/using/using-credentials/?utm_source=chatgpt.com).

The following example shows how to configure key-based attestation in the SLSA Generation stage:
- `cosign-private-key` provides the Cosign private key through `SSCA_SLSA_GENERATION_COSIGN_PRIVATE_KEY`.
- `cosign-password` provides the private key password through `SSCA_SLSA_GENERATION_COSIGN_PASSWORD`.
- `ATTEST_SLSA` enables SLSA attestation.
- `jenkins-attest` uses the provided Cosign key pair to generate and attest the SLSA provenance.

Secret Manager attestation uses a signing key stored in a supported secret manager. The Jenkins examples use HashiCorp Vault to retrieve the signing key.

`KMS_KEY`

Name or URI of the signing key stored in the secret manager.

`VAULT_ADDR`

Address of the HashiCorp Vault instance.

`VAULT_TOKEN`

Token used to authenticate with HashiCorp Vault.

Add the Vault token to Jenkins Credentials as a **Secret text** credential with the ID `vault-token`. For detailed instructions, go to [Using Credentials in Jenkins](https://www.jenkins.io/doc/book/using/using-credentials/).

The following example shows how to configure the Vault settings in the `environment` block of your `Jenkinsfile`:

The following example shows how to configure Secret Manager attestation in the SLSA Generation stage:
- `VAULT_ADDR` specifies the HashiCorp Vault instance.
- `VAULT_TOKEN` provides the credential used to authenticate with Vault.
- `KMS_KEY` identifies the signing key stored in Vault.
- `ATTEST_SLSA` enables SLSA attestation.
- `jenkins-attest` uses the configured secret manager key to generate and attest the SLSA provenance.

### Step 6: Review the JenkinsfileDirect link to heading(step-6-review-the-jenkinsfile)

After configuring the target artifact and the SLSA Generation stage, review your `Jenkinsfile` to ensure that all required settings and stages are included. The pipeline must build and push the target image or generate the local artifact before running the SLSA Generation stage.

The following example shows the key sections of a Jenkins pipeline configured to generate SLSA provenance for a container image:
- `environment` block: Defines the Harness account details, API key, SLSA execution image, target image, and Docker execution arguments.
- Build and push image stage: Builds the container image and pushes it to the configured registry. The image reference must match `TARGET_IMAGE`.
- `agent` block: Specifies the Harness SLSA execution image used to generate provenance.
- `SLSA_SOURCE`: Identifies the container image for which SLSA provenance is generated.
- `ATTEST_SLSA`: Enables SLSA attestation.
- `jenkins-attest`: Runs the SLSA generation and attestation operation.

If you configure an attestation method in , include its corresponding credentials and environment variables in the pipeline. For local artifacts, use the artifact details configured in instead of the container image reference.

### Step 7: Run the pipelineDirect link to heading(step-7-run-the-pipeline)

Save your changes to the `Jenkinsfile` and run the Jenkins pipeline. During execution, the pipeline builds the target artifact and makes it available to the Harness SLSA execution image. The SLSA Generation stage then runs the `jenkins-attest` command to generate SLSA provenance for the specified artifact. If attestation is configured, the command also signs the generated provenance using the selected attestation method. Go to [Getting started with Pipeline](https://www.jenkins.io/doc/book/pipeline/getting-started/) to learn how to run a Jenkins pipeline.

After the pipeline completes, open the build and select Console Output to review the execution logs. Verify that the build and push stage completed successfully and that the SLSA Generation stage ran without errors. For more information, go to [Viewing build logs](https://www.jenkins.io/doc/book/blueocean/pipeline/).

The Artifact Details page displays the generated SLSA provenance and its associated security results. The provenance is also automatically recorded in the , providing an immutable audit trail of the artifact lifecycle and the associated GitLab CI/CD pipeline execution. Go to [Artifact Overview](../../../../../software-supply-chain-assurance/use-scs/artifact-security/overview.md) to navigate through artifacts.

## Example Jenkinsfile for SLSA generationDirect link to heading(example-jenkinsfile-for-slsa-generation)

Example Jenkinsfile for a container image

The following example demonstrates how to configure a Jenkins pipeline to generate SLSA provenance for a container image stored in Docker Hub. The pipeline first pulls an existing NGINX image, tags it with a unique build number, and pushes it to Docker Hub. The SLSA Generation stage then uses the Harness SLSA execution image to generate and attest provenance for the pushed image.

The example also demonstrates keyless attestation using an OIDC token stored in Jenkins Credentials.
- **Build and push image:** Pulls the NGINX image, tags it with the Jenkins build number, and pushes it to Docker Hub.
- `TARGET_IMAGE`**:** Specifies the complete image reference used by the build and SLSA Generation stages.
- `SLSA_IMAGE`**:** Specifies the Harness SLSA execution image.
- `SLSA_SOURCE`**:** Identifies the container image for which SLSA provenance is generated.
- `ATTEST_SLSA`**:** Enables SLSA attestation.
- `PLUGIN_NON_HARNESS_OIDC_TOKEN`**:** Provides the OIDC token retrieved from Jenkins Credentials for keyless attestation.
- `jenkins-attest`**:** Runs the SLSA provenance generation and attestation operation.

Example Jenkinsfile for a local artifact

The following example demonstrates how to configure a Jenkins pipeline to generate SLSA provenance for a local artifact. The pipeline prepares a sample application, packages it as a ZIP file, and makes it available in the Jenkins workspace. The SLSA Generation stage then uses the Harness SLSA execution image to generate and attest provenance for the artifact.
- **Prepare artifact:** Creates the sample application and packages it as a ZIP file in the Jenkins workspace.
- `SOURCE_TYPE`**:** Identifies the target as a local artifact.
- `ARTIFACT_WORKSPACE`**:** Specifies the path to the artifact in the Jenkins workspace.
- `PLUGIN_WORKSPACE`**:** Specifies the workspace path accessible to the Harness execution image.
- `ARTIFACT_NAME`**:** Identifies the local artifact.
- `ARTIFACT_VERSION`**:** Specifies the artifact version.
- `SLSA_IMAGE`**:** Specifies the Harness SLSA execution image.
- `ATTEST_SLSA`**:** Enables SLSA attestation.
- `PLUGIN_NON_HARNESS_OIDC_TOKEN`**:** Provides the OIDC token retrieved from Jenkins Credentials for keyless attestation.
- `jenkins-attest`**:** Runs the SLSA provenance generation and attestation operation.

## Next stepsDirect link to heading(next-steps)
- [Verify SLSA with Jenkins CI/CD](../../../../../software-supply-chain-assurance/use-scs/artifact-security/slsa/slsa-using-jenkins-ci-cd/verify-slsa-using-harness-jenkins-ci-cd.md): Verify SLSA provenance and validate the integrity of software artifacts before promotion or deployment.
- [Generate SBOM with Jenkins CI/CD](../../../../../software-supply-chain-assurance/use-scs/open-source-management/sbom-using-jenkins-ci-cd/generate-sbom-with-harness-jenkins-ci-cd.md): Generate, attest, and upload SBOMs to Harness SCS during pipeline execution.
- [Ingest SBOM with Jenkins CI/CD](../../../../../software-supply-chain-assurance/use-scs/open-source-management/sbom-using-jenkins-ci-cd/ingest-sbom-with-harness-jenkins-ci-cd.md): Upload existing SBOMs generated by external tools or build processes to Harness SCS.
- [Enforce SBOM Policies with Jenkins CI/CD](../../../../../software-supply-chain-assurance/use-scs/open-source-management/sbom-using-jenkins-ci-cd/enforce-policies-with-harness-jenkins-ci-cd.md): Verify SBOM attestations and enforce software supply chain policies during pipeline execution.

| [Previous SLSA using Jenkins CI/CD](../../../../../software-supply-chain-assurance/use-scs/artifact-security/slsa/slsa-using-jenkins-ci-cd.md) | [Next Verify SLSA using Harness Jenkins CI/CD](../../../../../software-supply-chain-assurance/use-scs/artifact-security/slsa/slsa-using-jenkins-ci-cd/verify-slsa-using-harness-jenkins-ci-cd.md) |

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

  TARGET_IMAGE = "docker.io/autosscauser/jenkins-scs-automation-test:${BUILD_NUMBER}-kl"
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
  SOURCE_TYPE      = 'ecr'
  ECR_REGISTRY_FULL   = '211125722538.dkr.ecr.us-east-1.amazonaws.com/scs-automation-test'
  AWS_REGION      = 'us-east-1'
  AWS_ACCESS_KEY_ID   = credentials('aws_access_key_id')
  AWS_SECRET_ACCESS_KEY = credentials('aws_secret_access_key')

  TARGET_IMAGE = "${ECR_REGISTRY_FULL}:${BUILD_NUMBER}-ecr-kp"
}
```
```bash
stage('Build and push image') {
  steps {
    sh '''
      aws ecr get-login-password --region "$AWS_REGION" | \

        docker login --username AWS --password-stdin \

        "${ECR_REGISTRY_FULL%%/*}"

```
environment {
SOURCE_TYPE = 'acr'
ACR_LOGIN_SERVER = 'sscatest.azurecr.io'
ACR_REPO_NAME = 'scs-automation-test'
CLIENT_ID = credentials('acr_client_id')
CLIENT_SECRET = credentials('acr_client_secret')
TENANT_ID = 'your-azure-tenant-id'

TARGET_IMAGE = "${ACR_LOGIN_SERVER}/${ACR_REPO_NAME}:${BUILD_NUMBER}-acr-kp"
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

az acr login --name "${ACR_LOGIN_SERVER%%.*}"

```
environment {
  SOURCE_TYPE   = 'har'
  DOCKER_USERNAME = credentials('har_user')
  DOCKER_PASSWORD = credentials('har_pass')

  HAR_REPO_PATH = 'account-id/registry-name/repository-name'
  HAR_REGISTRY_URL = 'your-har-registry-url'
  TARGET_IMAGE = "${HAR_REGISTRY_URL}/${HAR_REPO_PATH}:${BUILD_NUMBER}-har-kp"
}
```
pkg.qa0.harness.io \

```
stage('Build artifact') {
  steps {
    sh '''
      mkdir -p artifacts
      ./build.sh -o artifacts/payment-service.jar
    '''
  }
}
```
```
environment {
  SOURCE_TYPE    = 'local'
  ARTIFACT_WORKSPACE = "${env.WORKSPACE}/artifacts/payment-service.jar"
  PLUGIN_WORKSPACE  = "${env.WORKSPACE}/artifacts/payment-service.jar"
  ARTIFACT_NAME   = 'payment-service'
  ARTIFACT_VERSION  = "local-build-${env.BUILD_NUMBER}"
}
```
steps {
sh '''
echo "$DOCKER_PASSWORD" | docker login \

/bin/slsa-plugin jenkins-attest
'''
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
stage('SLSA - Attest') {
agent {
docker {
image "${SLSA_IMAGE}"
args "${DOCKER_ARGS}"
reuseNode true
}
}

steps {
withCredentials([
string(
credentialsId: 'cosign-private-key',
variable: 'SSCA_SLSA_GENERATION_COSIGN_PRIVATE_KEY'
),
string(
credentialsId: 'cosign-password',
variable: 'SSCA_SLSA_GENERATION_COSIGN_PASSWORD'
)
]) {
sh '/bin/slsa-plugin jenkins-attest'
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

stage('SLSA Generation') {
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
sh '/bin/slsa-plugin jenkins-attest'
}
}
}
}
```
    SOURCE_TYPE   = 'docker'
    DOCKER_USERNAME = credentials('dockerhub_user')
    DOCKER_PASSWORD = credentials('dockerhub_pass')

    TARGET_IMAGE = "docker.io/your-username/jenkins-scs-automation-test:${env.BUILD_NUMBER}"

    OIDC_PROVIDER = 'non-harness'
    FULCIO_URL  = 'https://your-account.harness.io/gateway/harness-fulcio/'

    SLSA_IMAGE = 'harness/slsa-plugin:0.68.2'
    DOCKER_ARGS = '-v /var/run/docker.sock:/var/run/docker.sock --entrypoint='
  }

  stages {
    stage('Build and push image') {
      steps {
        sh '''
          docker login -u "$DOCKER_USERNAME" -p "$DOCKER_PASSWORD"

          docker pull nginx:alpine
          docker tag nginx:alpine "$TARGET_IMAGE"
          docker push "$TARGET_IMAGE"

          echo "Pushed: $TARGET_IMAGE"
        '''
      }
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
  }
}
```
SOURCE_TYPE = 'local'
ARTIFACT_VERSION = 'v1'
ARTIFACT_WORKSPACE = "${env.WORKSPACE}/artifacts/scs-sample-app.zip"
PLUGIN_WORKSPACE = "${env.WORKSPACE}/artifacts/scs-sample-app.zip"
ARTIFACT_NAME = "${env.WORKSPACE}/artifacts/scs-sample-app.zip"

SLSA_IMAGE = 'harness/slsa-plugin:0.68.2'
DOCKER_ARGS = '--entrypoint='
}

stages {
stage('Prepare artifact') {
steps {
sh '''
set -eu

rm -rf "${WORKSPACE}/sample-app" "${WORKSPACE}/artifacts"
mkdir -p "${WORKSPACE}/sample-app" "${WORKSPACE}/artifacts"

echo "SCS Jenkins non-container sample" \

> "${WORKSPACE}/sample-app/README.txt"

OUT="${WORKSPACE}/artifacts/scs-sample-app.zip"

if command -v zip >/dev/null 2>&1; then
(cd "${WORKSPACE}" && zip -r "$OUT" sample-app)
elif command -v jar >/dev/null 2>&1; then
(cd "${WORKSPACE}" && jar cf "$OUT" sample-app)
else
echo "Install zip or provide a JDK with the jar command."
exit 1
fi

ls -la "$OUT"
'''
}
}

environment {
ATTEST_SLSA = 'true'
}

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Modern software development involves multiple tools and processes to build and distribute software artifacts. Without verifiable build provenance, it can be difficult to establish an artifact's origin. It can also be difficult to understand how the artifact was built and whether the build process followed the expected requirements.

Harness Software Supply Chain Security \(SCS\) integrates with Jenkins to generate SLSA provenance during pipeline execution. SLSA provenance records information about the artifact and its build process. This helps establish the origin and traceability of software artifacts across the software supply chain.

The SLSA generation capability generates and attests provenance for container images and local \(non-container\) artifacts. The generated provenance is associated with the target artifact in Harness SCS. You can use this information to verify the artifact's origin and build integrity, strengthen software supply chain security, and support governance and compliance initiatives.