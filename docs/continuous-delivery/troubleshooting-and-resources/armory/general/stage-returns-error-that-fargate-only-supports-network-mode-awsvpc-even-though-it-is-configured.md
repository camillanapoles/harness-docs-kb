---
title: "stage-returns-error-that-fargate-only-supports-network-mode-awsvpc-even-though-it-is-configured"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/stage-returns-error-that-fargate-only-supports-network-mode-awsvpc-even-though-it-is-configured.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

When using ECS containers with Fargate, the following error message may occur, even through the stage was set up to use awsvpc. `Fargate only supports network mode 'awsvpc'. (Service: AmazonECS; Status Code:400; Error Code: ClientException; Request ID: xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx)`

### CauseDirect link to heading(cause)

Both stage and the service definition for the container\(s\) need to be set up to use awsvpc

| [Previous Stacktrace Error appears on the Functions Display](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/stacktrace-error-appears-on-the-functions-display.md) | [Next Stage Times Out During Implementation, Need to Extend Stage Timeout](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/stage-times-out-during-implementation-need-to-extend-stage-timeout.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.