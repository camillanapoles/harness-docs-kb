---
title: "enable-armory-agent-for-kubernetes-spinnaker-or-armory-discovery"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/enable-armory-agent-for-kubernetes-spinnaker-or-armory-discovery.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IntroductionDirect link to heading(introduction)

Unlike in a standard Spinnaker install without Armory Agent, customers who have installed Armory Agent for Kubernetes in their environment will find that the Agent discovers ***all the objects in the target cluster that the Kubernetes account has access to***. This default behavior may create default applications in Spinnaker for every deployment on the cluster, ***even if these deployments were not deployed using Spinnaker***. Spinnaker admins can restrict the scope of the discovery engine by ensuring that Armory Agent and Spinnaker only discover the objects that Spinnaker deploys.

### PrerequisitesDirect link to heading(prerequisites)

Armory Enterprise Spinnaker with Armory Agent for Kubernetes enabled

### InstructionsDirect link to heading(instructions)

When a Kubernetes object is created through Spinnaker, the Spinnaker annotations get added to them as mentioned under [https://spinnaker.io/docs/reference/providers/kubernetes-v2/\#reserved-annotations](https://spinnaker.io/docs/reference/providers/kubernetes-v2/#reserved-annotations). The below example configuration should be defined in the Agent Plugin values to restrict the Armory Agent to discover only those objects deployed through Spinnaker:

```
    kubesvc:
     cluster: kubernetes
     cache:
      operationWaitMs: 60000
     runtime:
      defaults:
       onlySpinnakerManaged: true
```
Admins looking for a similar function for individually defined Clouddriver accounts may refer to [https://docs.armory.io/armory-enterprise/armory-admin/kubernetes-account-add/\#add-the-kubeconfig-and-cloud-provider-to-spinnaker](https://docs.armory.io/continuous-deployment/armory-admin/kubernetes-account-add/#add-the-kubeconfig-and-cloud-provider-to-spinnaker) and set `onlySpinnakerManaged: true` on the specific Kubernetes accounts in Spinnaker.

| [Previous Emoji in REDIS Database error when Migrating from REDIS to MySQL](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/emoji-in-redis-database-error-when-migrating-from-redis-to-mysql.md) | [Next Enable AWS CloudFormation](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/enable-aws-cloudformation.md) |

Last updated 4 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.