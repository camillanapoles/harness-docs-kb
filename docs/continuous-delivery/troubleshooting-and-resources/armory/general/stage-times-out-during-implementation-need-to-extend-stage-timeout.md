---
title: "stage-times-out-during-implementation-need-to-extend-stage-timeout"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/stage-times-out-during-implementation-need-to-extend-stage-timeout.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

When implementing a stage, the stage will timeout due to the length of the process. This can happen often with items such as the Bake Stage and Orca, or Terraformer

### CauseDirect link to heading(cause)

Default timeout is set, and is not long enough to allow for the processes being implemented by the stage to complete. As a result, the stage ends prematurely

| [Previous Stage Returns Error that Fargate Only Supports Network Mode awsvpc Even Though it is Configured](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/stage-returns-error-that-fargate-only-supports-network-mode-awsvpc-even-though-it-is-configured.md) | [Next Storing application secrets in vault for use in Spinnaker pipeline.](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/storing-application-secrets-in-vault-for-use-in-spinnaker-pipeline.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.