---
title: "shell-script-introduce-massive-warning-in-spinnaker-ui-failed-to-evaluate-not-found"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/shell-script-introduce-massive-warning-in-spinnaker-ui-failed-to-evaluate-not-found.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

When running a shell script in a stage, the Spinnaker UI and logs show a massive warning message, but everything works fine. `Failed to evaluate ... not found` A screenshot is below:

### CauseDirect link to heading(cause)

End users seeing this issue may discover that it is tied to the shell scripts include the `${}` notation. For example, `${n}`. The format `${}` is the same as a Spring Expression Language \(SpEL\) expression. Orca is confused because it sees `${n}` as an expression, and there is no `n` in the context.

| [Previous Shared Configuration Repository](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/shared-configuration-repository.md) | [Next sourceAMI Must be Defined in Two Areas if a template JSON is used in AWS bakes](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/sourceami-must-be-defined-in-two-areas-if-a-template-json-is-used-in-aws-bakes.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.