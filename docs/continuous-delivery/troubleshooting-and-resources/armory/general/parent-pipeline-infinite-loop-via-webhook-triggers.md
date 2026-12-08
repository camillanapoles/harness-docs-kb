---
title: "parent-pipeline-infinite-loop-via-webhook-triggers"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/parent-pipeline-infinite-loop-via-webhook-triggers.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

Administrators may encounter a scenario where a parent pipeline was triggered via Webhook, and as a result, multiple/many/infinite child pipelines are triggered, overloading the Spinnaker instance. In this scenario, Orca has SQL as a data store.

### CauseDirect link to heading(cause)

Triggering the webhook can happen accidentally and can possibly occur multiple times. As a result, administrators may need a way to programmatically stop hundreds of stuck child pipelines.

| [Previous Parameters with Kubernetes Manifest & Using SpEL](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/parameters-with-kubernetes-manifest-and-using-spel.md) | [Next Passing Rosco/Packer Information to Next Stages using SPeL](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/passing-rosco-packer-information-to-next-stages-using-spel.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.