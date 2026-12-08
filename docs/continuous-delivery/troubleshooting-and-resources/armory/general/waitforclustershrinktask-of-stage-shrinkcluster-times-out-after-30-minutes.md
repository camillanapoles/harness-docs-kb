---
title: "waitforclustershrinktask-of-stage-shrinkcluster-times-out-after-30-minutes"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/waitforclustershrinktask-of-stage-shrinkcluster-times-out-after-30-minutes.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

An environment may experience pipeline fails at a deploy stage with the following error message: `WaitForClusterShrinkTask of stage shrinkCluster timed out after 30 minutes 5 seconds. pausedDuration: 0 seconds, elapsedTime: 30 minutes 5 seconds, timeoutValue: 30 minutes` Upon checking Clouddriver logs, the following error can be identified: `021-05-03 11:05:16.863 ERROR 1 --- [0.0-7002-exec-4] n.s.f.s.FiatAccessDeniedExceptionHandler : Encountered exception while processing request GET:/......`

### CauseDirect link to heading(cause)

This issue can be traced back to timeout configurations. For example, in this instance the timeouts for Clouddriver had been set at 30 minutes.

| [Previous Vulnerability Management Policy](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/vulnerability-management-policy.md) | [Next What Spinnaker Services can be Affected Apply OPA Policy](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/what-spinnaker-services-can-be-affected-apply-opa-policy.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.