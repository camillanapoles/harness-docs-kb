---
title: "while-using-armory-arm-cli-cannot-refer-to-pipelineid"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/while-using-armory-arm-cli-cannot-refer-to-pipelineid.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

While using Armory ARM-CLI \(`arm dinghy render`\) to perform an evaluation of the DinghyFile offline, if the DinghyFile contains a `pipelineId` function, it produces the following error: level=error msg=Failed to execute buffer ... level=error msg=Parsing dinghyfile failed .... error calling pipelineID: runtime error: invalid memory address or nil pointer dereference

### CauseDirect link to heading(cause)

`pipelineID` lookup was not implemented before ARM-CLI 1.6.0

| [Previous Where Does Spinnaker Begin and Jenkins End](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/where-does-spinnaker-begin-and-jenkins-end.md) | [Next Working with Dinghy Templates](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/working-with-dinghy-templates.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.