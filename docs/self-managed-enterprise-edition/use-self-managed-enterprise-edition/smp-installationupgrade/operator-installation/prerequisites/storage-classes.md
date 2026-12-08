---
title: "storage-classes"
path: /self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/prerequisites/storage-classes.md
depth: 5
in_degree: 6
out_degree: 2
images_b64: 0
---
### Storage classes by platformDirect link to heading(storage-classes-by-platform)

Use the recommended storage class for your provider. Each provider names its classes differently, so confirm the exact name against the provider documentation in the last column.

Platform

Recommended StorageClass

Documentation

**AWS EKS**

`gp2` or `gp3`

[EKS Storage Classes](https://docs.aws.amazon.com/eks/latest/userguide/create-storage-class.md)

**Azure AKS**

`managed-csi` or `managed-csi-premium`

[AKS Storage Classes](https://learn.microsoft.com/en-us/azure/aks/concepts-storage#storage-classes)

**GKE**

`standard-rwo` or `premium-rwo`

[GKE Storage Classes](https://docs.cloud.google.com/kubernetes-engine/docs/concepts/persistent-volumes#storageclasses)

### Verify available storage classesDirect link to heading(verify-available-storage-classes)

Run the following command to list the storage classes your cluster already provides.

```
kubectl get storageclass
```
### Set the storage classDirect link to heading(set-the-storage-class)

Set the storage class with whichever method you use to install.

Set the storage class in `values.yaml`:

```
cluster:
 tfi:
  storageClass: gp3
```
Pass the storage class during installation:

```bash
--pi-set cluster.tfi.storageClass=gp3
```
Or use the `-i` shorthand:

```bash
-i storageClass=gp3
```
The operator passes this value to all platform services that require persistent storage.

| [Previous Kubernetes Cluster Requirements](../../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/prerequisites/kubernetes-cluster-requirements.md) | [Next DNS and TLS Certificates](../../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/prerequisites/dns-and-tls-certificates.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The Harness Platform requires dynamic volume provisioning via a Kubernetes StorageClass. The correct storage class depends on your cluster provider.