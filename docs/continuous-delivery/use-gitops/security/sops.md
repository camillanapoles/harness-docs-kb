---
title: "sops"
path: /continuous-delivery/use-gitops/security/sops.md
depth: 3
in_degree: 2
out_degree: 5
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How and apply to Harness GitOps
- How to for SOPS
- How to encrypt secrets with , , or
- How to reference decrypted values files from a Helm GitOps application
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Helm-based GitOps application**: Harness supports SOPS only for Helm-based applications. Go to [Manage GitOps applications](../../../continuous-delivery/use-gitops/application/manage-gitops-applications.md) to review application setup.
- **GitOps Agent access**: You need cluster access to patch the Argo CD repo server in the agent namespace when you mount keys or enable AWS or GCP identity.
- **Key management access**: You need permission to create keys in age, PGP, AWS KMS, or GCP KMS, depending on the method you choose.
- **BYOA only**: If you migrate an existing Argo CD setup with Bring Your Own Argo CD \(BYOA\), complete before you encrypt secrets.
* * *

## Supported key management systemsDirect link to heading(supported-key-management-systems)

Mozilla SOPS supports the following key management systems:
- AWS Key Management Service \(AWS KMS\)
- Google Cloud Key Management Service \(Cloud KMS\)
- Azure Key Vault
- age file encryption
- Pretty Good Privacy \(PGP\)
* * *

## Known limitationsDirect link to heading(known-limitations)

Harness supports SOPS only for Helm-based applications.

**Asymmetric keys are not supported**

SOPS does not support asymmetric keys for encrypting and decrypting secrets when you use external key management systems such as AWS KMS and Google Cloud KMS. This is a SOPS limitation.
* * *

## Encrypt secretsDirect link to heading(encrypt-secrets)

Use the following procedure to implement SOPS:
1. If you use the Bring Your Own Argo CD \(BYOA\) method to migrate your existing Argo CD setup to Harness GitOps, .
2. Encrypt secrets by using one of the following tools:
  - age
  - PGP
  - AWS KMS \(with IAM Roles for Service Accounts, IRSA\)
  - GCP KMS

### Prepare the BYOA agent \(only if you are using BYOA\)Direct link to heading(prepare-the-byoa-agent-only-if-you-are-using-byoa)

Perform the following steps to prepare the BYOA agent:
1. Patch the Argo CD repo server:

Use the following YAML configuration in `argocd-repo-server-sops-patch.yaml`:
1. Patch the `argocd-cm` ConfigMap:

Use the following YAML configuration in `argocd-cm-sops-patch.yaml`:

### Use age or PGPDirect link to heading(use-age-or-pgp)

Use the following procedure to encrypt your secrets with age or PGP. Only the first step differs. Later steps are common to age and PGP.

Perform the following steps to encrypt a secret with age or PGP:
1. \(If using age\) Create a key pair and store the keys in a file named `key.txt`:
1. \(If using PGP\) Create a key pair and store the keys in a file named `key.asc`:
  1. Generate a key pair:
  1. List the generated keys:
  1. From the output of the previous command, copy the ID \(it appears after the forward slash \(`/`\) in the `sec` field\), then use it in place of `ID` in the following command:
2. Mount the key as a volume on the Argo CD repo server so the agent can access the private key and decrypt the secret.
  1. Create a Kubernetes secret from file `key.txt`. For example:
  1. Mount the secret to the Argo CD repo server:
3. Verify that the Argo CD repo server has the following YAML configuration:
1. Encrypt the data by using one of the following methods:
  - Method 1:
   1. Create a `.sops.yaml` file in the root directory and set creation rules for the path:
   1. Run the following command:
  - Method 2: Run the following command:
2. Add the following secret reference in the secrets field of the Helm application:

### Use AWS KMS \(with IRSA\)Direct link to heading(use-aws-kms-with-irsa)

Perform the following steps to use AWS KMS to encrypt secrets:
1. Create a symmetric key in AWS KMS. Go to [Create a KMS key](https://docs.aws.amazon.com/kms/latest/developerguide/create-keys.md) in the AWS documentation. Use a symmetric key; SOPS does not support asymmetric KMS keys for this flow.
2. Create an IAM role with the following policies and trust relationship.
Trust policy:
Permission policy:
3. Annotate the `argocd-repo-server` service account in the agent namespace with the role you created:
1. Use the following patch command to set `automountServiceAccountToken` in the repo server deployment to `true`:
1. Restart the `argocd-repo-server` deployment.
2. Encrypt the secret by doing one of the following:
  - Run the following command \(replace placeholders with your KMS key ARN and file paths\):
  - Set up creation rules as follows:
3. Add the following secret reference in the application:

### Use GCP KMSDirect link to heading(use-gcp-kms)

Perform the following steps to use GCP KMS to encrypt secrets:
1. Link the `argocd-repo-server` service account to a Google service account.
The Google service account must have the `cloudkms.cryptoKeyVersions.useToDecrypt` permission. One way to assign that permission is to grant the role `roles/cloudkms.cryptoKeyDecrypter`.
2. Annotate the `argocd-repo-server` service account in the agent namespace with the Google service account:
1. Restart the Argo CD repo server deployment.
2. Encrypt the secret by doing one of the following:
  - Run the following command \(replace placeholders with your GCP KMS key resource name and file paths\):
  - Set up creation rules as follows:
3. Add the following secret reference in the application:
* * *

## TroubleshootingDirect link to heading(troubleshooting)

Helm application sync fails after adding a secrets:// values reference

Confirm that `helm.valuesFileSchemes` in `argocd-cm` includes the `secrets` schemes from the BYOA patch \(or the equivalent Harness-managed agent configuration\), and that the private key or cloud identity is mounted or annotated on `argocd-repo-server`.

SOPS cannot decrypt with AWS KMS or GCP KMS

Confirm that you created a symmetric key, that the repo server service account has decrypt permission, and that `automountServiceAccountToken` is set to `true`. Asymmetric KMS keys are not supported by SOPS for this flow.

age or PGP decrypt fails on the repo server

Confirm that the Kubernetes secret is mounted at the path referenced in the Helm secrets URI \(for example `/dev-private-key/key.txt`\) and that the URI scheme matches your key type \(`secrets+age-import` or the equivalent GPG import scheme\).
* * *

## Next stepsDirect link to heading(next-steps)
- [External Secrets Operator integration](../../../continuous-delivery/use-gitops/security/external-secrets-integration.md): Sync secrets from an external secret store into GitOps.
- [Secret injection with the Harness plugin](../../../continuous-delivery/use-gitops/security/secret-injection-harness-plugin.md): Inject Harness secrets into GitOps manifests.
- [GitOps audit trail](../../../continuous-delivery/use-gitops/security/audit-trail.md): Review GitOps security and audit events.

| [Previous Audit Trail for GitOps](../../../continuous-delivery/use-gitops/security/audit-trail.md) | [Next Dashboards](../../../continuous-delivery/use-gitops/dashboards.md) |

Last updated 1 month ago

Was this helpful?
```bash
kubectl patch deployment argocd-repo-server -n <agent namespace> --patch-file=argocd-repo-server-sops-patch.yaml
```
```bash
apiVersion: apps/v1
kind: Deployment
metadata:
 name: argocd-repo-server
spec:
 template:
  spec:
   containers:
    - name: argocd-repo-server
     env:
      - name: HELM_PLUGINS
       value: /helm-sops-tools/helm-plugins/
      - name: HELM_SECRETS_CURL_PATH
       value: /helm-sops-tools/curl
      - name: HELM_SECRETS_SOPS_PATH
       value: /helm-sops-tools/sops
      - name: HELM_SECRETS_KUBECTL_PATH
       value: /helm-sops-tools/kubectl
      - name: HELM_SECRETS_BACKEND
       value: sops
      - name: HELM_SECRETS_VALUES_ALLOW_SYMLINKS
       value: "false"
      - name: HELM_SECRETS_VALUES_ALLOW_ABSOLUTE_PATH
       value: "true"
      - name: HELM_SECRETS_VALUES_ALLOW_PATH_TRAVERSAL
       value: "true"
      - name: HELM_SECRETS_WRAPPER_ENABLED
       value: "true"
      - name: HELM_SECRETS_HELM_PATH
       value: /usr/local/bin/helm
     volumeMounts:
      - mountPath: /helm-sops-tools
       name: helm-sops-tools
      - mountPath: /usr/local/sbin/helm
       subPath: helm
       name: helm-sops-tools
   initContainers:
    - name: sops-helm-secrets-tool
     image: docker.io/harness/gitops-agent-installer-helper:v0.0.1
     imagePullPolicy: IfNotPresent
     command: [ sh, -ec ]
     args:
      - |
       cp -r /custom-tools/. /helm-sops-tools
       cp /helm-sops-tools/helm-plugins/helm-secrets/scripts/wrapper/helm.sh /helm-sops-tools/helm
       chmod +x /helm-sops-tools/*
     volumeMounts:
      - mountPath: /helm-sops-tools
       name: helm-sops-tools
   serviceAccountName: argocd-repo-server
   volumes:
    - name: helm-sops-tools
     emptyDir: {}
```
```bash
kubectl patch configmap argocd-cm -n <agent namespace> --patch "$(cat argocd-cm-sops-patch.yaml)"
```
```
apiVersion: v1
kind: ConfigMap
metadata:
 name: argocd-cm
data:
 helm.valuesFileSchemes: >-
   secrets+gpg-import, secrets+gpg-import-kubernetes,
   secrets+age-import, secrets+age-import-kubernetes,
   secrets,secrets+literal,
   https
```
```bash
age-keygen -o key.txt
```
```bash
gpg --full-generate-key
```
```bash
gpg --list-secret-keys --keyid-format=long
```
```bash
gpg --armor --export ID > key.asc
```
```bash
kubectl create secret generic dev-private-key --from-file=key.txt
```
```bash
kubectl patch deployment argocd-repo-server -n <agent namespace> --type json -p '[
{
  "op": "add",
  "path": "/spec/template/spec/volumes/-",
  "value": {
  "name": "dev-private-key",
  "secret": {
    "secretName": "dev-private-key"
  }
  }
},
{
  "op": "add",
  "path": "/spec/template/spec/containers/0/volumeMounts/-",
  "value": {
  "mountPath": "/dev-private-key/",
  "name": "dev-private-key"
  }
}
]'
```
```
repoServer:
 volumes:
  - name: dev-private-key
   secret:
    secretName: dev-private-key
 volumeMounts:
  - mountPath: /dev-private-key/
   name: dev-private-key
```
```
creation_rules:
 - path_regex: 'environment/secrets/dev/(.*).yaml'
  age: 'my-public-key'
```
```bash
sops -e --in-place environment/secrets/dev/values-enc.yaml
```
```bash
sops -e --age [age-public-key] [input-file] > [output-file]
```
```
secrets+age-import:///dev-private-key/key.txt?secrets.yaml
```
```
{
 "Effect": "Allow",
 "Principal": {
  "Federated": "<OIDC_PROVIDER>"
 },
 "Action": "sts:AssumeRoleWithWebIdentity",
 "Condition": {
  "StringEquals": {
   "<OIDC>:sub": "system:serviceaccount:<AGENT_NAMESPACE>:argocd-repo-server"
  }
 }
}
```
```
{
 "Sid": "Argo CDKMS",
 "Effect": "Allow",
 "Action": [
  "kms:Decrypt*",
  "kms:Encrypt*",
  "kms:GenerateDataKey",
  "kms:ReEncrypt*",
  "kms:DescribeKey"
 ],
 "Resource": [
  "<dev key created in step 1>",
  "<UAT key>"
 ]
}
```
```
{
 "Sid": "AssumeRole",
 "Effect": "Allow",
 "Action": "sts:AssumeRole",
 "Resource": "*"
}
```
```html
eks.amazonaws.com/role-arn: arn:aws:iam::<acc id>:role/<role>
```
```bash
kubectl patch deployment argocd-repo-server -n sops-setup-test --patch '{"spec":{"template":{"spec":{"automountServiceAccountToken": true}}}}'
```
```bash
sops -e --kms <kms-key-arn> <input-file> > <output-file>
```
```html
- path_regex: 'environment/secrets/qa/(.*).yaml'
 kms: <arn>
```
```
secrets://environment/secrets/qa/values-enc.yaml
```
```
iam.gke.io/gcp-service-account: <GOOGLE SERVICE ACCOUNT EMAIL ID>
```
```bash
sops -e --gcp-kms <gcp-kms-key> <input-file> > <output-file>
```
```
- path_regex: 'environment/secrets/qa/(.*).yaml'
 gcp_kms: <key>
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

GitOps uses Git as the source of truth for infrastructure and application configuration, so it needs access to secrets such as authentication tokens and private keys. Storing secrets in Git creates a security risk and must not be allowed, even when the Git repository is private and uses access controls.

Mozilla SOPS helps you store encrypted secrets in Git. After you store encrypted secrets in Git, SOPS decrypts them by using keys that you store as Kubernetes secrets.