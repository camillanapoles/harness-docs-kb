---
title: "overriding-terraform-available-versions-via-init-containers"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/overriding-terraform-available-versions-via-init-containers.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

The available Terraform versions in Spinnaker are updated upon new releases and patches. However, customers may wish to create an update themselves ahead of time by overriding using an `init container`. [https://kubernetes.io/docs/concepts/workloads/pods/init-containers/](https://kubernetes.io/docs/concepts/workloads/pods/init-containers/) If a customer wishes to add additional Terraform versions, they can do so with the instructions below. However, please note that these versions have not been tested with Spinnaker and have not go through integration testing, and should only be done knowing the possible risks involved with using an untested version of Terraform. By making these changes, any errors associated with untested versions of Terraform are considered out of scope until versions have proceeded through the normal release and testing process.

### CauseDirect link to heading(cause)

Terraformer expects all the Terraform versions to be in a directory locally when it starts up. Since the Terraform binaries have to exist and be accessible, typically one could use a separate script and image to put them in place in an `init container`.

| [Previous Potential outages when Vault integration is on \(w/ K8s auth method\) and updating to K8s 1.21](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/outages-when-vault-integration-is-on-k8s-auth-method.md) | [Next Packet for query is too large - MySQL \(max\_allowed\_packet\)](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/packet-for-query-is-too-large-mysql-max-allowed-packet.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.