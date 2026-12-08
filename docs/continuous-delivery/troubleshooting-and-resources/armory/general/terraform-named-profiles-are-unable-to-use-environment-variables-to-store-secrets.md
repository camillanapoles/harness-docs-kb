---
title: "terraform-named-profiles-are-unable-to-use-environment-variables-to-store-secrets"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/terraform-named-profiles-are-unable-to-use-environment-variables-to-store-secrets.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

Attempting to use Environmental Variables to store secrets \(e.g. `TF_VAR_`\) with Named Profiles creates an issue where the credentials cannot be processed. An error is returned that `No Valid Credentials Found` is provided as an error message

### CauseDirect link to heading(cause)

Named Profiles in Terraformer does not currently support Environment Variables

| [Previous Terraform Maximum File Size Error](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/terraform-maximum-file-size-error.md) | [Next Terraformer does not clone properly from Bitbucket](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/terraformer-does-not-clone-properly-from-bitbucket.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.