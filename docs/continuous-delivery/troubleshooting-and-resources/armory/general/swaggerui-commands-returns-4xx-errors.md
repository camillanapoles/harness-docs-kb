---
title: "swaggerui-commands-returns-4xx-errors"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/swaggerui-commands-returns-4xx-errors.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

Users may be able to authenticate and reach the Spinnaker SwaggerUI on gate, but are unable to execute most commands. Commands return a 403/404/405 error and are unable to be successful

### CauseDirect link to heading(cause)

The access to Swagger may have been authenticated, but the command executed was not executed as a secure command, and is not passing the session through.

| [Previous Suggestions to Review before Performing Spinnaker Updates and Upgrades](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/suggestions-to-review-before-performing-spinnaker-updates-and-upgrades.md) | [Next System recommendations for Kubernetes Deployments](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/system-recommendations-for-kubernetes-deployments.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.