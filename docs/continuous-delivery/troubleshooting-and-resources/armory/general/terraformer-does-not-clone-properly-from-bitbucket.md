---
title: "terraformer-does-not-clone-properly-from-bitbucket"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/terraformer-does-not-clone-properly-from-bitbucket.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

Cloning files to S3 buckets using the Terraform Stage\(s\) results in unexpected behavior, such as corrupted files in S3 upon being cloned.

### CauseDirect link to heading(cause)

This is due to the previous iteration of source code regarding how files were cloned in Terraform.

| [Previous Terraform Named Profiles are Unable to use Environment Variables to Store Secrets](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/terraform-named-profiles-are-unable-to-use-environment-variables-to-store-secrets.md) | [Next Terraformer Error exec- "terraform"- executable file not found in $PATH](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/terraformer-error-exec-terraform-executable-file-not-found-in-path.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.