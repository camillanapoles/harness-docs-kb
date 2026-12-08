---
title: "runjob-does-not-execute-due-to-write-permissions-in-fiat"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/runjob-does-not-execute-due-to-write-permissions-in-fiat.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

Group has been provided Read access via Fiat and is unable to execute an existing pipeline. As an example, the below error occurs when attempting to execute `Access denied to application k8s2 - required authorization: WRITE`

### CauseDirect link to heading(cause)

`runJobManifest` does not work without write permission due to permissions and access set within OSS Spinnaker. This was previously done by design.

| [Previous Run Pipeline Stage picks up and uses Pipeline Artifacts from previous stages](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/run-pipeline-stage-picks-up-and-uses-pipeline-artifacts-from-previous-stages.md) | [Next S3 buckets for Front50, revision history](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/s3-buckets-for-front50-revision-history.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.