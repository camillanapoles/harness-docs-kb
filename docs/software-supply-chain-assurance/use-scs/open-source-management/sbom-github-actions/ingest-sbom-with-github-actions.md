---
title: "ingest-sbom-with-github-actions"
path: /software-supply-chain-assurance/use-scs/open-source-management/sbom-github-actions/ingest-sbom-with-github-actions.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
### Before you beginDirect link to heading(before-you-begin)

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
- name: SBOM Ingestion
 uses: harness/github-actions/sbom-ingestion@1.1.0
 with:
  HARNESS_ACCOUNT_URL: https://myaccount.harness.io
  HARNESS_ACCOUNT_ID: my_account_id_9YpRharzPs
  HARNESS_ORG_ID: my_org_id_default
  HARNESS_PROJECT_ID: example_project_id
  HARNESS_API_KEY: ${{ secrets.API_KEY_SAVED_AS_GH_SECRET }}
  VAULT_ADDR: ${{ secrets.VAULT_URL }}
  TARGET: <image>:<tag>
  SBOM_FILE_PATH: <path_to_sbom_file>
  ATTEST: true
  KMS_KEY: <path_to_your_key>
```
#### ConfigurationDirect link to heading(configuration)

Make sure to include the required configurations from the section in your workflow. Below are the specific configurations for the `sbom-ingestion` sub-action.

`TARGET`

`example_image:latest`

The target artifact \(Docker image\) for SBOM ingestion.

`SBOM_FILE_PATH`

`path/to/sbom.json`

The file path to the SBOM that needs to be ingested.

`ATTEST`

`true` or `false`

Boolean flag to determine if attestation is required.

`KMS_KEY`

`path/to/your/key`

Path to the Private key used for signing the attestation.

#### Sample workflowDirect link to heading(sample-workflow)

The following sample workflow uses the `harness/github-actions/sbom-ingestion` sub-action.

### Next stepsDirect link to heading(next-steps)

Go to [Enforce SBOM Policies with GitHub Actions](../../../../software-supply-chain-assurance/use-scs/open-source-management/sbom-github-actions/enforce-sbom-policies-with-github-actions.md) to verify the ingested SBOM and enforce policies on it.

| [Previous Generate SBOM with Harness GitHub Actions](../../../../software-supply-chain-assurance/use-scs/open-source-management/sbom-github-actions/generate-sbom-with-github-actions.md) | [Next Enforce policies with GitHub Actions](../../../../software-supply-chain-assurance/use-scs/open-source-management/sbom-github-actions/enforce-sbom-policies-with-github-actions.md) |

Last updated 1 month ago

Was this helpful?
```bash
name: Combined Workflow for SLSA Provenance, SBOM, and Policy Enforcement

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
   - name: Ingest SBOM
    uses: harness/github-actions/sbom-ingestion@1.1.0
    with:
      HARNESS_ACCOUNT_URL: https://app.harness.io
      HARNESS_ACCOUNT_ID: vpCkHKsDSxK9_KYfjCTMKA
      HARNESS_ORG_ID: SCS
      HARNESS_PROJECT_ID: Exploratory
      HARNESS_API_KEY: ${{ secrets.SCS_API_KEY }}
      TARGET: <image-name>:<tag>
      SBOM_FILE_PATH: <path_to_sbom_file>
      VERIFY: true
      KMS_KEY: 'vault-key'
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

[Harness GitHub Actions](https://github.com/marketplace/actions/harness-github-actions) provide a seamless way to integrate Harness's Software Supply Chain Security \(SCS\) capabilities directly into GitHub workflows. You can use this GitHub Action to perform various supply chain security tasks. The Harness GitHub Action includes multiple sub-actions, each designed for specific tasks. This document focuses on the `harness/github-actions/sbom-ingestion` sub-action, which is used to ingest an SBOM and attest it if needed.

The `harness/github-actions/sbom-ingestion` is responsible for feeding the Software Bill of Materials \(SBOM\) data to SCS and optionally attesting it. The SBOM will be saved to the SCS module and can be found in the [**Artifact**](../../../../software-supply-chain-assurance/use-scs/artifact-security/overview.md) section. If attestation is enabled, the SBOM attestation will be signed, and the `.att` attestation file will be pushed to the configured container registry.