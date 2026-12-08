---
title: "reference-existing-secret-manager-secrets"
path: /harness-platform/new-experience/harness-platform-resources/secrets/secrets-management/reference-existing-secret-manager-secrets.md
depth: 5
in_degree: 3
out_degree: 6
images_b64: 0
---
### TroubleshootingDirect link to heading(troubleshooting)

Use the following to resolve common secret reference issues.
- **A GCP Secret Manager reference to another project fails to resolve:** Confirm you included the version segment, since Harness parses `gcpsecretsmanager://<connector>/<project>/<secret>` without a version as the secret `<project>` at version `<secret>`, not as `<secret>` in project `<project>`.
- **A cross-project GCP Secret Manager reference fails even though the expression is correct:** Confirm the Harness Delegate is version 26.01.88200 or later and that the connector's service account has Secret Manager permissions in the target project.
- **A reference to a nested key in a JSON secret returns no value:** Confirm the key path matches the JSON structure exactly, such as `my_secret#database.password` for a nested field, since a flat key name does not resolve into a nested object.

### Related conceptsDirect link to heading(related-concepts)
- [Add a HashiCorp Vault secret manager](../../../../../harness-platform/new-experience/harness-platform-resources/secrets/secrets-management/add-hashicorp-vault.md)
- [Add an AWS Secrets Manager](../../../../../harness-platform/new-experience/harness-platform-resources/secrets/secrets-management/add-an-aws-secret-manager.md)
- [Add an Azure Key Vault secret manager](../../../../../harness-platform/new-experience/harness-platform-resources/secrets/secrets-management/azure-key-vault.md)

| [Previous Disable built-in secret manager](../../../../../harness-platform/new-experience/harness-platform-resources/secrets/secrets-management/disable-harness-secret-manager.md) | [Next Reference Secret in Custom Secret Manager](../../../../../harness-platform/new-experience/harness-platform-resources/secrets/secrets-management/reference-secrets-in-custom-sm.md) |

Last updated 1 month ago

Was this helpful?
```
{
  "key1": "value one",
  "key2": "value two"
}
```
```
<+secrets.getValue("account.hashicorpvault://myVault/harness/testpath/example#key1")>
```
```
<+secrets.getValue("org.hashicorpvault://myVault/harness/testpath/example#key1")>
```
```
<+secrets.getValue("hashicorpvault://myVault/harness/testpath/example#key1")>
```
```
<+secrets.getValue("account.awssecretsmanager://exampleAWS/example")>
```
```
<+secrets.getValue("org.awssecretsmanager://exampleAWS/example")>
```
```
<+secrets.getValue("awssecretsmanager://exampleAWS/example")>
```
```
<+secrets.getValue("account.azurevault://exampleAzureKeyVault/example")>
```
```
<+secrets.getValue("org.azurevault://exampleAzureKeyVault/example")>
```
```
<+secrets.getValue("azurevault://exampleAzureKeyVault/example")>
```
```
<+secrets.getValue("gcpsecretsmanager://exampleGCP/example")>
```
```
<+secrets.getValue("gcpsecretsmanager://exampleGCP/example/7")>
```
```
<+secrets.getValue("gcpsecretsmanager://exampleGCP/my-gcp-project/example/latest")>
```
```
<+secrets.getValue("account.gcpsecretsmanager://exampleGCP/example/7")>
```
```
<+secrets.getValue("org.gcpsecretsmanager://exampleGCP/example/7")>
```
```
<+secrets.getValue("gcpsecretsmanager://exampleGCP/my-gcp-project/example/latest")>
<+secrets.getValue("org.gcpsecretsmanager://exampleGCP/my-gcp-project/example/latest")>
<+secrets.getValue("account.gcpsecretsmanager://exampleGCP/my-gcp-project/example/latest")>
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

If you already have secrets created in a secret manager such as HashiCorp Vault or AWS Secrets Manager, you do not need to re-create the existing secrets in Harness.

Harness does not query the secret manager for existing secrets, but you can create a secret in Harness that references an existing secret in HashiCorp Vault or AWS Secrets Manager. No new secret is created in those providers. If you delete the secret in Harness, it does not delete the secret in the provider.

#### Before you beginDirect link to heading(before-you-begin)
- Go to [AWS KMS Secret Manager](../../../../../harness-platform/new-experience/harness-platform-resources/secrets/secrets-management/add-an-aws-kms-secrets-manager.md)
- Go to [AWS Secrets Manager](../../../../../harness-platform/new-experience/harness-platform-resources/secrets/secrets-management/add-an-aws-secret-manager.md)
- Go to [Azure Key Vault Secret Manager](../../../../../harness-platform/new-experience/harness-platform-resources/secrets/secrets-management/azure-key-vault.md)
- Go to [HashiCorp Vault Secret Manager](../../../../../harness-platform/new-experience/harness-platform-resources/secrets/secrets-management/add-hashicorp-vault.md)

#### Option: Vault secretsDirect link to heading(option-vault-secrets)

You can create a Harness secret that refers to the existing Vault secret using a path and key, such as `/path/secret_key#my_key`.

In the above example, `/path` is the pre-existing path, `secret_key` is the secret name, and `my_key` is the key used to lookup the secret value.

**NOTE**

Do not prepend the Vault secrets engine to the path. In the above example, if the secret \(`/path/secret_key#my_key`\) had been generated by a Vault secrets engine named `harness-engine`, it would reside in this full path `/harness-engine/path/secret_key#my_key`. However, in the **Value** field, you would enter only `/path/secret_key#my_key`. For example, if your secret path is `https://<vault_url>/ui/vault/secrets/\<SECRET_ENGINE>/show/VAULT/secret_val`, then the reference path is `VAULT/secret_val`.

Also note, Harness supports JSON secrets. For example, if you have a JSON secret named `my_secret` like the one below defined in vault, you can reference `/path/my_secret#password` or `/path/my_secret#database.password`. Go to for the full syntax.

```perl
{
 "username": "sample_user",
 "password": "P@ssw0rd!123",
 "database": {
  "username": "db_user",
  "password": "db_P@ssw0rd!789"
 }
}
```
This Harness secret is simply a reference pointing to an existing Vault secret. Deleting this Harness secret will not delete the Vault secret referred to by this secret.

You can reference pre-existing Vault secrets in the Harness YAML editor.

#### Option: HashiCorp Vault secretsDirect link to heading(option-hashicorp-vault-secrets)

For HashiCorp Vault, you can also use expressions to reference pre-existing secrets in Vault using a fully-qualified path, such as `hashicorpvault://LocalVault/foo/bar/mysecret#mykey`.

With this type of referencing, you do not need to pre-create secrets.

The scheme `hashicorpvault://` is needed to distinguish a Vault secret from other secret references. It is followed by the identifier of the Vault secret manager.

For example, if you have a HashiCorp Vault connector with the identifier `myVault` in the Account scope and a secret with the name `example` present in the vault path `/harness/testpath` with the following values:

You can reference the value of `key1` for the secret `example` using the following expression:

For a HashiCorp Vault connector at the Org scope, use the following expression:

For a HashiCorp Vault connector at the Project scope, use the following expression:

To dynamically reference secrets in HashiCorp Vault, make sure you use the expression in the following format: `<+secrets.getValue()>`

#### Option: AWS Secrets Manager secretsDirect link to heading(option-aws-secrets-manager-secrets)

You can create a Harness secret that refers to an existing secret in AWS Secrets Manager using the name of the secret, and a prefix if needed. For example, `mySecret`.

**Referencing secret keys**

In AWS Secrets Manager, your secrets are specified as key-value pairs, using a JSON collection:

To reference a specific key in your Harness secret, add the key name following the secret name, like `secret_name#key_name`. In the above example, the secret is named **example4docs**. To reference the **example1** key, you would enter `example4docs#example1`.

**Referencing pre-existing secrets**

For AWS secret manager, you can also use expressions to reference pre-existing secrets using a fully-qualified path, such as `awssecretsmanager://<connector_identifier>/<secret>`.

With this type of reference, you do not need to pre-create secrets.

The scheme `awssecretsmanager://` is needed to distinguish an AWS secret manager secret from other secret references. The identifier of the secret manager follows this.

For example, if you have an AWS secret manager connector with the identifier `exampleAWS` in the Account scope and a secret with the name `example` present in it.

You can reference the secret example using the following expression:

For an AWS secret manager connector at the Org scope, use the following expression:

For an AWS secret manager connector at the Project scope, use the following expression:

To dynamically reference secrets in the AWS secret manager, make sure you use the expression in the following format: `<+secrets.getValue()`>

#### Option: Azure Key Vault secretsDirect link to heading(option-azure-key-vault-secrets)

You can create a Harness secret that refers to an existing secret in Azure Key Vault, using that secret's name \(for example: `azureSecret`\). You can also specify the secret's version \(for example: `azureSecret/05`\).

For Azure Key Vault secret manager, you can also use expressions to reference pre-existing secrets using a fully-qualified path, such as `azurevault://My_AzureVault/mySecret`.

The scheme `azurevault://` is needed to distinguish an Azure Key Vault secret from other secret references. The identifier of the secret manager follows this.

For example, if you have an Azure Key Vault connector with the identifier `exampleAzureKeyVault` in the Account scope and a secret with the name `example` present in it.

For an Azure Key Vault secret manager connector at the Org scope, use the following expression:

For an Azure Key Vault secret manager at the Project scope, use the following expression:

To dynamically reference secrets in the Azure Key Vault, make sure you use the expression in the following format: `<+secrets.getValue()>`

#### Option: GCP Secret ManagerDirect link to heading(option-gcp-secret-manager)

For GCP secret manager, you can also use expressions to reference pre-existing secrets using a fully-qualified path, such as `gcpsecretsmanager://My_GoogleSM/mySecret`.

The scheme `gcpsecretsmanager://` is needed to distinguish a GCP secret manager secret from other secret references. The identifier of the secret manager follows this.

**Supported reference formats**

What you add after the connector identifier depends on which secret you want, and on whether that secret lives in the connector default project or in another GCP project.

What you want to reference

Path after the connector identifier

Example

The latest version of a secret in the connector default project

`secretName`

`gcpsecretsmanager://exampleGCP/example`

A specific version of a secret in the connector default project

`secretName/version`

`gcpsecretsmanager://exampleGCP/example/7`

A secret in a different GCP project that the connector can access

`gcpProject/secretName/version`

`gcpsecretsmanager://exampleGCP/my-gcp-project/example/latest`

For `version`, enter a version number such as `1` or `7`, or enter `latest` to resolve the most recent version at runtime.

The following examples use a GCP secret manager connector with the identifier `exampleGCP` and a secret named `example`.

**Reference the latest version of a secret in the connector default project:**

**Reference a specific version of a secret in the connector default project:**

**Reference a secret in another GCP project:**

When you name a GCP project, always include the version as well. Harness reads `gcpsecretsmanager://exampleGCP/my-gcp-project/example` as the secret `my-gcp-project` at version `example`, not as the secret `example` in the project `my-gcp-project`. Harness accepts the expression, and GCP fails later, when the secret is fetched.

References to a secret in another GCP project require Harness Delegate version **26.01.88200** or later, and the connector service account needs Secret Manager permissions in that project. Go to to review the required IAM permissions. References that use the connector default project have no delegate version requirement beyond the connector itself.

No format is gated by a feature flag. The `PL_GCPSM_OIDC_CONNECTOR_CROSS_PROJECT_ACCESS` flag controls only the **Project** dropdown in the secret creation and edit flow.

**Connector scope prefixes**

Prefix the scheme with the scope of the connector when the connector is not in the same project as the pipeline. The Harness scope prefix sits in front of the scheme, and does not change the path that follows the connector identifier. Project, org, and account scope connectors all support every format above, including references to another GCP project.

For a connector at the Account scope, use the following expression:

For a connector at the Org scope, use the following expression:

For a connector at the Project scope, use no prefix:

Scope prefixes combine with a cross-project reference. For example, to reference the latest version of the secret `example` in the GCP project `my-gcp-project`, use one of the following expressions, depending on the scope of the connector:

To dynamically reference secrets in GCP secret manager, make sure you use the expression in the following format: `<+secrets.getValue()>`

#### Option: Reference JSON secretsDirect link to heading(option-reference-json-secrets)

Harness supports the ability to reference JSON secrets for the following secret managers.
- AWS KMS Secret Manager
- AWS Secret Manager
- Azure Key Vault Secret Manager
- HashiCorp Vault Secret Manager