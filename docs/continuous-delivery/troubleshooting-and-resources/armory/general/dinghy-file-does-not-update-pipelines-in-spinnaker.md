---
title: "dinghy-file-does-not-update-pipelines-in-spinnaker"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/dinghy-file-does-not-update-pipelines-in-spinnaker.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

This issue is seen when the application and pipeline are created by the same `dinghyfile`, and need to be imported twice so the reference will be ingested into the process properly as upon execution, and at the time of initial evaluation, the pipeline ID was unavailable. Therefore, the `dingyfile` needs to be executed twice to see the pipeline ID.

### CauseDirect link to heading(cause)

This issue is observed as in the first commit, the auto-gen ID is present but converted into null within the trigger and thus not assigned as it doesn't exist. At the 2nd commit, the `pipelineID` function is able to locate the ID.

| [Previous Dinghy Fails to Create Pipelines in Armory 2.19.8 and Prior](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/dinghy-fails-to-create-pipelines-in-armory-2-19-8-and-prior.md) | [Next Dinghy github status is always failed when using YAML parser](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/dinghy-github-status-is-always-failed-when-using-yaml-parser.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.