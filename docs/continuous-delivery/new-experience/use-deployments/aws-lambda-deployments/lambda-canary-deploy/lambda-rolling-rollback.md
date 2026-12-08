---
title: "lambda-rolling-rollback"
path: /continuous-delivery/new-experience/use-deployments/aws-lambda-deployments/lambda-canary-deploy/lambda-rolling-rollback.md
depth: 5
in_degree: 3
out_degree: 4
images_b64: 0
---
## Before you beginDirect link to heading(before-you-begin)
- This step is automatically added to rolling stages. You do not need to add it manually unless you are building a custom rollback flow.
- **A Lambda infrastructure** with an AWS connector and region. Go to [Lambda infrastructure](../../../../../continuous-delivery/new-experience/use-deployments/aws-lambda-deployments/lambda-infrastructure.md).
* * *

## Configure the stepDirect link to heading(configure-the-step)

### Infrastructure ConfigurationDirect link to heading(infrastructure-configuration)

All values are derived from the infrastructure definition.

Field

Value

Description

**AWS Connector**

`${{infra.connectorRef}}`

The AWS connector resolved from the infrastructure definition. Used to authenticate to Lambda and restore the previous version.

**AWS Region**

`${{infra.region}}`

The AWS region resolved from the infrastructure definition.
* * *

## What the step doesDirect link to heading(what-the-step-does)

The rollback step reads state from the **last successful execution** of this stage — not from the failed run. When it runs:
1. Reads the function name and previous version number from the last successful stage execution.
2. Re-deploys the function to that version.
3. If the service included an alias definition \(`AwsLambdaFunctionAliasDefinition`\), also repoints the alias back to the restored version at 100% weight. If no alias was involved, only the function version is restored.
* * *

## Advanced settingsDirect link to heading(advanced-settings)
- **Timeout duration:** Maximum time the step is allowed to run before being terminated.
- **On failure:** Define what happens if the rollback step itself fails.
- **Strategy:** Configure a looping strategy.
- **Conditional execution:** Run this step only when a condition is true.
* * *

## Next stepsDirect link to heading(next-steps)
- Go to [Lambda rolling deployment](../../../../../continuous-delivery/new-experience/use-deployments/aws-lambda-deployments/canary/rolling.md) for the full rolling flow, including when rollback triggers.
- Go to [AWS Lambda Rolling Deploy](../../../../../continuous-delivery/new-experience/use-deployments/aws-lambda-deployments/lambda-canary-deploy/lambda-rolling-deploy.md) for the deploy step that this step rolls back.

| [Previous AWS Lambda Rolling Deploy](../../../../../continuous-delivery/new-experience/use-deployments/aws-lambda-deployments/lambda-canary-deploy/lambda-rolling-deploy.md) | [Next AWS SAM](../../../../../continuous-delivery/new-experience/use-deployments/aws-sam-deployments.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The AWS Lambda Rolling Rollback step redeploys the previous function version after a failed rolling deployment. Harness adds this step automatically to the rollback section of a rolling stage. It runs automatically when the Rolling Deploy step fails.

**Step Template ID:** `awsLambdaRollingRollbackStep`

**Step YAML**

```
- name: AWS Lambda Rolling Rollback
 id: awsLambdaRollingRollbackStep
 deploy:
  uses: awsLambdaRollingRollbackStep
```
The step uses no explicit `with:` inputs — infrastructure is resolved automatically from the stage context.