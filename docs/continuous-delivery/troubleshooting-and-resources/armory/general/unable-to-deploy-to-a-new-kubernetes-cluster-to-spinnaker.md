---
title: "unable-to-deploy-to-a-new-kubernetes-cluster-to-spinnaker"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/unable-to-deploy-to-a-new-kubernetes-cluster-to-spinnaker.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

Customers may see a variety of errors when attempting to add a new Kubernetes Cluster into Spinnaker. Exception \( Monitor Deploy \) Failed to read \[configMap\] from IDM-staging: error: You must be logged in to the server \(Unauthorized\) The cluster appears in the Spinnaker Console UI, but users cannot deploy to the cluster because of various errors.

### CauseDirect link to heading(cause)

The reason for the situation and errors are likely to fall into one of the following situations:
- kubeconfig file configuration \* The token in the kubeconfig file does not match the token in the secrets\* How does the role or cluster role configuration look like\* How does the role/cluster role binding configuration look like\* The path to the kubeconfig file in the SpinnakerService configuration \* Spinnakerservice configuration typos/formatting

| [Previous Unable to deploy Spinnaker after changing Operator and Halyard versions](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/unable-to-deploy-spinnaker-after-changing-operator-and-halyard-versions.md) | [Next Unable to evaluate SpEL variables in an email notification](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/unable-to-evaluate-spel-variables-in-an-email-notification.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.