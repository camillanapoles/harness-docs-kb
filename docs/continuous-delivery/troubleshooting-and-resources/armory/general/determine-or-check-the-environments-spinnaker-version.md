---
title: "determine-or-check-the-environments-spinnaker-version"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/determine-or-check-the-environments-spinnaker-version.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

How to find out the version of Spinnaker that the environment is running at? Answer: Besides checking the deployment configuration in Halyard or Operator, it is also possible to just check from either Gate, or the Spinnaker console. When running on AWS go to the Gate endpoint, \(e.g. `https://spinnaker.armory.io`\) and head to the `/armory/versions` subdirectory \(e.g. `https://spinnaker.armory.io/armory/versions`\) It can also be determined via the Spinnaker environment console. Navigate to your Deck endpoint, and it can be verified by clicking on the upper right corner `Help` icon and then viewing the version shown, as per the example below:

| [Previous Deployments on PCF fail with invalid size for application memory.](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/deployments-on-pcf-fail-with-invalid-size-for-application-memory.md) | [Next Difference in the deployment phase takes and the service boot time](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/difference-in-the-deployment-phase-takes-and-the-service-boot-time.md) |

Last updated 1 month ago

Was this helpful?