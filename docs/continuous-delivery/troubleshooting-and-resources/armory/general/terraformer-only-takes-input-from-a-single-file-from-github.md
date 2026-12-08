---
title: "terraformer-only-takes-input-from-a-single-file-from-github"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/terraformer-only-takes-input-from-a-single-file-from-github.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

To compile Terraform code using Terraformer, it is usually necessary to pull in multiple files together as a part of the compilation. However, when executing the Plan or Apply stage Terraformer is only executing on a single file and is not looking at the repo as a whole.

### CauseDirect link to heading(cause)

The Artifact that was set up was done using GitHub instead of using the GitRepo selection. The environment will need to be configured with GitRepo settings before continuing.[Artifact Configuration for GitRepo in Operator](https://docs.armory.io/docs/installation/operator-reference/artifact/#gitrepo)[Artifact Configuration for GitRepo in Halyard](https://spinnaker.io/reference/artifacts-with-artifactsrewrite/types/git-repo/)

| [Previous Terraformer Named Profiles with GCP](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/terraformer-named-profiles-with-gcp.md) | [Next Terraformer Stages Stop Running Jobs with a 'timeout' error \(Logging Enabled\)](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/terraformer-stages-stop-running-jobs-with-a-timeout-error-logging-enabled.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.