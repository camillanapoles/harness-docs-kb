---
title: "operator-is-throwing-error-message-about-modified-object"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/operator-is-throwing-error-message-about-modified-object.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

Administrators may be seeing an error similar to the one below in their Operator pods: `Reconciler error","controller":"spinnakerservice-controller","request":"spinnaker/spinnaker","error":"Operation cannot be fulfilled on spinnakerservices.spinnaker.armory.io \"spinnaker\": the object has been modified; please apply your changes to the latest version and try again`

### CauseDirect link to heading(cause)

This is a transient error that frequently occurs when an object is modified mid-reconcile loop. Users are only allowed to modify and commit one change before returning it back to Kubernetes and try again another time.

| [Previous Operator error when performing a Spinnaker upgrade in an air-gapped environment](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/operator-error-when-performing-a-spinnaker-upgrade-in-an-air-gapped-environment.md) | [Next Orca mishandling SpEL Expressions](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/orca-mishandling-spel-expressions.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.