---
title: "github-dinghyfiles-referring-to-mixed-case-applications-fail"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/github-dinghyfiles-referring-to-mixed-case-applications-fail.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

If an application is manually created in Spinnaker with a case-sensitive name \(e.g. thisTestPipeline\), users will encounter a `404 error` with regards to executing the pipeline when referring to the case-sensitive application name. The pipeline refers to the case sensitive name properly \(e.g. `thisTestPipeline`\) in the JSONThe dinghyfile is stored in a GitHub repository.

### CauseDirect link to heading(cause)

GitHub references to the application end up being converted into lower case. As an example, if you attempt to execute a `dinghyfile` and attempt to create the application from the pipeline execution, users will see that `thisTestPipeline` will be converted to `thistestpipeline` when looking at the application within Spinnaker

| [Previous GitHub Changed \(default\) Base Branch from "master" to "main"](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/github-changed-default-base-branch-from-master-to-main.md) | [Next GitHub issues with Certificates triggered Failure to be able to execute pipelines, due to Plugins \(m](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/github-issues-with-certificates-triggered-pipeline-exec-failure.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.