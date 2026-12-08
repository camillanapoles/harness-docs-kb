---
title: "auth-401-errors"
path: /artifact-registry/troubleshooting-and-resources/authorization-and-authentication/auth-401-errors.md
depth: 3
in_degree: 1
out_degree: 6
images_b64: 0
---
## Next stepsDirect link to heading(next-steps)
- [403 authorization errors](../../../artifact-registry/troubleshooting-and-resources/authorization-and-authentication/auth-403-errors.md)
- [RBAC in Harness](../../../harness-platform/use-harness-platform/platform-access-control.md)
- [Artifact Registry security](../../../artifact-registry/use-artifact-registry/platform-integrations/security-integrations/ar-security.md)

| [Previous Authorization & Authentication](../../../artifact-registry/troubleshooting-and-resources/authorization-and-authentication.md) | [Next 403 Errors in Pipeline Execution](../../../artifact-registry/troubleshooting-and-resources/authorization-and-authentication/auth-403-errors.md) |

Last updated 2 months ago

Was this helpful?
```bash
cat temp_dockercfg | base64 -w 0 > dockercfg
```
```
apiVersion: v1
kind: Secret
metadata:
 name: <some_identifier>-dockercfg
 namespace: <your_namespace>
type: kubernetes.io/dockercfg
data:
 .dockercfg: <encoded_dockercfg_from_previous_step>
```
```bash
kubectl apply -f secret.yaml -n <namespace>
```
```
{{- if .Values.dockercfg }}
---
apiVersion: v1
kind: Secret
metadata:
 name: "<some_identifier_you_used_previously>-dockercfg"
 namespace: {{.Values.namespace}}
 annotations:
  harness.io/skip-versioning: "true"
data:
 .dockercfg: {{ .Values.dockercfg }}
type: kubernetes.io/dockercfg
{{- end }}
```
```
imagePullSecrets:
 - name: <some_identifier_you_used_previously>-dockercfg
```
```
dockercfg: <+artifact.imagePullSecret>
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This document provides steps to resolve "401 Unauthorized" errors when pulling images from Harness Artifact Registry. 401 Unauthorized errors occur when Harness Artifact Registry fails to authenticate image pull requests from the Kubernetes cluster.

**CLUSTER SECRETS**

Ensure your cluster has the correct `imagePullSecrets` and Kubernetes secrets configured.

### PrerequisitesDirect link to heading(prerequisites)

**Generate a Harness Personal Access Token \(PAT\)** to access the registry, **base64 encode your credentials** with the below command, **then save the output** for use in your Kubernetes secrets.

```bash
echo -n "<your_email>:<your_PAT>" | base64
```
* * *

Ensure that your Kubernetes cluster is securely configured to authenticate and pull images from the Harness Artifact Registry by setting up and applying the necessary Docker authentication secrets with the following steps:

#### Create a temporary dockercfg fileDirect link to heading(create-a-temporary-dockercfg-file)

Create a temporary `temp_dockercfg` file to store Docker authentication settings if they are not already in `~/.docker/config.json`.

```
{
 "pkg.harness.io": {
  "username": "<registry_username>",
  "password": "<registry_PAT_or_SAT>",
  "email": "<registry_email>",
  "auth": "<encoded_PAT_you_copied_from_previous_step>"
 }
}
```
**Encode the temporary dockercfg file**

Encode the `temp_dockercfg` file. Encoding is necessary for Kubernetes to read the authentication settings.
- **Note:** Save the output for the next step.

#### Create a secret fileDirect link to heading(create-a-secret-file)

Create a `secrets.yaml` file to store the encoded Docker configuration as a Kubernetes secret.

#### Apply the secret in KubernetesDirect link to heading(apply-the-secret-in-kubernetes)

Make the secret available for image pulls in the specified namespace.

#### Update your deployment manifestDirect link to heading(update-your-deployment-manifest)

Reference the secret in your deployment for image pulls.

#### Modify the deployment specDirect link to heading(modify-the-deployment-spec)

Ensure Kubernetes uses the secret when pulling images.

#### Update your values fileDirect link to heading(update-your-values-file)

Update your `values.yaml` file to configure the deployment values for image pull secrets.

Deploy the updated manifest and monitor the pod status to ensure the image is pulled successfully without authentication errors.

### Kubernetes-specific guidesDirect link to heading(kubernetes-specific-guides)

Go to the [Private Registry for Kubernetes guide](../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/kubernetes/cd-kubernetes-category/pull-an-image-from-a-private-registry-for-kubernetes.md) or [Add Container Images as Artifacts](../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/kubernetes/cd-kubernetes-category/add-artifacts-for-kubernetes-deployments.md) for more details on how to pull an image from a private registry, or to add container images as artifacts for Kubernetes deployments.