---
title: "terraform-invalid-character-error"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/terraform-invalid-character-error.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

When executing a Terraform Pipeline, the following error can occur upon execution. This error can be found in the Deck UI when investigating the failure, in the `Source` portion of the `Execution Details` Example error: Error: Invalid character on ses.tf line 57, in resource "aws\_iam\_role\_policy\_attachment" "eks\_workers\_send\_email": 57: role = data.terraform\_remote\_state.eks.outputs.eks\_cluster.worker\_iam\_role.name This character is not used within the language.

Error: Missing newline after argument on ses.tf line 57, in resource "aws\_iam\_role\_policy\_attachment" "eks\_workers\_send\_email": 57: role = data.terraform\_remote\_state.eks.outputs.eks\_cluster.worker\_iam\_role.name An argument definition must end with a newline.

### CauseDirect link to heading(cause)

2 potential causes:
- This can be due to a `string limit error` \(e.g. it tries to load it from `http`, store in a string, write to file, and hits a limit, for example, a character limit\)
- Bug where multiple references to one resource are not working correctly

**Note:** Issue is being investigated by our Engineering team. If you are also encountering the same issue, please open a ticket so that we can associate it with the same open investigation.

| [Previous Terraform Deployment Using Armory Spinnaker](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/terraform-deployment-using-armory-spinnaker.md) | [Next Terraform Maximum File Size Error](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/terraform-maximum-file-size-error.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.