---
title: "serverless-prepare-rollback"
path: /continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless/step-library/serverless-prepare-rollback.md
depth: 5
in_degree: 4
out_degree: 7
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to set the container registry and image for the Serverless Prepare Rollback step
- How the stored state is used for rollback
* * *

## Before you beginDirect link to heading(before-you-begin)
- A [Serverless service](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless/serverless-services.md) with a manifest and artifact.
- A [Serverless infrastructure definition](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless/serverless-infrastructure.md) with an AWS connector, region, and stage.
- A containerized step group. Go to to set one up.
- A Harness Docker Registry connector for the image. Go to [Common settings for all steps](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless/step-library/containerized-step-settings.md) for details.
* * *

## Configure the stepDirect link to heading(configure-the-step)

To set up the Serverless Prepare Rollback step:
1. Open the Serverless Prepare Rollback step.
2. In **Container Registry**, add a Harness Docker Registry connector to connect to Docker Hub.
3. In **Image**, enter the path, image, and tag for the image you want to run in this step. For example: [`harness/serverless-plugin:nodejs20.x-3.39.0-1.0.0-beta-linux-amd64`](https://hub.docker.com/r/harness/serverless-plugin/tags).

For the remaining settings, go to [Common settings for all steps](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless/step-library/containerized-step-settings.md).
* * *

## Next stepsDirect link to heading(next-steps)
- Go to [Serverless Package step](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless/step-library/serverless-package.md) to package the application.
- Go to [Serverless Rollback step](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless/step-library/serverless-rollback.md) to see how Harness uses the stored state.

| [Previous Download Manifests](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless/step-library/download-manifests.md) | [Next Serverless Package](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless/step-library/serverless-package.md) |

Last updated 20 hours ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The Serverless Prepare Rollback step describes the CloudFormation stack and gets its current state. Harness stores this information and passes it to the Serverless Rollback step, which uses it if a rollback is needed.

Harness recommends that you use the latest Harness image that supports [multiple runtimes](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless/serverless-step-images.md). You can also use another image that is hosted in your own Docker registry.