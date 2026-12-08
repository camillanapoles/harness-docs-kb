---
title: "serverless-package"
path: /continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless/step-library/serverless-package.md
depth: 5
in_degree: 3
out_degree: 6
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to set the container registry and image for the Serverless Package step
- What the step log looks like
* * *

## Before you beginDirect link to heading(before-you-begin)
- A [Serverless service](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless/serverless-services.md) with a manifest and artifact.
- A [Serverless infrastructure definition](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless/serverless-infrastructure.md) with an AWS connector, region, and stage.
- A containerized step group. Go to to set one up.
- A Harness Docker Registry connector for the image. Go to [Common settings for all steps](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless/step-library/containerized-step-settings.md) for details.
* * *

## Configure the stepDirect link to heading(configure-the-step)

To set up the Serverless Package step:
1. Open the Serverless Package step.
2. In **Container Registry**, add a Harness Docker Registry connector to connect to Docker Hub.
3. In **Image**, enter the path, image, and tag for the image you want to run in this step. For example: [`harness/serverless-plugin:nodejs20.x-3.39.0-1.0.0-beta-linux-amd64`](https://hub.docker.com/r/harness/serverless-plugin/tags).

For the remaining settings, go to [Common settings for all steps](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless/step-library/containerized-step-settings.md).
* * *

## Example logDirect link to heading(example-log)

Example: Log from the Serverless Package step
* * *

## Next stepsDirect link to heading(next-steps)
- Go to [Serverless Deploy step](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless/step-library/serverless-deploy.md) to deploy the packaged application.

| [Previous Serverless Prepare Rollback](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless/step-library/serverless-prepare-rollback.md) | [Next Serverless Deploy](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless/step-library/serverless-deploy.md) |

Last updated 20 hours ago

Was this helpful?
```bash
Found package.json in directory :
/harness/iden
Doing npm install -C /harness/iden
npm WARN read-shrinkwrap This version of npm is compatible with lockfileVersion@1, but package-lock.json was generated for lockfileVersion@2. I'll try to do my best with it!
updated 1 package and audited 1 package in 8.694s
found 0 vulnerabilities

Framework Core: 3.30.1
Plugin: 6.2.3
SDK: 4.3.2

Populating manifest with artifact values
Setting up AWS config credentials..

✔ Profile "default" has been configured
Config Credential command executed successfully..
Skipping downloading artifact step as it is not needed..
Serverless Package Starting..

serverless package --stage stage1 --region us-east-1

Packaging newcheckstrynew for stage stage1 (us-east-1)

✔ Service packaged (1s)
Serverless Package Command succeeded
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The Serverless Package step runs the Serverless [package command](https://www.serverless.com/framework/docs/providers/aws/cli-reference/package).

You can use the latest Harness image that supports [multiple runtimes](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless/serverless-step-images.md). You can also use another image that is hosted in your own Docker registry.