---
title: "provide-logs-from-pods-to-armory-support-for-troubleshooting-purposes"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/provide-logs-from-pods-to-armory-support-for-troubleshooting-purposes.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IntroductionDirect link to heading(introduction)

In the event that the customer's environment is Airgapped, or unable to [send logs to be monitored by Armory](https://kb.armory.io/s/article/Confirming-Environment-Logs-and-Environment-Debugging-ID-with-Armory-Support), users will need to extract the logs from the pods and provide them as attachments when opening tickets

### PrerequisitesDirect link to heading(prerequisites)

Access to the pods via kubectl

### InstructionsDirect link to heading(instructions)

It is possible to provide a snippet of the logs by accessing the pod and then copying and pasting the relevant sections `kubectl logs -n %namespace %podname -f` If instead, a set of complete logs is required from the pod, the logs can also be extracted by using the following command `kubectl logs -n %namespace %podname > %servicename.log`

| [Previous Prometheus Canary Integration](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/prometheus-canary-integration.md) | [Next Pull Request Validation Error - File not Found \(Module\)](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/pull-request-validation-error-file-not-found-module.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.