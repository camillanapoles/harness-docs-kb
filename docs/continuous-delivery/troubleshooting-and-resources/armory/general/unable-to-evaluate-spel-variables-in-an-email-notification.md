---
title: "unable-to-evaluate-spel-variables-in-an-email-notification"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/unable-to-evaluate-spel-variables-in-an-email-notification.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

When configuring an email notification to be sent from a pipeline's stage, users can be referring to a variable from the execution context in the textbox for the email's body. The received email does not evaluate the variable, and instead displays the literal string of the SpEL expression.

### CauseDirect link to heading(cause)

The textbox in the email notification window does **not** evaluate variables by design.

| [Previous Unable to Deploy to a New Kubernetes Cluster to Spinnaker](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/unable-to-deploy-to-a-new-kubernetes-cluster-to-spinnaker.md) | [Next Users unable to execute or create pipelines due to large headers on API calls to Orca, front50](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/unable-to-execute-or-create-pipelines-large-headers-on-api-calls.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.