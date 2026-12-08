---
title: "spinnaker-pipelines-not-displaying-in-infrastructure-tab"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/spinnaker-pipelines-not-displaying-in-infrastructure-tab.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

An organization may notice a behavior where spinnaker pipelines created under common application names do not display in the Infrastructure tab, despite the pipeline deploying correctly.

### CauseDirect link to heading(cause)

Resources in Spinnaker applications are grouped based on the `managedBy` and `app` annotations in the ***deployment manifest***. Resources may not be categorized correctly in Spinnaker if they are not correctly annotated in their deployment manifest.

| [Previous Spinnaker only supports unique account names across both AWS and ECS](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/spinnaker-only-supports-unique-account-names-across-both-aws-and-ecs.md) | [Next Spinnaker supports KUSTOMIZE up to v3.8.5 as the Render Engine in Bake \(Manifest\) Configuration, but](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/spinnaker-supports-kustomize-up-to-v385.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.