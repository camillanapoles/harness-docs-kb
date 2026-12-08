---
title: "external-accounts-plugin-will-not-recover-after-a-failure"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/external-accounts-plugin-will-not-recover-after-a-failure.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

An organization using the EAP \(External Accounts Plugin\) may find when running the Plugin in a Sidecar Cloning Git, When the external account plugin is configured to run as a sidecar cloning git, if it fails at any point then the pod becomes unrecoverable. Kubernetes restarts the EAP container, but this container is unable to clone into the existing repository directory that's shared between EAP and Clouddriver as it is not empty.

### CauseDirect link to heading(cause)

The EAP \(External Accounts Plugin\) is under development and is a feature which currently under development. This failover feature is being tracked and requires an engineering/coding fix.

| [Previous Exposing Spinnaker](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/exposing-spinnaker.md) | [Next Facing 400 Error while Saving Canary Configuration](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/facing-400-error-while-saving-canary-configuration.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.