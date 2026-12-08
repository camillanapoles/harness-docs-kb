---
title: "users-are-unable-to-unlock-a-spinnaker-pipeline-through-the-console-unlock-via-ui-unchecked"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/users-are-unable-to-unlock-a-spinnaker-pipeline-through-the-console-unlock-via-ui-unchecked.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

Customers may find that the options to unlock a stage may no longer be visible in the UI after locking a stage. This issue may be because when locking a pipeline, a user chose to uncheck the `Unlock via UI` option

### CauseDirect link to heading(cause)

As outlined, the only way to now unlock the pipeline is via the Spinnaker API. Customers will then need to send a command via the API to Spinnaker to unlock the pipeline.

| [Previous Username read error when executing Terraform stages with BitBucket hosted artifacts](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/username-read-error-when-executing-terraform-stages-with-bitbucket-hosted-artifacts.md) | [Next Using external artifacts as pipeline parameters](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/using-external-artifacts-as-pipeline-parameters.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.