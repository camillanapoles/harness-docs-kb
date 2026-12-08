---
title: "verify-slsa-with-github-actions"
path: /software-supply-chain-assurance/use-scs/artifact-security/slsa/slsa-github-actions/verify-slsa-with-github-actions.md
depth: 5
in_degree: 3
out_degree: 2
images_b64: 0
---
#### RequirementsDirect link to heading(requirements)

Here are the prerequisites for using the GitHub Action.
1. **Harness Account**: Ensure you have a Harness account with the SCS license enabled.
2. **Harness Account Details**: Save the following Harness account details, which are required for all sub-actions. It is recommended to securely store these values using GitHub Secrets.

**Key**

**Value Example**

**Description**

**Required**

`HARNESS_ACCOUNT_URL`

`https://example.harness.io`

The URL of your Harness account.

Yes

`HARNESS_ACCOUNT_ID`

`ppdfedDDDL_dharzdPs_JtWT7g`

The unique identifier for your Harness account.

`HARNESS_ORG_ID`

`SCS`

The identifier for your Harness organization.

`HARNESS_PROJECT_ID`

`SCS_ORG`

The identifier for your Harness project within the organization.

`HARNESS_API_KEY`

`${{ secrets.SCS_API_KEY }}`

The API key for authenticating with Harness. Create an API key using a Service Account \(recommended\) or a Personal Account , and then add the key to GitHub Actions Secrets with "HARNESS\_API\_KEY" as the key name.

`VAULT_ADDR`

`https://myvault.example.com`

The URL of your Vault

No
1. **Security Keys**: For attestation generation and verification, Key pair is required. The key should be generated using Cosign of type `ecdsa-P256`. Currently, HashiCorp Vault is supported for storing and retrieving the key. Additional Key Management Services \(KMS\) will be supported in the future.

#### Usage exampleDirect link to heading(usage-example)

```
- name: SLSA Verification
 uses: harness/github-actions/slsa-verification@1.1.0
 with:
  HARNESS_ACCOUNT_URL: https://myaccount.harness.io
  HARNESS_ACCOUNT_ID: my_account_id_9YpRharzPs
  HARNESS_ORG_ID: my_org_id_default
  HARNESS_PROJECT_ID: example_project_id
  HARNESS_API_KEY: ${{ secrets.API_KEY_SAVED_AS_GH_SECRET }}
  VAULT_ADDR: ${{ secrets.VAULT_URL }}
  TARGET: example_image:latest
  VERIFY: true
  KMS_KEY: path/to/your/key
```
#### ConfigurationDirect link to heading(configuration)

Make sure to include the required configurations from the section in your workflow. Below are the specific configurations for the `slsa-verification` sub-action.

`TARGET`

`example_image:latest`

The target artifact \(Docker image\) for which SLSA provenance verification is performed.

`VERIFY`

`true` or `false`

Boolean flag to determine if verification is required.

`KMS_KEY`

`path/to/your/key`

Path to the public key used for verifying the attestation.

#### Sample workflowDirect link to heading(sample-workflow)

Here is a sample workflow using the `harness/github-actions/slsa-verification`

| [Previous Generate SLSA with Harness GitHub Actions](../../../../../software-supply-chain-assurance/use-scs/artifact-security/slsa/slsa-github-actions/generate-slsa-with-github-actions.md) | [Next SLSA using GitLab CI/CD](../../../../../software-supply-chain-assurance/use-scs/artifact-security/slsa/slsa-gitlab-ci-cd.md) |

Last updated 1 month ago

Was this helpful?
```bash
name: SLSA Provenance Verification Workflow

on:
 push:
  branches: [main]

jobs:
 combined-workflow:
  runs-on: ubuntu-latest
  env:
   HARNESS_ACCOUNT_URL: 'https://app.harness.io'
   HARNESS_ACCOUNT_ID: '_mya_account_cbjhwbcw'
   HARNESS_ORG_ID: 'SCS'
   HARNESS_PROJECT_ID: 'SCS_ID'
   HARNESS_API_KEY: ${{ secrets.SCS_API_KEY }}

  steps:
   # Step 1: Checkout the main repository
   - name: Checkout Main Repository
    uses: actions/checkout@v3

   # Step 2: Clone Additional Repository
   - name: Clone Additional Repository
    run: |
     git clone https://github.com/lavakush07/easybuggy-vulnerable-application
     echo "Cloned additional repository: docker-nginx"

   # Step 3: Log in to Docker Hub
   - name: Log in to Docker Hub
    uses: docker/login-action@v2
    with:
     username: ${{ secrets.DOCKER_USERNAME }}
     password: ${{ secrets.DOCKER_PASSWORD }}
   - name: Set Vault Environment Variables
    run: |
     echo "DOCKER_USERNAME=${{ secrets.DOCKER_USERNAME }}" >> $GITHUB_ENV
     echo "DOCKER_PASSWORD=${{ secrets.DOCKER_PASSWORD }}" >> $GITHUB_ENV

   # Step 4: Build and Tag Docker Image
   - name: Build and Tag Docker Image
    run: |
     cd <repo-name>
     docker build -t <image-name>:<tag> .
     echo "Docker image built and tagged as <image-name>:<tag>"

   # Step 5: Push the Docker Image to Docker Hub
   - name: Push Docker Image
    run: |
     docker push <image-name>:<tag>
     echo "Docker image pushed to Docker Hub"

   # Step 6: Log in to Vault
   - name: Log in to Vault
    uses: hashicorp/vault-action@v2
    id: vault_login
    with:
     url: ${{ secrets.VAULT_URL }}
     method: token
     token: ${{ secrets.VAULT_TOKEN }}

   # Step 7: Set Vault Environment Variables
   - name: Set Vault Environment Variables
    run: |
     echo "VAULT_ADDR=${{ secrets.VAULT_URL }}" >> $GITHUB_ENV
     echo "VAULT_TOKEN=${{ steps.vault_login.outputs.token }}" >> $GITHUB_ENV

   # Step 8: Retrieve KMS key (Cosign) from Vault
   - name: Retrieve Cosign Public Key from Vault
    run: |
     export COSIGN_KEY=$(vault kv get -field=public_key -mount="secret1/cosign-key" "cosign-key")
     echo "COSIGN_KEY=$COSIGN_KEY" >> $GITHUB_ENV
   - name: Verify Vault Login and Print Token
    run: |
     echo "Vault login successful."
     echo "Vault Token: ${{ steps.vault_login.outputs.token }}"
    env:
     VAULT_TOKEN: ${{ steps.vault_login.outputs.token }} # Ensuring token is accessible

   # Step 9: Set Vault Environment Variables
   - name: Set Vault Environment Variables
    run: |
     echo "VAULT_ADDR=${{ secrets.VAULT_URL }}" >> $GITHUB_ENV
     echo "VAULT_TOKEN=${{ secrets.VAULT_TOKEN }}" >> $GITHUB_ENV

   # # Step 10: Run SBOM Orchestration Action
   - name: SLSA Verification
     uses: harness/github-actions/slsa-verification@1.1.0
     with:
      HARNESS_ACCOUNT_URL: https://app.harness.io
      HARNESS_ACCOUNT_ID: vpCkHKsDSxK9_KYfjCTMKA
      HARNESS_ORG_ID: SCS
      HARNESS_PROJECT_ID: Exploratory
      HARNESS_API_KEY: ${{ secrets.SCS_API_KEY }}
      TARGET: <image-name>:<tag>
      VERIFY: true
      KMS_KEY: 'cosign'
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

[Harness GitHub Actions](https://github.com/marketplace/actions/harness-github-actions) provide a seamless way to integrate Harness's Software Supply Chain Security \(SCS\) capabilities directly into GitHub workflows. You can use this GitHub Action to perform various supply chain security tasks. The Harness GitHub Action includes multiple sub-actions, each designed for specific tasks. This document focuses on the `harness/github-actions/slsa-verification` sub-action, which is used to generate an SBOM and attest it if needed.

The `harness/github-actions/slsa-verification` verifies the SLSA provenance attestation by pulling the `.att` file from the configured container registry. It uses the public key from the key pair that was used for signing the attestation to perform the verification.