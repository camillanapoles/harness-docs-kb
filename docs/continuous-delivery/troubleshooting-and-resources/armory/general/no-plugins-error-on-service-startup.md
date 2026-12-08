---
title: "no-plugins-error-on-service-startup"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/no-plugins-error-on-service-startup.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

When starting a service with plugins, the following error appears:

```
org.pf4j.util.FileUtils     : Expanded plugin zip 'armory-observability-plugin-v1.2.0.zip' in 'armory-observability-plugin-v1.2.0'
org.pf4j.AbstractPluginManager   : No plugins
```
### CauseDirect link to heading(cause)

Service starts with a different User ID vs Spinnaker User ID and is unable to run certain commands \(eg. unzipping the plugin folder\).

| [Previous No ingress is supported when using API version "networking.k8s.io/v1"](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/no-ingress-is-supported-when-using-api-version-networking-k8s-io-v1.md) | [Next nodeSelector/toleration settings do not get propagated while using Operator](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/nodeselector-toleration-settings-do-not-get-propagated-while-using-operator.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.