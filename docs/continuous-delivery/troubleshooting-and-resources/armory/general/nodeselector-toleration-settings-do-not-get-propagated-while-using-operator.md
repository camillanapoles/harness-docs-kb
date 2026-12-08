---
title: "nodeselector-toleration-settings-do-not-get-propagated-while-using-operator"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/nodeselector-toleration-settings-do-not-get-propagated-while-using-operator.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

Customers may find that that in a single-manifest deployment of Armory while utilizing Operator, when attempting to move the Armory pods to specific nodes with nodeSelectors and tolerations, the settings do not get propagated to the Deployment or Pods. The configuration is added for nodeSelector/toleration under `spec.spinnakerConfig.service-settings`, however the change is not reflected in the Deployment or Pods.

### CauseDirect link to heading(cause)

This may be due to a prior bug in the [Spinnaker documentation](https://spinnaker.io/docs/reference/halyard/custom/#nodeselectors) \(which specifies nodeSelector**s**, not nodeSelector\). The Spinnaker docs had a typo due to which `nodeSelector` did not propagate. `nodeSelector:` is the field that was supported by Kubernetes.

| [Previous No plugins error on service startup](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/no-plugins-error-on-service-startup.md) | [Next NoUniqueBeanDefinitionException error with Armory Cloud enabled](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/nouniquebeandefinitionexception-error-with-armory-cloud-enabled.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.