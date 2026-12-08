---
title: "reference-secrets-from-a-sm"
path: /self-managed-enterprise-edition/use-self-managed-enterprise-edition/advanced-configuration/reference-secrets-from-a-sm.md
depth: 3
in_degree: 3
out_degree: 2
images_b64: 0
---
### Before you beginDirect link to heading(before-you-begin)

Install an external secrets operator and set up a `ClusterSecretStore` or `SecretStore` before you reference secrets in your overrides.

#### PrerequisitesDirect link to heading(prerequisites)

The following prerequisites are needed:
- Knowledge of [external secret operators](https://external-secrets.io/latest/).
- Installation of an [operator](https://external-secrets.io/latest/introduction/getting-started/).
- A `ClusterSecretStore` or `SecretStore` set up for your secret. Go to [External Secret Spec](https://external-secrets.io/latest/provider/kubernetes/) in the Kubernetes documentation for details.
- Test creating an `externalSecret` object that can pull the secret and create a Kubernetes object.

#### Reference Harness CCM secrets via external secretsDirect link to heading(reference-harness-ccm-secrets-via-external-secrets)

You can add an external secret reference for your Harness CCM secrets to your `overrides.yaml` file.

For example, the `batch-processing` service uses the `S3_SYNC_CONFIG_ACCESSKEY` secret. Suppose you want to reference it from a different provider.

Here is the override syntax:

```
ccm:
 batch-processing:
  secrets:
   secretManagement:
    externalSecretsOperator:
     - secretStore:
       name: ""
       kind: ""
      remoteKeys:
       S3_SYNC_CONFIG_ACCESSKEY:
        name: ""
       S3_SYNC_CONFIG_SECRETKEY:
        name: ""
       ...
```
When utilizing GCP Secret Manager, you must establish either a `ClusterSecretStore` or a `SecretStore` within your GCP environment. Configure these stores with appropriate workload identity or `serviceAccount` permissions to access secrets from the secret manager.

For instance, name your `ClusterSecretStore` as `gcp-sm-css`. Inside the secret manager, ensure there is a secret named `ccm-s3-config` that holds the requisite value.

Here is how the override should be structured:

#### Secret list by serviceDirect link to heading(secret-list-by-service)

Here is the list of secrets that you can store externally for each service:
- `batch-Processing`
 - `NEXT_GEN_MANAGER_SECRET`
 - `CE_NG_SERVICE_SECRET`
 - `S3_SYNC_CONFIG_ACCESSKEY`
 - `S3_SYNC_CONFIG_SECRETKEY`
 - `HARNESS_CE_AZURE_CLIENTSECRET`
 - `HARNESS_CE_AZURE_SAS`
 - `HARNESS_CE_AZURE_CLIENTID`
 - `HARNESS_CE_AZURE_TENANTID`
 - `HMAC_ACCESS_KEY`
 - `HMAC_SECRET_KEY`
- `ce-nextgen`
 - `JWT_AUTH_SECRET`
 - `NEXT_GEN_MANAGER_SECRET`
 - `JWT_IDENTITY_SERVICE_SECRET`
 - `NOTIFICATION_CLIENT_SECRET`
 - `ACCESS_CONTROL_SECRET`
 - `AWS_ACCESS_KEY`
 - `AWS_SECRET_KEY`
 - `AWS_ACCOUNT_ID`
 - `AWS_DESTINATION_BUCKET`
 - `AWS_TEMPLATE_LINK`
 - `CE_AWS_TEMPLATE_URL`
 - `AZURE_APP_CLIENT_SECRET`
- `cloud-info`
 - `GCP_CREDENTIALS`

| [Previous Security Context Configuration](../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/advanced-configuration/configure-readonlyfilesystem.md) | [Next Set up disaster recovery](../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/advanced-configuration/set-up-disaster-recovery.md) |

Last updated 1 month ago

Was this helpful?
```
ccm:
 batch-processing:
  secrets:
   secretManagement:
    externalSecretsOperator:
     - secretStore:
       name: "gcp-sm-css"
       kind: "ClusterSecretStore"
      remoteKeys:
       S3_SYNC_CONFIG_ACCESSKEY:
        name: "ccm-s3-config"
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Harness Self-Managed Enterprise Edition supports the ability to reference secrets for Harness Cloud Cost Management \(CCM\) from a an external secret manager in your Helm overrides.