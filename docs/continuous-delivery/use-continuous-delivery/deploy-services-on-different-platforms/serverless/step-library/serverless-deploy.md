---
title: "serverless-deploy"
path: /continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless/step-library/serverless-deploy.md
depth: 5
in_degree: 3
out_degree: 6
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to set the container registry and image for the Serverless Deploy step
- What the step log looks like
* * *

## Before you beginDirect link to heading(before-you-begin)
- A [Serverless service](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless/serverless-services.md) with a manifest and artifact.
- A [Serverless infrastructure definition](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless/serverless-infrastructure.md) with an AWS connector, region, and stage.
- A containerized step group. Go to to set one up.
- A Harness Docker Registry connector for the image. Go to [Common settings for all steps](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless/step-library/containerized-step-settings.md) for details.
* * *

## Configure the stepDirect link to heading(configure-the-step)

To set up the Serverless Deploy step:
1. Open the Serverless Deploy step.
2. In **Container Registry**, add a Harness Docker Registry connector to connect to Docker Hub.
3. In **Image**, enter the path, image, and tag for the image you want to run in this step. For example: [`harness/serverless-plugin:nodejs20.x-3.39.0-1.0.0-beta-linux-amd64`](https://hub.docker.com/r/harness/serverless-plugin/tags).

For the remaining settings, go to [Common settings for all steps](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless/step-library/containerized-step-settings.md).
* * *

## Example logDirect link to heading(example-log)

Example: Log from the Serverless Deploy step
* * *

## Next stepsDirect link to heading(next-steps)
- Go to to run the pipeline and review the results.
- Go to [Serverless Rollback step](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless/step-library/serverless-rollback.md) to configure rollback.

| [Previous Serverless Package](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless/step-library/serverless-package.md) | [Next Serverless Rollback](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless/step-library/serverless-rollback.md) |

Last updated 20 hours ago

Was this helpful?
```bash
Framework Core: 3.30.1
Plugin: 6.2.3
SDK: 4.3.2

Setting up AWS config credentials..

✔ Profile "default" has been configured
Config Credential command executed successfully..
Serverless Deployment Starting..

serverless deploy --stage stage1 --region us-east-1

Deploying newcheckstrynew to stage stage1 (us-east-1)

✔ Service deployed to stack newcheckstrynew-stage1 (104s)

endpoints:
 GET - https://<API_ID>.execute-api.us-east-1.amazonaws.com/time
 GET - https://<API_ID>.execute-api.us-east-1.amazonaws.com/time1
functions:
 currentTime54: newcheckstrynew-stage1-currentTime54
 currentTime55: newcheckstrynew-stage1-currentTime55
Serverless Deployment succeeded
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The Serverless Deploy step runs the Serverless [deploy command](https://www.serverless.com/framework/docs/providers/aws/cli-reference/deploy).

Harness takes the Serverless stage and AWS region from the infrastructure definition in the **Environment** section of the pipeline stage.

You can use the latest Harness image that supports [multiple runtimes](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless/serverless-step-images.md). You can also use another image that is hosted in your own Docker registry.