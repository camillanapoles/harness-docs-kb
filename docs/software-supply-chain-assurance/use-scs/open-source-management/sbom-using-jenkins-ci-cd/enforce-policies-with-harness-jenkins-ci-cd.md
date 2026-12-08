---
title: "enforce-policies-with-harness-jenkins-ci-cd"
path: /software-supply-chain-assurance/use-scs/open-source-management/sbom-using-jenkins-ci-cd/enforce-policies-with-harness-jenkins-ci-cd.md
depth: 4
in_degree: 6
out_degree: 8
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-will-you-learn-in-this-topic)

By the end of this topic, you will be able to:
- Set up Harness Jenkins CI/CD integration from your SCS project.
- Configure SBOM verification in your Jenkins pipeline.
- Specify the target artifact and configure the verification settings in your Jenkinsfile.
- Verify SBOM-related information during Jenkins pipeline execution to validate the SBOM associated with the target artifact.

## Before you beginDirect link to heading(before-you-begin)

Make a note of the following before you proceed with ingesting an SBOM using Jenkins CI/CD:
- Ensure that you have already generated an SBOM for the target artifact and uploaded it to Harness SCS. SBOM policy enforcement evaluates the existing SBOM against configured policies and verifies its attestation, if enabled. It does not generate a new SBOM. Go to [Generate SBOM with Jenkins CI/CD](../../../../software-supply-chain-assurance/use-scs/open-source-management/sbom-using-jenkins-ci-cd/generate-sbom-with-harness-jenkins-ci-cd.md) to learn how to generate an SBOM using Jenkins CI/CD.
- Ensure that you create an Open Policy Agent \(OPA\) SBOM policy set in SCS before configuring the SBOM Policy Enforcement component. Go to [Create SBOM Policies](../../../../software-supply-chain-assurance/use-scs/open-source-management/create-sbom-policies.md) to create a policy set.
- Understand how to create Harness API keys using Personal API Keys or Service Account API Keys. Go to [Manage API Keys](../../../../harness-platform/use-harness-platform/automation/api/manage-api-keys.md) and to create either key type.
- If you are using key-based or Secret Manager signing or verification, create or configure a Cosign key pair before configuring the pipeline. Go to [Quickstart Signing and Verifying with Cosign](https://docs.sigstore.dev/quickstart/quickstart-cosign/#quickstart-signing-and-verifying-with-cosign) to understand how to generate a local key pair or create one using a supported KMS provider. The key should be generated using Cosign of type `ecdsa-P256`. You do not need to install Cosign separately on your Jenkins agent if you are using the Harness SCS container image, which includes Cosign.
- If you plan to use Secret Manager verification, store your signing key in a supported secret manager. Currently, Harness supports HashiCorp Vault. For Jenkins, configure the required key reference and Vault address using Jenkins credentials, and map them to the pipeline environment variables `KMS_KEY` and `VAULT_ADDR`, respectively. You do not need to configure a Harness Secret Manager connector. Go to [Add a HashiCorp Vault secret manager](../../../../harness-platform/use-harness-platform/secrets/secrets-management/add-a-hashicorp-vault-secret-manager.md) to configure HashiCorp Vault.
- Ensure Docker is installed and configured in your environment to run Jenkins.
- Install the [Docker Pipeline plugin](https://plugins.jenkins.io/docker-workflow/) to run Harness SCS container images as steps in your Jenkins pipeline. Go to [Managing Plugins](https://www.jenkins.io/doc/book/managing/plugins/) to understand how to install plugins in Jenkins.
- If you plan to use keyless SBOM verification, install the [OpenID Connect Provider Plugin](https://plugins.jenkins.io/oidc-provider/) to enable Jenkins to provide an OpenID Connect \(OIDC\) identity token for verifying the attested SBOM. Go to [Managing Plugins](https://www.jenkins.io/doc/book/managing/plugins/) to understand how to install plugins in Jenkins.

## Understand SBOM policy enforcement with Harness Jenkins CI/CDDirect link to heading(understand-sbom-policy-enforcement-with-harness-jenkins-ci-cd)

Harness SCS integrates with Jenkins by running containerized Harness SCS execution images as steps in your Jenkins pipeline. These execution images enable you to automate software supply chain security tasks within your Jenkins pipelines, helping you verify and govern software artifacts without requiring a dedicated Harness Jenkins plugin.

The SBOM Policy Enforcement capability enables you to verify SBOM attestations and enforce software supply chain policies during pipeline execution. The policy enforcement process evaluates the existing SBOM associated with the target artifact against the configured policies. It can also verify the SBOM attestation to validate its authenticity and integrity.

By integrating policy enforcement into your Jenkins pipeline, you can identify artifacts that do not meet your organization's security and compliance requirements. This helps you detect policy violations during pipeline execution and make informed decisions about whether to proceed with the software delivery process.

To verify an SBOM attestation, ensure that the SBOM was attested during generation or ingestion. Verification cannot succeed if the SBOM does not have an associated attestation.

The following table provides a structured overview of why SBOM policy enforcement is used, when it should be used, and how it can be leveraged within SCS to evaluate software artifacts against security and compliance policies.

Why use it?

When to use it?

How can you leverage it?

Enforce software supply chain policies and verify SBOM attestations to ensure that artifacts meet your organization's security and compliance requirements.

When you want to evaluate an existing SBOM against configured policies and verify its attestation during Jenkins pipeline execution.

Configure SBOM policy enforcement in your Jenkins pipeline to evaluate policy compliance and verify SBOM attestations. Use the evaluation results to identify policy violations and determine whether to proceed with the software delivery process.

## Set up Harness Jenkins CI/CDDirect link to heading(set-up-harness-jenkins-ci-cd)

Before configuring SBOM verification through policy enforcement in your Jenkins pipeline, set up Harness Jenkins CI/CD from your SCS project. The setup guides you through generating or selecting a Harness API key and provides a Jenkins pipeline snippet with your Harness account URL, account ID, organization ID, and project ID already populated. It also includes placeholders for Jenkins credentials and SBOM policy enforcement settings. Copy the snippet into your Jenkinsfile and update the remaining configuration values as needed.

To set up Harness Jenkins CI/CD, complete the following steps:
1. Navigate to the **Integrations** page under the **Manage** section from the sidebar navigation of your SCS account.
2. Click the `Add Integration` button to go to the **Configure Integration** page. Alternatively, you can access this page by clicking **Get Started > Get Started** from the sidebar navigation of your SCS account.
3. Scroll down to the Jenkins collapsible and click it to expand.
4. Click the `Configure` button under **Configure Jenkins CI/CD in your pipeline to generate SBOM and SLSA, and sign artifacts** to open the **Configure Integration** page, where the Artifact Security feature cards are displayed.
5. Click the **Verify SBOM** card to open the **SBOM Verification** sidepanel.
6. Click the `Go to Key Generation` button to create the Harness API key required to configure Harness Jenkins CI/CD.
  - Select **Using Service Account** from the dropdown to create the API key using a service account. Go to to create the key.
  - Select **Using Personal Account** from the dropdown to create a personal API key. Personal API keys are created at the account level and inherit the permissions assigned to your user account. Go to [Manage API Keys](../../../../harness-platform/use-harness-platform/automation/api/add-and-manage-api-keys.md) to create a personal API key.
7. Click **Copy** in the upper-right corner of the code block to copy the generated Jenkins CI/CD configuration, and then paste it into your Jenkinsfile.

## Configure SBOM policy enforcement in Jenkins CI/CDDirect link to heading(configure-sbom-policy-enforcement-in-jenkins-ci-cd)

After setting up Harness Jenkins CI/CD, configure SBOM policy enforcement in your `Jenkinsfile` using the Harness SCS execution image. Add the required Jenkins credentials, specify the target artifact and policy set, and configure the policy enforcement settings. You can also configure attestation verification to verify the authenticity and integrity of the SBOM. During pipeline execution, the Harness SCS execution image verifies the SBOM attestation, if enabled, and evaluates the SBOM against the configured policies.

Complete the following steps to configure SBOM policy enforcement:
1.
2.
3.
4.
5.
6.
7.

### Step 1: Add the required Jenkins credentialsDirect link to heading(step-1-add-the-required-jenkins-credentials)

Before configuring the SBOM Policy Enforcement stage, add the following credential to Jenkins. You can reference this credential in your `Jenkinsfile` using its credential ID.

Credential ID

Description

Required

Example

`harness-api-key`

Harness Personal API Key or Service Account API Key used to authenticate with Harness.

Yes

To add the credential, navigate to **Manage Jenkins > Credentials** and create a new credential. Store the Harness API key as a Secret text credential and use `harness-api-key` as its ID. For detailed instructions, go to [Using Credentials in Jenkins](https://www.jenkins.io/doc/book/using/using-credentials/).

The Harness account ID, organization ID, project ID, and account URL are already populated in the `Jenkinsfile` snippet generated during Harness setup. You do not need to add these values separately.

After adding the credential, reference it in the `environment` block of your `Jenkinsfile` using its credential ID. The `credentials()` function makes the stored credential available to the pipeline through the specified environment variable. You do not need to enter the actual API key in the `Jenkinsfile`.

For example, the `environment` block should look like this:

In this example:
- `HARNESS_ACCOUNT_ID`, `HARNESS_ORG_ID`, `HARNESS_PROJECT_ID`, and `HARNESS_ACCOUNT_URL` identify the Harness account, organization, project, and account URL used for the integration.
- `HARNESS_API_KEY` references the API key stored in Jenkins Credentials. The `credentials()` function retrieves the stored value using the `harness-api-key` credential ID.
- The actual API key remains securely stored in Jenkins Credentials and is not exposed directly in the `Jenkinsfile`.

### Step 2: Specify the Harness SCS execution imageDirect link to heading(step-2-specify-the-harness-scs-execution-image)

Harness SCS uses a containerized execution image to run SBOM policy enforcement within your Jenkins pipeline. This image provides the execution environment and commands required to verify the SBOM and evaluate it against the configured policies.

Specify the Harness SCS execution image in the `environment` block of your `Jenkinsfile`.

Variable

`SSCA_IMAGE`

Harness SCS execution image used to run the SBOM policy enforcement operation.

`harness/ssca-plugin:0.68.2`

The following example shows how to specify the execution image:

Use the same `SSCA_IMAGE` when configuring the SBOM Policy Enforcement stage in Step 4. The image runs the `/bin/ssca-plugin jenkins-orchestrate` command to perform the policy enforcement operation.

### Step 3: Specify the target artifact and SBOM detailsDirect link to heading(step-3-specify-the-target-artifact-and-sbom-details)

Before configuring the SBOM Verification stage, specify the target artifact or source code repository that you want to verify. The target can be a container image stored in a supported container registry, a local \(non-container\) artifact, or a source code repository.

The SBOM Verification stage uses the target details to locate the corresponding SBOM and verify it. For container images, configure the registry-specific credentials in Jenkins and specify the complete image reference, including the registry, repository, and tag. For local artifacts and source code repositories, specify the artifact path or repository details used during SBOM generation.

#### Verify the SBOM for a container imageDirect link to heading(verify-the-sbom-for-a-container-image)

To verify the SBOM for a container image, ensure that the image is available in a supported container registry. Configure the registry credentials in Jenkins and specify the complete image reference.

Harness SCS supports the following container registries:
The registry-specific configuration is described below.

To verify an SBOM for an image stored in Docker Hub, configure Docker Hub credentials in Jenkins. Specify the complete image reference using the `TARGET_IMAGE` variable.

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

To authenticate with Docker Hub, use the configured credentials in the pipeline before running the SBOM Verification stage. For more information, go to [Docker Hub documentation](https://docs.docker.com/?utm_source=chatgpt.com).

To verify an SBOM for an image stored in Amazon ECR, configure AWS credentials in Jenkins. Specify the ECR registry, repository, and image tag. The pipeline uses the AWS CLI to retrieve an authentication token and log in to ECR.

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

Complete ECR image reference, including the repository and tag.

`${ECR_REGISTRY_FULL}:1-ecr-kp`

The following example shows how to specify the ECR image and credentials in the `environment` block of your `Jenkinsfile`:

The pipeline uses the AWS CLI to retrieve the ECR authentication token and authenticate with the registry. The token is then used to log in to ECR before the verification stage runs. For more information, go to [Amazon ECR documentation](https://docs.aws.amazon.com/AmazonECR/latest/userguide/).

To verify an SBOM for an image stored in ACR, configure the Azure service principal credentials in Jenkins. Specify the ACR login server, repository name, and image tag.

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

The pipeline uses the service principal credentials to authenticate with ACR before running the verification stage. For more information, go to [Authenticate with an Azure container registry using a service principal](https://learn.microsoft.com/en-us/azure/container-registry/container-registry-auth-service-principal).

To verify an SBOM for an image stored in HAR, configure the HAR credentials in Jenkins. Specify the HAR repository path and the complete image reference, including the registry URL and tag.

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

To authenticate with HAR, use the configured credentials to log in to the registry before running the verification stage. For more information, go to [Harness Artifact Registry](../../../../artifact-registry/use-artifact-registry/platform-integrations/ci-ar-integrations.md).

#### Verify the SBOM for a non-container artifactDirect link to heading(verify-the-sbom-for-a-non-container-artifact)

To verify an SBOM for a local \(non-container\) artifact, ensure that the artifact is available in the Jenkins workspace. Specify the artifact path and version in your `Jenkinsfile`. The artifact path must refer to the same artifact used when generating the SBOM.

Identifies the artifact source.

`local`

`ARTIFACT_WORKSPACE`

Path to the local artifact in the Jenkins workspace.

`${WORKSPACE}/artifacts/scs-sample-app.zip`

`PLUGIN_WORKSPACE`

Workspace path used by the Harness SCS execution image.

`ARTIFACT_NAME`

Artifact name or path associated with the SBOM.

`ARTIFACT_VERSION`

Version associated with the local artifact.

`local-orch-kp-${BUILD_NUMBER}`

The following example shows how to specify the local artifact details in the `environment` block of your `Jenkinsfile`:

Ensure that the artifact is available in the Jenkins workspace before running the verification stage. The path and version must correspond to the artifact used during SBOM generation.

#### Verify the SBOM for a source code repositoryDirect link to heading(verify-the-sbom-for-a-source-code-repository)

To verify an SBOM for a source code repository, specify the repository URL, branch or tag, and the local path where the repository is checked out in the Jenkins workspace. Use the same repository and variant that were used during SBOM generation.

Identifies the target source.

`repository`

`REPO_URL`

URL of the source code repository.

`https://git.example.com/org/project/repository.git`

`REPO_VARIANT`

Branch or tag to verify.

`main`

`REPO_VARIANT_TYPE`

Identifies the repository variant type.

`branch`

`REPO_CLONED_CODEBASE`

Local path where the repository is cloned in the Jenkins workspace.

`${WORKSPACE}/repo`

The following example shows how to specify the repository details in the `environment` block of your `Jenkinsfile`:

Clone the specified repository variant into `REPO_CLONED_CODEBASE` before running the verification stage. Ensure that the repository URL, variant, and cloned codebase correspond to the source used during SBOM generation.

### Step 4: Include the SBOM policy enforcement stageDirect link to heading(step-4-include-the-sbom-policy-enforcement-stage)

After specifying the target artifact and policy set, add the SBOM Policy Enforcement stage to your `Jenkinsfile`. This stage runs the Harness SCS enforcement command to evaluate the SBOM against the policies configured in Harness SCS.

In the stage, the `agent` block specifies the Harness SCS execution image configured in . The `environment` block enables SBOM verification and specifies the policy set to evaluate. It also uses the target details configured in Step 3 to identify the corresponding SBOM.

The `/bin/ssca-plugin jenkins-enforce` command runs the policy evaluation. If the evaluation identifies policy violations, the stage records the result as `UNSTABLE` without stopping the remaining pipeline execution.

Configure the stage according to the target type you want to evaluate.

For a container image, specify the registry type and the complete image reference. The following example shows how to configure the SBOM Policy Enforcement stage for a Docker Hub image:

In this example, `SOURCE_TYPE` identifies Docker Hub as the image source, and `TARGET_IMAGE` specifies the image to evaluate. Configure the corresponding registry type and image reference when using ECR, ACR, or HAR.

For a non-container artifact, specify the artifact source, path, name, and version. Ensure that these details correspond to the artifact for which the SBOM was generated.

The following example shows how to configure the SBOM Policy Enforcement stage for a local artifact:

In this example, `ARTIFACT_WORKSPACE` and `PLUGIN_WORKSPACE` specify the artifact path in the Jenkins workspace. `ARTIFACT_NAME` and `ARTIFACT_VERSION` identify the artifact associated with the SBOM.

For a source code repository, specify the repository URL, branch or tag, variant type, and local checkout path. Use the same repository and variant that were used during SBOM generation.

The following example shows how to configure the SBOM Policy Enforcement stage for a source code repository:

In this example, `REPO_URL` and `REPO_VARIANT` identify the source repository and branch. `REPO_VARIANT_TYPE` specifies that the variant is a branch, and `REPO_CLONED_CODEBASE` specifies the local checkout path.

Ensure that the specified policy set exists in Harness SCS and contains the policies you want to enforce. The target artifact must also have an SBOM available in SCS.

### Step 5: Configure SBOM verification in the Jenkinsfile \(optional\)Direct link to heading(step-5-configure-sbom-verification-in-the-jenkinsfile-optional)

SBOM verification verifies the authenticity and integrity of an SBOM's attestation. Harness SCS verifies the attestation before evaluating the SBOM against the configured policies. It supports three verification methods: keyless, key-based, and Secret Manager.

To configure verification, set `VERIFY_WITH` in the SBOM Policy Enforcement stage. Then, configure the required credentials and environment variables based on the verification method you want to use.

Choose the verification method that corresponds to how the SBOM was attested:
- **Keyless verification:** Uses the OpenID Connect \(OIDC\) identity and certificate associated with the attestation to verify its authenticity.
- **Key-based verification:** Uses the Cosign key pair associated with the attestation to verify the signature.
- **Secret Manager verification:** Uses a signing key stored in a supported secret manager, such as HashiCorp Vault, to verify the attestation.

Configure the required credentials and settings based on the verification method you want to use.

Keyless verification validates an SBOM attestation created using an OpenID Connect \(OIDC\) identity. It uses the signing identity and certificate information associated with the attestation to verify its authenticity.

Configure the following environment variables:

`VERIFY_WITH`

Specifies the verification method. Set this to `keyless`.

`OIDC_PROVIDER`

Specifies the OIDC provider used to establish the signing identity. Set this to the provider used during attestation.

`FULCIO_URL`

Specifies the Fulcio certificate authority endpoint used to verify the signing certificate. Configure this when using a non-Harness OIDC provider.

Conditional

The following example shows how to configure keyless verification in the SBOM Policy Enforcement stage:

Use the Fulcio endpoint that corresponds to the certificate authority used during attestation. If you use the Harness OIDC provider, configure the corresponding provider value and follow the Harness verification configuration.

Key-based verification validates an SBOM attestation created using a Cosign key pair. Configure the verification key material required to validate the signature. Store sensitive key material in Jenkins Credentials and reference it in the pipeline using its credential ID.

Configure the following verification method:

Specifies the verification method. Set this to `keybased`.

Add the verification key required by your Cosign configuration to Jenkins Credentials. Reference the credential in the SBOM Policy Enforcement stage using the appropriate environment variable.

The following example shows the verification method configuration:

Secret Manager verification validates an SBOM attestation using a signing key stored in a supported secret manager. In the following example, the signing key is stored in HashiCorp Vault.

Specifies the verification method. Set this to `secret-manager`.

`KMS_KEY`

Specifies the reference to the signing key stored in the secret manager.

`VAULT_ADDR`

Specifies the address of the HashiCorp Vault server. Required when `KMS_KEY` uses a Vault reference.

The following example shows how to configure Secret Manager verification in the SBOM Policy Enforcement stage:

In this example, `KMS_KEY` identifies the signing key stored in Vault, and `VAULT_ADDR` specifies the Vault server that provides access to the key.

### Step 6: Review the JenkinsfileDirect link to heading(step-6-review-the-jenkinsfile)

After configuring the required Jenkins credentials, execution image, target artifact, policy set, and verification settings, review your `Jenkinsfile` to ensure that all the required configurations are in place.

The following example shows how the Jenkinsfile should look when configuring SBOM Policy Enforcement for a container image. It uses Docker Hub as the registry and keyless verification to verify the SBOM attestation.
- **Harness configuration**: The `HARNESS_ACCOUNT_ID`, `HARNESS_ORG_ID`, `HARNESS_PROJECT_ID`, and `HARNESS_ACCOUNT_URL` variables identify the Harness scope. `HARNESS_API_KEY` references the API key stored in Jenkins Credentials.
- **Execution image**: `SSCA_IMAGE` specifies the Harness SCS execution image used to run the policy enforcement command.
- **Target configuration**: `SOURCE_TYPE` identifies the container registry, and `TARGET_IMAGE` specifies the complete image reference.
- **Policy configuration**: `POLICY_SET_REF` identifies the policy set that Harness SCS evaluates against the SBOM.
- **Verification configuration**: `VERIFY_SBOM` enables SBOM verification. `VERIFY_WITH`, `OIDC_PROVIDER`, and `FULCIO_URL` specify the keyless verification settings.
- **Enforcement stage**: The `jenkins-enforce` command verifies the SBOM and evaluates it against the configured policies. The `catchError` block marks the stage as `UNSTABLE` if enforcement fails, while allowing the pipeline to continue.

This is a representative example of the configuration structure. Add the registry authentication and image build-and-push stages described in the previous steps to make the pipeline executable. The OIDC token configuration and exact verification variables must also match the Jenkins integration supported by your execution image.

### Step 7: Run the pipelineDirect link to heading(step-7-run-the-pipeline)

Save your changes to the `Jenkinsfile` and run the Jenkins pipeline. During execution, the pipeline builds and pushes the target image to the configured registry or prepares the specified artifact or source code repository. The SBOM Policy Enforcement stage then verifies the SBOM attestation, if verification is configured, and evaluates the SBOM against the policies in the specified policy set. If the evaluation identifies policy violations, the stage is marked as `UNSTABLE` based on the configured `catchError` block. Go to [Getting started with Pipeline](https://www.jenkins.io/doc/book/pipeline/getting-started/) to learn how to run a Jenkins pipeline.

After the pipeline completes, open the build and select **Console Output** to review the execution logs and verify that the SBOM Policy Enforcement stage ran successfully. Review the enforcement output to identify whether the SBOM passed the configured policies or contains policy violations. For more information, go to [Viewing build logs](https://www.jenkins.io/doc/book/pipeline/getting-started/#viewing-builds).

The Artifact Details page displays the SBOM policy evaluation results for the artifact. The policy evaluation is also recorded in the , providing an immutable audit trail of the artifact lifecycle and the associated Jenkins CI/CD pipeline execution. Go to [Artifact Overview](../../../../software-supply-chain-assurance/use-scs/artifact-security/overview.md) to navigate through artifacts.

## Example Jenkinsfile for SBOM policy enforcementDirect link to heading(example-jenkinsfile-for-sbom-policy-enforcement)

Example Jenkinsfile for a container image

The following example demonstrates how to configure the SBOM Policy Enforcement stage in a Jenkins pipeline for a container image. The pipeline first builds the image and pushes it to Docker Hub. The SBOM Policy Enforcement stage then uses the image reference to identify the corresponding SBOM in Harness SCS and evaluate it against the specified policy set. The example also shows how to configure SBOM verification before policy evaluation.

Example Jenkinsfile for a non-container artifact

The following example demonstrates how to configure the SBOM Policy Enforcement stage for a non-container artifact. The pipeline first builds the artifact and makes it available in the Jenkins workspace. The SBOM Policy Enforcement stage then identifies the artifact using its path and version, verifies its associated SBOM, and evaluates it against the specified policy set.

Example Jenkinsfile for a source code repository

The following example demonstrates how to configure the SBOM Policy Enforcement stage for a source code repository. The pipeline checks out the specified repository and branch. The SBOM Policy Enforcement stage then uses the repository details to identify the corresponding SBOM in Harness SCS, verify it, and evaluate it against the specified policy set.

## Next stepsDirect link to heading(next-steps)
- [Generate SBOM with Jenkins CI/CD](../../../../software-supply-chain-assurance/use-scs/open-source-management/sbom-using-jenkins-ci-cd/generate-sbom-with-harness-jenkins-ci-cd.md): Learn how to generate, attest, and upload SBOMs to Harness SCS during pipeline execution.
- [Ingest SBOM with Jenkins CI/CD](../../../../software-supply-chain-assurance/use-scs/open-source-management/sbom-using-jenkins-ci-cd/ingest-sbom-with-harness-jenkins-ci-cd.md): Learn how to upload existing SBOMs generated by external tools or build processes to Harness SCS.
- [Generate SLSA with Jenkins CI/CD](../../../../software-supply-chain-assurance/use-scs/artifact-security/slsa/slsa-using-jenkins-ci-cd/generate-slsa-using-harness-jenkins-ci-cd.md): Learn how to generate and attest SLSA provenance for software artifacts during pipeline execution.
- [Verify SLSA with Jenkins CI/CD](../../../../software-supply-chain-assurance/use-scs/artifact-security/slsa/slsa-using-jenkins-ci-cd/verify-slsa-using-harness-jenkins-ci-cd.md): Learn how to verify SLSA provenance and validate the integrity of software artifacts before promotion or deployment.

| [Previous Ingest SBOM with Harness Jenkins CI/CD](../../../../software-supply-chain-assurance/use-scs/open-source-management/sbom-using-jenkins-ci-cd/ingest-sbom-with-harness-jenkins-ci-cd.md) | [Next Remediation Tracker](../../../../software-supply-chain-assurance/use-scs/open-source-management/remediation-tracker.md) |

Last updated 6 days ago

Was this helpful?
```
environment {
  SSCA_IMAGE = 'harness/ssca-plugin:0.68.2'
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
```
environment {
  SOURCE_TYPE     = 'ecr'
  ECR_REGISTRY_FULL  = '211125722538.dkr.ecr.us-east-1.amazonaws.com/scs-automation-test'
  AWS_REGION      = 'us-east-1'
  AWS_ACCESS_KEY_ID  = credentials('aws_access_key_id')
  AWS_SECRET_ACCESS_KEY = credentials('aws_secret_access_key')

  TARGET_IMAGE = "${ECR_REGISTRY_FULL}:${BUILD_NUMBER}-ecr-kp"
}
```
```
environment {
  SOURCE_TYPE   = 'acr'
  ACR_LOGIN_SERVER = 'sscatest.azurecr.io'
  ACR_REPO_NAME  = 'scs-automation-test'
  CLIENT_ID    = credentials('acr_client_id')
  CLIENT_SECRET  = credentials('acr_client_secret')
  TENANT_ID    = 'your-azure-tenant-id'

  TARGET_IMAGE = "${ACR_LOGIN_SERVER}/${ACR_REPO_NAME}:${BUILD_NUMBER}-acr-kp"
}
```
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
environment {
  SOURCE_TYPE     = 'repository'
  REPO_URL       = 'https://git.example.com/org/project/repository.git'
  REPO_VARIANT     = 'main'
  REPO_VARIANT_TYPE  = 'branch'
  REPO_CLONED_CODEBASE = "${env.WORKSPACE}/repo"
}
```
environment {
SOURCE_TYPE = 'docker'
TARGET_IMAGE = "${TARGET_IMAGE}"
VERIFY_SBOM = 'true'
POLICY_SET_REF = 'your-policy-set-identifier'
}

environment {
SOURCE_TYPE = 'local'
ARTIFACT_WORKSPACE = "${env.WORKSPACE}/artifacts/scs-sample-app.zip"
PLUGIN_WORKSPACE = "${env.WORKSPACE}/artifacts/scs-sample-app.zip"
ARTIFACT_NAME = "${env.WORKSPACE}/artifacts/scs-sample-app.zip"
ARTIFACT_VERSION = "local-orch-kp-${env.BUILD_NUMBER}"
VERIFY_SBOM = 'true'
POLICY_SET_REF = 'your-policy-set-identifier'
}

environment {
SOURCE_TYPE = 'repository'
REPO_URL = 'https://git.example.com/org/project/repository.git'
REPO_VARIANT = 'main'
REPO_VARIANT_TYPE = 'branch'
REPO_CLONED_CODEBASE = "${env.WORKSPACE}/repo"
VERIFY_SBOM = 'true'
POLICY_SET_REF = 'your-policy-set-identifier'
}

```
environment {
  VERIFY_WITH  = 'keyless'
  OIDC_PROVIDER = 'non-harness'
  FULCIO_URL  = 'https://your-fulcio-endpoint'
}
```
```
environment {
  VERIFY_WITH = 'keybased'
}
```
```
environment {
  VERIFY_WITH = 'secret-manager'
  KMS_KEY   = 'your-vault-key-reference'
  VAULT_ADDR = 'https://your-vault-server'
}
```
```
pipeline {
  agent any

  environment {
    HARNESS_ACCOUNT_ID = 'your-account-id'
    HARNESS_ORG_ID   = 'your-org-id'
    HARNESS_PROJECT_ID = 'your-project-id'
    HARNESS_ACCOUNT_URL = 'https://your-account.harness.io'
    HARNESS_API_KEY   = credentials('harness-api-key')

    SSCA_IMAGE = 'harness/ssca-plugin:0.68.2'

    SOURCE_TYPE = 'docker'
    TARGET_IMAGE = 'docker.io/your-org/your-image:tag'
    POLICY_SET_REF = 'your-policy-set-identifier'
  }

  stages {
    stage('SBOM Policy Enforcement') {
      agent {
        docker {
          image "${SSCA_IMAGE}"
          args "${DOCKER_ARGS}"
          reuseNode true
        }
      }

      environment {
        VERIFY_SBOM = 'true'
        VERIFY_WITH = 'keyless'
        OIDC_PROVIDER = 'non-harness'
        FULCIO_URL = 'https://your-fulcio-endpoint'
      }

      steps {
        catchError(buildResult: 'SUCCESS', stageResult: 'UNSTABLE') {
          sh '/bin/ssca-plugin jenkins-enforce'
        }
      }
    }
  }
}
```
DOCKER_USERNAME = credentials('dockerhub_user')
DOCKER_PASSWORD = credentials('dockerhub_pass')

TARGET_IMAGE = 'docker.io/your-org/your-image:${BUILD_NUMBER}'
SOURCE_TYPE = 'docker'
POLICY_SET_REF = 'your-policy-set-identifier'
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

stage('SBOM Policy Enforcement') {
agent {
docker {
image "${SSCA_IMAGE}"
args "${DOCKER_ARGS}"
reuseNode true
}
}

environment {
VERIFY_SBOM = 'true'
}

ARTIFACT_WORKSPACE = "${WORKSPACE}/artifacts"
ARTIFACT_NAME = "${WORKSPACE}/artifacts/payment-service.jar"
ARTIFACT_VERSION = "${BUILD_NUMBER}"

SOURCE_TYPE = 'local'
POLICY_SET_REF = 'your-policy-set-identifier'
}

stages {
stage('Build artifact') {
steps {
sh '''
mkdir -p "$ARTIFACT_WORKSPACE"
./build.sh -o "$ARTIFACT_NAME"
'''
}
}

REPO_URL = 'https://git.example.com/org/project/repository.git'
REPO_VARIANT = 'main'
REPO_VARIANT_TYPE = 'branch'
REPO_CLONED_CODEBASE = "${WORKSPACE}/repository"

SOURCE_TYPE = 'repository'
POLICY_SET_REF = 'your-policy-set-identifier'
}

stages {
stage('Checkout repository') {
steps {
git branch: "${REPO_VARIANT}",
url: "${REPO_URL}"

sh '''
echo "Repository checked out in the Jenkins workspace."
'''
}
}

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Software supply chain policies help organizations define and enforce security and compliance requirements for their software artifacts. Without automated policy enforcement, it can be difficult to ensure that artifacts meet the required security standards before they move through the software development lifecycle.

Harness Software Supply Chain Security \(SCS\) integrates with Jenkins to enforce software supply chain policies during pipeline execution. You can verify SBOM attestations and evaluate SBOMs against configured policies. This helps you identify policy violations and ensure that artifacts meet your organization's security and compliance requirements.

The policy enforcement process evaluates the SBOM associated with the target artifact. You can configure attestation verification as part of this process to validate the authenticity and integrity of the SBOM. By integrating policy checks into Jenkins pipelines, you can detect non-compliant artifacts as part of your CI/CD workflow and take action based on the evaluation results.