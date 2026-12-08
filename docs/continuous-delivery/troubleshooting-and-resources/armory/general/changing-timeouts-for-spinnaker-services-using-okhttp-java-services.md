---
title: "changing-timeouts-for-spinnaker-services-using-okhttp-java-services"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/changing-timeouts-for-spinnaker-services-using-okhttp-java-services.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

Java language Spinnaker Services using the `okHTTP` library may need to adjust timeouts using the following code. This may be used, as an example, for the case where connections are unreliable. By default, most of the services are set to 60000 ms \(1 minute\)The following explains how to change the Connect Timeout, Read Timeout, and Write Timeout, but there are additional okHTTP calls that can be set via your `%service-local.yml` files.Some services that use the okHTTP library include: CloudDriverOrcaRoscoGateEchoFront50IgorFiat

### CauseDirect link to heading(cause)

N/A

| [Previous Changes to a ConfigMap not reflected in new deployment](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/changes-to-a-configmap-not-reflected-in-new-deployment.md) | [Next Clean Up Schedule for Armory Scale Agent Operations Older than a Specific Time Period](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/clean-up-schedule-for-armory-scale-agent-operations-older-than-a-specific-time-period.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.