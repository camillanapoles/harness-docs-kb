---
title: "kubernetes-cluster-requirements"
path: /self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/prerequisites/kubernetes-cluster-requirements.md
depth: 5
in_degree: 5
out_degree: 2
images_b64: 0
---
### Resource profilesDirect link to heading(resource-profiles)

The Harness Platform uses **resource profiles** to match your deployment scale. Select a profile based on your expected usage.

The following table lists each profile with the concurrent pipeline capacity, the team size it suits, and the YAML file that defines it.

Profile

Concurrent Pipelines

Recommended Team Size

YAML File

**Small**

Up to 50

Fewer than 50 users

`override-small.yaml`

**Medium**

Up to 200

50 to 200 users

`override-medium.yaml`

**Large**

Over 200

200\+ users

`override-large.yaml`

Set the profile during installation.

```
cluster:
 profile: medium
```
```bash
--pi-set cluster.profile=medium
```
For detailed resource allocations per profile, see the .

### Namespace configurationDirect link to heading(namespace-configuration)

Install the platform into a dedicated namespace. Specify the namespace with whichever method you use to install.

Use `helm install ... -n <namespace> --create-namespace`.

Use `--namespace <namespace>`. The default namespace is `harness`.

| [Previous Prerequisites](../../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/prerequisites/index.md) | [Next Storage Classes](../../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/prerequisites/storage-classes.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Your cluster must provide enough capacity for the deployment scale you expect, and you set that scale through a resource profile. This topic covers the available profiles and the namespace you install into.