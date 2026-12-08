---
title: "infrastructure-tab-not-showing-correct-deployment-details"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/infrastructure-tab-not-showing-correct-deployment-details.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

In a Spinnaker Application, multiple pipelines have been defined and successfully deployed. In this example, there are two deployments, \(e.g, **svc-deployment-one** and **svc-deployment-two**\)\*\* \*\*in the EKS cluster via Spinnaker.But under the **"Infrastructure" deployment tab** in the same Application, only **svc-deployment-one** can be seen. The deployment **svc-deployment-two** does not show up in the tab. **svc-deployment-two** deployment was created in a separate Application from the original deployment.

### CauseDirect link to heading(cause)

Resource relationships \(for example between applications and clusters\) are managed using **Kubernetes Annotations**, and Spinnaker manages these using its [**Moniker library**](https://github.com/spinnaker/moniker)**;** a Frigga replacement aimed at making naming strategies within Spinnaker more flexible. Under the Moniker settings, it specifies the resource associated with a particular application or cluster, as explained in the Spinnaker doc: [https://spinnaker.io/reference/providers/kubernetes-v2/\#moniker](https://spinnaker.io/reference/providers/kubernetes-v2/#moniker)

| [Previous Infinite UI Loop "Save Changes" stuck attempting to Save a JSON Canary Config in the Spinnaker UI](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/infinite-ui-loop-save-changes-config-in-the-spinnaker-ui.md) | [Next Ingesting AWS CloudFormation Templates Larger than 51200 Bytes as an Artifact](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/ingesting-aws-cloudformation-templates-larger-than-51200-bytes-as-an-artifact.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.