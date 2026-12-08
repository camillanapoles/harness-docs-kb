---
title: "armory-agent-deploy-stage-issues-404-not-found-unknown-kind-apiservice-in-apiservice"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/armory-agent-deploy-stage-issues-404-not-found-unknown-kind-apiservice-in-apiservice.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

In a deployment, the following 404 error is seen pertaining to the Armory Agent and failed deployment stage: `level=error msg="error for operation ......, return 404 (Not Found): unknown kind ApiService in group apiregistration.k8s.io for account spinnaker" func="armory/kubesvc/pkg/ops.(*OpsEnv).perform" file="/workspace/pkg/ops/ops.go:145" error=""`

### CauseDirect link to heading(cause)

Agent is not able to get/delete/deploy SpinnakerService.spinnaker.armory.io if the target Kubernetes cluster also has OSS SpinnakerService.spinnaker.io defined. This is due to the logic used to prevent Deployment.apps and Deployment.extensions from populating the Spinnaker cache with duplicate information. \(Both APIs manage the same resources\).

| [Previous Applying Custom Sizes to Services](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/applying-custom-sizes-to-services.md) | [Next Armory Agent - Error msg= "agent is unreachable" when Connecting to External Accounts in Infrastruct](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/armory-agent-error-msg-agent-is-unreachable.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.