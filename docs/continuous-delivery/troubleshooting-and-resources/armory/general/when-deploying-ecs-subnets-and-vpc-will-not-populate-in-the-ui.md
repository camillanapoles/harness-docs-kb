---
title: "when-deploying-ecs-subnets-and-vpc-will-not-populate-in-the-ui"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/when-deploying-ecs-subnets-and-vpc-will-not-populate-in-the-ui.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

An organization using ECS as a deployment target may run into an issue where, when creating a deployment, the Subnets and Load Balancers defined will not populate in the drop-down menus of Spinnaker.

### CauseDirect link to heading(cause)

There is a known issue with ECS populating Subnet and Load Balancer information upon the creation of a deployment. This issue is due to a bug. Armory is looking into this issue and will update this article and release notes when a fix is completed.

| [Previous When and why to enable the High Availability \(HA\) mode](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/when-and-why-to-enable-the-high-availability-ha-mode.md) | [Next Where Does Spinnaker Begin and Jenkins End](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/where-does-spinnaker-begin-and-jenkins-end.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.