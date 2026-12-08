---
title: "load-balancer-service-svc-spinnaker-demo-does-not-exist"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/load-balancer-service-svc-spinnaker-demo-does-not-exist.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

Deployments fail with the error when baking the manifest and deploy to prod. `Load balancer service svc-spinnaker-demo does not exist` or something very similar. This only happens when using a HELM chart, and if you copy the HELM chart into plain text to deploy it works.

### CauseDirect link to heading(cause)

While using a HELM chart as well as Red/Black or Highlander Deployment strategy, Kubernetes has a bug where it will not see your manifest properly and thus error out. This is a known issue. [https://github.com/spinnaker/spinnaker/issues/5040\#issuecomment-663736648](https://github.com/spinnaker/spinnaker/issues/5040#issuecomment-663736648)

| [Previous Leverage Spinnaker API to Pull a List of Running Pipelines](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/leverage-spinnaker-api-to-pull-a-list-of-running-pipelines.md) | [Next Locked Pipelines Cannot be Unlocked Except by Admin Access Users When Using "Run As"](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/locked-pipelines-cannot-be-unlocked-except-by-admin-access-users-when-using-run-as.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.