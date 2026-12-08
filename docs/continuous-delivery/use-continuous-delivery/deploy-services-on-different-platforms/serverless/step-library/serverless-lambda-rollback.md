---
title: "serverless-lambda-rollback"
path: /continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless/step-library/serverless-lambda-rollback.md
depth: 5
in_degree: 5
out_degree: 4
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How Harness picks the timestamp to roll back to
- What the rollback logs show
* * *

## Before you beginDirect link to heading(before-you-begin)
- A [Serverless Lambda Deploy step](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless/step-library/serverless-lambda-deploy.md) in the pipeline execution.
* * *

## Rollback timestampsDirect link to heading(rollback-timestamps)

In a Serverless CLI rollback \(`serverless rollback --timestamp timestamp`\), you must find and enter the timestamp of the last good deploy yourself. This is hard because you need to know which timestamp to use. When many developers deploy, you might roll back to the wrong version.

Harness avoids this issue. It finds the last good deploy by its timestamp. If a rollback occurs, Harness rolls back to that deploy.

The deploy logs show the timestamps:

```
Serverless: Listing deployments:
Serverless: -------------
Serverless: Timestamp: 1653065606430
Serverless: Datetime: 2022-05-20T16:53:26.430Z
Serverless: Files:
Serverless: - compiled-cloudformation-template.json
Serverless: - myfunction.zip
Serverless: -------------
Serverless: Timestamp: 1653344285842
Serverless: Datetime: 2022-05-23T22:18:05.842Z
Serverless: Files:
Serverless: - artifactFile
Serverless: - compiled-cloudformation-template.json
Serverless: -------------
Serverless: Timestamp: 1653415240343
Serverless: Datetime: 2022-05-24T18:00:40.343Z
Serverless: Files:
Serverless: - artifactFile
Serverless: - compiled-cloudformation-template.json
```
If the code has not changed, Serverless does not deploy anything new. The logs show `Serverless: Service files not changed. Skipping deployment...`.

This works like a Serverless CLI rollback. The difference is that Harness runs it for you and always uses the timestamp of the last good deploy.
* * *

## Example rollback logDirect link to heading(example-rollback-log)

During a Harness rollback, the logs show the timestamp that Harness rolls back to \(`rollback --timestamp 1653415240343 --region us-east-1 --stage dev`\):
* * *

## Next stepsDirect link to heading(next-steps)
- Go to [Serverless Rollback step](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless/step-library/serverless-rollback.md) for the containerized rollback step.
- Go to [Serverless deployment](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless/serverless-deployment.md) to review the full flow.

| [Previous Serverless Lambda Deploy](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless/step-library/serverless-lambda-deploy.md) | [Next Serverless Lambda Deployment FAQs](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless/serverless-deployment-faqs.md) |

Last updated 20 hours ago

Was this helpful?
```bash
Rollback..

Serverless Rollback Starting..
serverless rollback --timestamp 1653415240343 --region us-east-1 --stage dev
Serverless: Deprecation warning: Support for Node.js versions below v12 will be dropped with next major release. Please upgrade at https://nodejs.org/en/
      More Info: https://www.serverless.com/framework/docs/deprecations/#OUTDATED_NODEJS
Serverless: Deprecation warning: Resolution of lambda version hashes was improved with better algorithm, which will be used in next major release.
      Switch to it now by setting "provider.lambdaHashingVersion" to "20201221"
      More Info: https://www.serverless.com/framework/docs/deprecations/#LAMBDA_HASHING_VERSION_V2
Serverless: Updating Stack...

Rollback completed successfully.
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The Serverless Lambda Rollback step rolls back your deploy when it fails and you use non-containerized steps. To show this step, toggle the **Execution**/**Rollback** setting in **Execution**.