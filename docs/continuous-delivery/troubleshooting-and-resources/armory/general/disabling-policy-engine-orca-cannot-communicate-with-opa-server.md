---
title: "disabling-policy-engine-orca-cannot-communicate-with-opa-server"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/disabling-policy-engine-orca-cannot-communicate-with-opa-server.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

When disabling and removing Policy Engine, the following error continues to occur in Orca logs. There are however, no issues with deployments or executions of pipelines 2020-11-05 07:36:17.726 ERROR 1 --- \[ handlers-15\] io.armory.spinnaker.opa.PolicyEnforcer : \[johnsmith@abc.com\] Policy Error: Unable to communicate with OPA Server \[...\]

### CauseDirect link to heading(cause)

Not all configurations were removed, and so references still exist to check for the OPA server.

| [Previous Disable diagnostic settings results in echo pod unable to start \(Armory 2.21.2\)](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/disable-diagnostic-settings-results-in-echo-pod-unable-to-start-armory-2-21-2.md) | [Next Disabling TLS 1.1 in Spinnaker and Specifying the Protocols to be used](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/disabling-tls-1-1-in-spinnaker-and-specifying-the-protocols-to-be-used.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.