---
title: "ecs-deployment-failures"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/ecs-deployment-failures.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

Users may notice failures when deploying tasks with tags to ECS deployment targets. This behavior began on 2023/05/25 and impacts all versions of CDSH. The error on the failed pipeline would look similar to the error in the image below

**Update Jun 1, 2023:** Hotfixes and versions have been released to address this issue

### CauseDirect link to heading(cause)

The failures are due to API errors with the AWS API. The issue occurs for those pipelines that have an ECS deploy stage consisting tags as shown below

The API that accepts the tags has been causing the issue.

| [Previous ECS Deployment fails when using EXTERNAL launch type Task](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/ecs-deployment-fails-when-using-external-launch-type-task.md) | [Next ECS- Supporting EphemeralStorage in Fargate](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/ecs-supporting-ephemeralstorage-in-fargate.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.