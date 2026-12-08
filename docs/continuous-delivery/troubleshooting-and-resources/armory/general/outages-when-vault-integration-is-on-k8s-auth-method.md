---
title: "outages-when-vault-integration-is-on-k8s-auth-method"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/outages-when-vault-integration-is-on-k8s-auth-method.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

On Kubernetes 1.21 the [ServiceAccount Issuer Discovery feature](https://kubernetes.io/docs/tasks/configure-pod-container/configure-service-account/#service-account-issuer-discovery) is on stable release and is enabled by default. This means that the JSON Web Token \(JWT\) format of the service accounts is changing to have a more secure formatPrevious format:

```
{
 "iss": "kubernetes/serviceaccount",
 "kubernetes.io/serviceaccount/namespace": "spinnaker",
 "kubernetes.io/serviceaccount/secret.name": "test-token-5v2cp",
 "kubernetes.io/serviceaccount/service-account.name": "test",
 "kubernetes.io/serviceaccount/service-account.uid": "0ecb5560-7d43-4883-ae85-d07cf635d2d2",
 "sub": "system:serviceaccount:spinnaker:test"
}
```
New format:

```
{
 "aud": [
  "https://kubernetes.default.svc"
 ],
 "exp": 1661509326,
 "iat": 1629973326,
 "iss": "https://oidc.server.something",
 "kubernetes.io": {
  "namespace": "spinnaker",
  "pod": {
   "name": "debugging-tools-6464df994b-46wsq",
   "uid": "90451169-29cb-4e2d-8ee8-4c1e2c293a3c"
  },
  "serviceaccount": {
   "name": "test",
   "uid": "affc78ef-fa4b-4ba8-bb00-f9cc51d65408"
  },
  "warnafter": 1629976933
 },
 "nbf": 1629973326,
 "sub": "system:serviceaccount:spinnaker:test"
}
```
### CauseDirect link to heading(cause)

The change in formatting will potentially break the Vault Kubernetes authentication method depending on the Vault Kubernetes backend configuration, throwing the message:

`ISS claim invalid`

Therefore, this will cause Spinnaker and Spinnaker-operator not to be able to retrieve secrets from Vault.

| [Previous OSS Commits and their Relation to Armory Enterprise Releases](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/oss-commits-and-their-relation-to-armory-enterprise-releases.md) | [Next Overriding Terraform Available Versions via init containers](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/overriding-terraform-available-versions-via-init-containers.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.