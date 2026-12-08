---
title: "deployments-on-pcf-fail-with-invalid-size-for-application-memory"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/deployments-on-pcf-fail-with-invalid-size-for-application-memory.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

When an organization tries to deploy an application with a manifest.yaml on Pivotal Cloud Foundry, the deployment fails with Invalid size for application memory = ‘\#GB'

### CauseDirect link to heading(cause)

This is.a known bug with PCF where the manifest file will not recognize the identifiers used for memory. Original Documentation: [https://docs.cloudfoundry.org/devguide/deploy-apps/manifest-attributes.html\#memory](https://docs.cloudfoundry.org/devguide/deploy-apps/manifest-attributes.md#memory)

| [Previous Deployments Exceeding Progress Deadline](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/deployments-exceeding-progress-deadline.md) | [Next Determine or Check the Environment's Spinnaker Version](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/determine-or-check-the-environments-spinnaker-version.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.