---
title: "helm-oci-repository-aws-ecr"
path: /continuous-delivery/use-gitops/gitops-entities/repositories/helm-oci-repository-aws-ecr.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to choose between and for authenticating to Amazon ECR.
- How to configure IRSA so the Argo CD repo server assumes an IAM role to pull OCI Helm charts.
- How to install External Secrets Operator and rotate ECR tokens automatically.

## Before you beginDirect link to heading(before-you-begin)
- Go to to create an OCI Helm repository connection before you configure ECR authentication.
* * *

## Option 1: Use IRSA \(recommended\)Direct link to heading(option-1-use-irsa-recommended)

With IRSA, the `argocd-repo-server` pod assumes an IAM role through the EKS OIDC provider. The repo server authenticates to ECR using the AWS SDK, so you do not need to store or rotate any credentials.

### PrerequisitesDirect link to heading(prerequisites)
- **Amazon EKS cluster:** The GitOps Agent must run on an EKS cluster with an [OIDC provider enabled](https://docs.aws.amazon.com/eks/latest/userguide/enable-iam-roles-for-service-accounts.md).
- **OCI Helm repository:** An OCI Helm repository already added in Harness GitOps. Go to to set one up.

### Create an IAM role with ECR permissionsDirect link to heading(create-an-iam-role-with-ecr-permissions)
1. Create an IAM policy that grants read access to your ECR repositories:
Replace `<REGION>`, `<ACCOUNT_ID>`, and `<REPOSITORY_NAME>` with your values. To grant access to all repositories in the account, use `arn:aws:ecr:<REGION>:<ACCOUNT_ID>:repository/*`.
2. Create an IAM role and attach the policy from the previous step. Configure the trust policy to allow the `argocd-repo-server` service account to assume the role:
Replace `<ACCOUNT_ID>`, `<REGION>`, `<OIDC_ID>`, and `<AGENT_NAMESPACE>` with your values.

### Annotate the repo server service accountDirect link to heading(annotate-the-repo-server-service-account)

Annotate the `argocd-repo-server` service account with the IAM role ARN:

### Enable service account token mountingDirect link to heading(enable-service-account-token-mounting)

Ensure `automountServiceAccountToken` is set to `true` on the repo server deployment so the projected service account token is available to the AWS SDK:

### Restart the repo serverDirect link to heading(restart-the-repo-server)

Restart the repo server deployment to pick up the new service account annotation and token:

After the pods restart, the repo server authenticates to ECR automatically using the assumed IAM role. You do not need to provide a username, password, or token when you add the ECR repository in Harness.

**Verify the setup**

Run the following command from inside the repo server pod to confirm that the IAM role is assumed correctly:

The output should display the ARN of the IAM role you created.
* * *

## Option 2: Use External Secrets OperatorDirect link to heading(option-2-use-external-secrets-operator)

If IRSA is not available, use the [External Secrets Operator](https://external-secrets.io/) to rotate ECR tokens automatically. ESO fetches a fresh token from ECR at a configured interval and updates the Kubernetes secret that stores the repository credentials.

### Install External Secrets OperatorDirect link to heading(install-external-secrets-operator)

Install ESO in the cluster where Argo CD is running:

This installs ESO with the `ClusterSecretStore`, `ExternalSecret`, and `ECRAuthorizationToken` CRDs. The `ECRAuthorizationToken` generator produces a fresh ECR token on demand.

### Create AWS credentials in a Kubernetes secretDirect link to heading(create-aws-credentials-in-a-kubernetes-secret)

Create a Kubernetes secret that contains AWS access credentials. ESO uses these credentials to call the ECR `GetAuthorizationToken` API.

Replace `<AWS_ACCESS_KEY_ID>` and `<AWS_SECRET_ACCESS_KEY>` with your actual credentials.

### Create the ECR token generatorDirect link to heading(create-the-ecr-token-generator)

Create a file named `generator.yaml` with the following content:

Replace `<REGION>` with the AWS region of your ECR registry \(for example, `us-west-1`\).

Apply the generator:

### Create the ExternalSecretDirect link to heading(create-the-externalsecret)

Identify the Kubernetes secret that stores your OCI Helm repository credentials. List the repo secrets in the Argo CD namespace:

Inspect the target secret to confirm it corresponds to your ECR repository:

Create a file named `external-secret.yaml`. Replace the placeholder values before applying:
- `REPO_SECRET_NAME`: the Kubernetes secret name for your repository \(for example, `repo-1234567890`\).

In the `template.data.password` field, use the Go template expression `"&#123;&#123; .password &#125;&#125;"` to inject the rotated password into the secret.

Set the `password` value under `template.data` to the Go template expression shown above. This injects the ECR token fetched by the generator into the repository secret.

Apply the ExternalSecret:

Key fields in the ExternalSecret:
- `refreshInterval`**:** How often ESO fetches a new ECR token. ECR tokens expire after 12 hours, so `12h` or shorter is recommended.
- `creationPolicy: Merge`**:** ESO merges the new `password` field into the existing secret rather than recreating it. This preserves the other fields \(URL, type, enableOCI\) that Argo CD requires.
- `generatorRef`**:** Points to the `ECRAuthorizationToken` generator created in the previous step.

## Next stepsDirect link to heading(next-steps)
- [Add a Harness GitOps repository](../../../../continuous-delivery/use-gitops/gitops-entities/repositories/add-a-harness-git-ops-repository.md): Add the OCI Helm repository connection that uses this authentication.
- Go to the [External Secrets Operator documentation](https://external-secrets.io/) to review ESO concepts and installation options.

| [Previous Add a Harness GitOps repository](../../../../continuous-delivery/use-gitops/gitops-entities/repositories/add-a-harness-git-ops-repository.md) | [Next Access OCI Helm charts in Google Artifact Registry](../../../../continuous-delivery/use-gitops/gitops-entities/repositories/helm-oci-repository-google-gar.md) |

Last updated 1 month ago

Was this helpful?
```
{
 "Version": "2012-10-17",
 "Statement": [
  {
   "Effect": "Allow",
   "Action": [
    "ecr:GetAuthorizationToken"
   ],
   "Resource": "*"
  },
  {
   "Effect": "Allow",
   "Action": [
    "ecr:BatchGetImage",
    "ecr:GetDownloadUrlForLayer",
    "ecr:BatchCheckLayerAvailability"
   ],
   "Resource": "arn:aws:ecr:<REGION>:<ACCOUNT_ID>:repository/<REPOSITORY_NAME>"
  }
 ]
}
```
```
{
 "Version": "2012-10-17",
 "Statement": [
  {
   "Effect": "Allow",
   "Principal": {
    "Federated": "arn:aws:iam::<ACCOUNT_ID>:oidc-provider/oidc.eks.<REGION>.amazonaws.com/id/<OIDC_ID>"
   },
   "Action": "sts:AssumeRoleWithWebIdentity",
   "Condition": {
    "StringEquals": {
     "oidc.eks.<REGION>.amazonaws.com/id/<OIDC_ID>:sub": "system:serviceaccount:<AGENT_NAMESPACE>:argocd-repo-server",
     "oidc.eks.<REGION>.amazonaws.com/id/<OIDC_ID>:aud": "sts.amazonaws.com"
    }
   }
  }
 ]
}
```
```bash
kubectl annotate serviceaccount argocd-repo-server \

 -n <AGENT_NAMESPACE> \

 eks.amazonaws.com/role-arn=arn:aws:iam::<ACCOUNT_ID>:role/<ROLE_NAME>
```
```bash
kubectl patch deployment argocd-repo-server -n <AGENT_NAMESPACE> \

 --patch '{"spec":{"template":{"spec":{"automountServiceAccountToken": true}}}}'
```
```bash
kubectl rollout restart deployment argocd-repo-server -n <AGENT_NAMESPACE>
```
```bash
kubectl exec -it deployment/argocd-repo-server -n <AGENT_NAMESPACE> -- \

 aws sts get-caller-identity
```
```bash
helm repo add external-secrets https://charts.external-secrets.io
helm install external-secrets \

 external-secrets/external-secrets \

 -n external-secrets \

 --create-namespace \

 --set installCRDs=true
```
```bash
kubectl create secret generic awssm-secret \

 --from-literal=access-key=<AWS_ACCESS_KEY_ID> \

 --from-literal=secret-access-key=<AWS_SECRET_ACCESS_KEY>
```
```
apiVersion: generators.external-secrets.io/v1alpha1
kind: ECRAuthorizationToken
metadata:
 name: ecr-gen
spec:
 region: <REGION>
 auth:
  secretRef:
   accessKeyIDSecretRef:
    name: "awssm-secret"
    key: "access-key"
   secretAccessKeySecretRef:
    name: "awssm-secret"
    key: "secret-access-key"
```
```bash
kubectl apply -f generator.yaml
```
```bash
kubectl get secret -n <AGENT_NAMESPACE> -l argocd.argoproj.io/secret-type=repository
```
```bash
kubectl get secret <REPO_SECRET_NAME> -n <AGENT_NAMESPACE> -o yaml
```
```
apiVersion: external-secrets.io/v1beta1
kind: ExternalSecret
metadata:
 name: REPO_SECRET_NAME
spec:
 refreshInterval: "12h"
 target:
  name: REPO_SECRET_NAME
  creationPolicy: Merge
  template:
   data:
    password: TEMPLATE_EXPRESSION
 dataFrom:
  - sourceRef:
    generatorRef:
     apiVersion: generators.external-secrets.io/v1alpha1
     kind: ECRAuthorizationToken
     name: "ecr-gen"
```
```bash
kubectl apply -f external-secret.yaml
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Amazon ECR issues short-lived authentication tokens that expire after 12 hours. To pull OCI Helm charts from a private ECR registry, the Argo CD repo server must authenticate to ECR continuously. There are two approaches:
- **IRSA \(recommended\):** Attach an IAM role with ECR permissions directly to the `argocd-repo-server` service account using IAM Roles for Service Accounts. The repo server uses AWS IAM APIs to authenticate natively, with no stored credentials or token rotation required.
- **External Secrets Operator \(ESO\):** Install ESO in the cluster and configure it to rotate the ECR token in the Kubernetes secret that stores the repository credentials.

Use IRSA when your GitOps Agent runs on Amazon EKS. Use ESO when IRSA is not available \(for example, self-managed Kubernetes clusters outside of EKS\).