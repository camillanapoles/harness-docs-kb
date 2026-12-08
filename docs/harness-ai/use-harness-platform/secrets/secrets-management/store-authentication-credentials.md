---
title: "store-authentication-credentials"
path: /harness-ai/use-harness-platform/secrets/secrets-management/store-authentication-credentials.md
depth: 4
in_degree: 14
out_degree: 3
images_b64: 0
---
## Before you beginDirect link to heading(before-you-begin)

Go to [Harness secrets management overview](../../../../harness-ai/use-harness-platform/secrets/secrets-management/harness-secret-manager-overview.md) to review the secret manager types Harness supports.

## Authentication methods by secret manager typeDirect link to heading(authentication-methods-by-secret-manager-type)

Below is further explanation for each type of secret manager Harness currently supports.

### AWS Key Management Service \(KMS\) and AWS Secrets ManagerDirect link to heading(aws-key-management-service-kms-and-aws-secrets-manager)

Harness supports three authentication methods for AWS Key Management Service \(KMS\) and AWS Secrets Manager:
- AWS Access Key: Access Key Id, Secrets Access Key, and AWS ARN must be stored in Harness Built-in Secret Manager.
- : AWS ARN must be stored in Harness Built-in Secret Manager.
- : AWS ARN must be stored in Harness Built-in Secret Manager.

### Hashicorp VaultDirect link to heading(hashicorp-vault)

Harness supports the following five authentication methods for Hashicorp Vault:
- AppRole secret IDs must be stored in the Harness Built-in Secret Manager.
- Token secret IDs must be stored in the Harness Built-in Secret Manager.
- AWS Auth secret IDs must be stored in the Harness Built-in Secret Manager.
- Vault Agent: Secret storage is not required in the Harness Built-in Secret Manager.
- Kubernetes Auth: Secret storage is not required in the Harness Built-in Secret Manager.

### Azure Key VaultDirect link to heading(azure-key-vault)

Harness supports two authentication methods for Azure Key Vault:
- With the credentials option, the Azure Authentication key must be stored in the Harness Built-in Secret Manager.
- With the credentials of a specific Harness Delegate option, secret storage is not required in Harness Built-in Secret Manager.

### GCP Key Management ServiceDirect link to heading(gcp-key-management-service)

Harness supports only one authentication method for GCP Key Management Service, for which the GCP KMS Credentials file must be stored in the Harness Built-in Secret Manager.

### GCP Secrets ManagerDirect link to heading(gcp-secrets-manager)

Harness supports two authentication methods for GCP Secrets Manager:
- With the credentials option, the Google Secrets Manager Credentials File must be stored in the Harness Built-in Secret Manager.
- With the credentials of a specific Harness Delegate option, secret storage is not required in Harness Built-in Secret Manager.

### Custom Secrets ManagerDirect link to heading(custom-secrets-manager)

For Custom Secrets Manager, if any secret is needed in the template as a variable, it can only be stored in the Harness Built-in Secret Manager.

| [Previous Secrets and log sanitization](../../../../harness-ai/use-harness-platform/secrets/secrets-management/secrets-and-log-sanitization.md) | [Next Add and reference file secrets](../../../../harness-ai/use-harness-platform/secrets/add-file-secrets.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Harness uses connectors to external secret managers \(for example Google Secret Manager or Hashicorp Vault\) to resolve/store secrets used by pipelines and elsewhere in the Harness platform. External secret manager connectors require configuration, including a means to authenticate to the external secret manager.

**IMPORTANT**

You can **only use Harness Built-in Secret Manager to** [**store authentication credentials**](../../../../harness-ai/use-harness-platform/secrets/secrets-management/store-authentication-credentials.md) for access to the corresponding secret manager.

Storing credentials from one secret manager within another can result in complex and challenging situations. Moreover, these configurations might introduce vulnerabilities, posing potential security risks.

The Harness platform has several validations, including the disabling of self-references.