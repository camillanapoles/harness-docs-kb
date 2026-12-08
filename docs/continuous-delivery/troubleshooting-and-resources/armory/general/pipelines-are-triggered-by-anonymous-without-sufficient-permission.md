---
title: "pipelines-are-triggered-by-anonymous-without-sufficient-permission"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/pipelines-are-triggered-by-anonymous-without-sufficient-permission.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

Pipelines are able to be triggered even though the user does not have sufficient permissions

### CauseDirect link to heading(cause)

The `runAsUser` option is set in the pipeline JSON, overriding the users permissions, as these credentials take precedence.

| [Previous Pipeline stuck on "Wait for Manifest to Stabilize" Task](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/pipeline-stuck-on-wait-for-manifest-to-stabilize-task.md) | [Next Pipelines as Code \(Dinghy\) starts with multipleBranchesEnabled- true even though it has been explici](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/pipelines-as-code-dinghy-starts-with-multiplebranchesenabled.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.