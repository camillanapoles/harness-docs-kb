---
title: "large-fiat-headers-cause-permission-timeout-errors"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/large-fiat-headers-cause-permission-timeout-errors.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

If a header is passed to Fiat that is too big in size, it can cause errors in the logs such as below `java.lang.IllegalArgumentException: Request header is too large`

### CauseDirect link to heading(cause)

The default header size for Tomcat is only 8KB. If this limit is exceeded, Fiat will timeout and throw `400 errors` as it is unable to parse the entire header.

| [Previous Lambda Creation for AWS-Exception- No message available](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/lambda-creation-for-aws-exception-no-message-available.md) | [Next Leverage Spinnaker API to Pull a List of Running Pipelines](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/leverage-spinnaker-api-to-pull-a-list-of-running-pipelines.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.