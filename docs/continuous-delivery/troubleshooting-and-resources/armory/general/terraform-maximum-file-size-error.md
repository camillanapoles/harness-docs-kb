---
title: "terraform-maximum-file-size-error"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/terraform-maximum-file-size-error.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

If an organization uses Terraform to a very large degree, it's possible to run into a bug where Terraform can actually reach a limit per file where it will no longer read instructions The error can be a red herring for an invalid character issue. Due to caching, it’s actually quite likely that trying to run this TF file locally may actually work, but when trying to run it on any cloud services or pulling it as an artifact from Git will fail. Users may have tried to run `od` on the file to inspect it for strange characters at which point users will see errors on a specific line at the end of the file that doesn’t seem to go away even if manually changed.

### CauseDirect link to heading(cause)

Terraform has limits on sizes of files of **32KB or larger** will not be read correctly. This error is very new and it is unsure if it's a built in limitation that can be 'fixed' or if it's a hardcoded problem that will need better workarounds. More investigation is underway.

| [Previous Terraform 'Invalid character' Error](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/terraform-invalid-character-error.md) | [Next Terraform Named Profiles are Unable to use Environment Variables to Store Secrets](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/terraform-named-profiles-are-unable-to-use-environment-variables-to-store-secrets.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.