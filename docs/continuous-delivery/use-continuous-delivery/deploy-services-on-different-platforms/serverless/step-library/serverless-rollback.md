---
title: "serverless-rollback"
path: /continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless/step-library/serverless-rollback.md
depth: 5
in_degree: 6
out_degree: 8
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to set the container registry and image for the Serverless Rollback step
- Which earlier step the rollback depends on
* * *

## Before you beginDirect link to heading(before-you-begin)
- A [Serverless service](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless/serverless-services.md) with a manifest and artifact.
- A [Serverless infrastructure definition](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless/serverless-infrastructure.md) with an AWS connector, region, and stage.
- A containerized step group. Go to to set one up.
- A Harness Docker Registry connector for the image. Go to [Common settings for all steps](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless/step-library/containerized-step-settings.md) for details.
- A [Serverless Prepare Rollback step](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless/step-library/serverless-prepare-rollback.md) in the execution. The Rollback step reads the state that it stores.
* * *

## Configure the stepDirect link to heading(configure-the-step)

To set up the Serverless Rollback step:
1. Open the Serverless Rollback step.
2. In **Container Registry**, add a Harness Docker Registry connector to connect to Docker Hub.
3. In **Image**, enter the path, image, and tag for the image you want to run in this step. For example: [`harness/serverless-plugin:nodejs20.x-3.39.0-1.0.0-beta-linux-amd64`](https://hub.docker.com/r/harness/serverless-plugin/tags).

For the remaining settings, go to [Common settings for all steps](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless/step-library/containerized-step-settings.md).
* * *

## Next stepsDirect link to heading(next-steps)
- Go to [Serverless Lambda Rollback step](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless/step-library/serverless-lambda-rollback.md) to see how Harness selects the deployment to roll back to.

| [Previous Serverless Deploy](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless/step-library/serverless-deploy.md) | [Next Serverless Lambda Deploy](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless/step-library/serverless-lambda-deploy.md) |

Last updated 20 hours ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The Serverless Rollback step reads the CloudFormation stack name and state that the Serverless Prepare Rollback step creates. It rolls back the deploy if a rollback is needed.

To show the Serverless Rollback step, toggle the **Execution**/**Rollback** setting in **Execution**.

You can use the latest Harness image that supports [multiple runtimes](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless/serverless-step-images.md). You can also use another image that is hosted in your own Docker registry.