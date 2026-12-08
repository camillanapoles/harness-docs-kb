---
title: "yaml"
path: /web-application-and-api-protection/installation/platform-agent/kubernetes/yaml.md
depth: 4
in_degree: 5
out_degree: 3
images_b64: 0
---
## Label namespaceDirect link to heading(label-namespace)

**Create traceable namespace**
Enter the following command to create a traceableai namespace:

```csharp
kubectl create namespace traceableai
```
* * *

## Install traceable service in a Kubernetes clusterDirect link to heading(install-traceable-service-in-a-kubernetes-cluster)

Enter the following command to install traceable service in a Kubernetes cluster. Give a meaningful name to the cluster to identify it on Traceable’s Dashboard:

> export CLUSTER\_NAME=<cluster name>
> export ENV=<dev,test,stage,prod>

```bash
kubectl --namespace traceableai create secret generic cluster-name-secret --from-literal=cluster-name=$CLUSTER_NAME
```
**Generate token**
Enter the following command to generate a unique token:

> export TOKEN=<Traceable Token>

```bash
kubectl --namespace traceableai create secret generic token-secret --from-literal=token=$TOKEN
```
**Apply the YAML file**
Enter the following command to apply Traceable’s YAML file:

```bash
kubectl apply -f https://downloads.traceable.ai/install/traceable-agent/manifests/kubernetes/latest/traceableai.yaml
```
**Set an environment variable**

```php
kubectl set env deployment/traceable-agent -n traceableai TA_ENVIRONMENT=$ENV
```
**Restart the pods**
* * *

## VerifyDirect link to heading(verify)

Enter the following command to verify a successful installation of traceable-agent:

For example,
* * *

## Next stepsDirect link to heading(next-steps)

Go to [Introduction](../../../../web-application-and-api-protection/installation/platform-agent/kubernetes/introduction.md) for details.

Go to [Helm](../../../../web-application-and-api-protection/installation/platform-agent/kubernetes/helm.md) for details.

Go to [Terraform](../../../../web-application-and-api-protection/installation/platform-agent/kubernetes/terraform.md) for details.

| [Previous Helm](../../../../web-application-and-api-protection/installation/platform-agent/kubernetes/helm.md) | [Next Terraform](../../../../web-application-and-api-protection/installation/platform-agent/kubernetes/terraform.md) |

Last updated 1 month ago

Was this helpful?
```php
kubectl rollout restart deployment -n $NAMESPACE
```
```bash
kubectl -n traceableai get pods
```
```
NAME                READY  STATUS  RESTARTS  AGE
traceable-agent-6df69c9886-lsfz4  1/1   Running  0     9m24s
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Make sure that you have gone through the prerequisites and other information in the Kubernetes topic before proceeding ahead.