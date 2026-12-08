---
title: "differences-between-github-and-gitrepo-artifacts-and-choosing-the-right-artifact-type"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/differences-between-github-and-gitrepo-artifacts-and-choosing-the-right-artifact-type.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IntroductionDirect link to heading(introduction)

Some clarifications about general use cases of GitRepo, instead of GitHub/GitLab or other artifacts.

### PrerequisitesDirect link to heading(prerequisites)

A GitRepo should be available and accessible to the user

### InstructionsDirect link to heading(instructions)

In general, in cases where an artifact that must be passed through that contains multiple files, users should be looking to engage with [GitRepo artifacts](https://spinnaker.io/reference/artifacts-with-artifactsrewrite/types/git-repo/) instead of [other types](https://spinnaker.io/reference/artifacts-with-artifactsrewrite/types/overview/). For example, the GitRepo type must be used when using the Bake \(Manifest\) stage to bake a manifest using Kustomize since the Kustomize template render engine requires multiple files. Likewise, the same can be said for Terraform deployments, as there are often multiple modules and other files involved with the deployment

| [Previous Difference in the deployment phase takes and the service boot time](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/difference-in-the-deployment-phase-takes-and-the-service-boot-time.md) | [Next Dinghy cannot self-reference Pipelines created in the same Dinghyfile using PipelineID](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/dinghy-cannot-self-reference-pipelines-created-in-the-same-dinghyfile-using-pipelineid.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.