---
title: "ecs-supporting-ephemeralstorage-in-fargate"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/ecs-supporting-ephemeralstorage-in-fargate.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

In some versions of Spinnaker and Armory Enterprise, [AWS Ephemeral Storage for Fargate](https://aws.amazon.com/about-aws/whats-new/2021/04/amazon-ecs-aws-fargate-configure-size-ephemeral-storage-tasks/) is not available. When a user attempts to define EphemeralStorage in ECS from an artifact definition, such as with the following definition:

```
  "ephemeralStorage": {

    "sizeInGiB": 100

  },
```
The storage of 100GB does not get assigned.

### CauseDirect link to heading(cause)

This issue is as a result of [https://github.com/spinnaker/kork/pull/862](https://github.com/spinnaker/kork/pull/862) and the related [dependency.](https://github.com/spinnaker/spinnaker/issues/6417)

| [Previous ECS Deployment Failures](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/ecs-deployment-failures.md) | [Next Editing application permissions yields an error "Cannot read property 'label' of undefined"](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/editing-application-permissions-yields-an-error-cannot-read-property-label-of-undefined.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.