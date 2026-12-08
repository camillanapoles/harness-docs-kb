---
title: "aws-lambda-deployments"
path: /continuous-delivery/new-experience/use-deployments/aws-lambda-deployments.md
depth: 3
in_degree: 2
out_degree: 2
images_b64: 0
---
## AWS IAM permissionsDirect link to heading(aws-iam-permissions)

The IAM role attached to your AWS connector needs the following managed policies:

Policy

Purpose

`IAMReadOnlyAccess`

Verify required policies

`AWSLambdaRole`

Invoke the function

`AWSLambda_FullAccess`

Create and update Lambda functions

`AmazonS3ReadOnlyAccess`

Pull the function ZIP from S3

`AmazonEC2ContainerRegistryReadOnly`

Pull a container image from ECR \(if applicable\)

You also need an **AWS Lambda Execution Role** configured in your AWS account. Go to [AWS Lambda execution role](https://docs.aws.amazon.com/lambda/latest/dg/lambda-intro-execution-role.md) in the AWS documentation to set one up.
* * *

## Set up a Lambda deploymentDirect link to heading(set-up-a-lambda-deployment)
1. Go to **Pipelines** and click **Create Pipeline**.
2. Enter a pipeline name. Under **Storage**, select **Inline** or a Git repository. Click **Start**. Harness creates an empty pipeline with no stages.
3. Select **Add Stage**, then select **Deploy**.
4. In **Specify details**, enter a stage name and set **Deployment Target** to **AWS Lambda**. Click **Next**.

The wizard walks you through configuring the service, environment, and execution strategy in sequence.
* * *

## ServiceDirect link to heading(service)

A **service** represents what you deploy. For Lambda, it holds the function definition \(function name, handler, runtime, memory, and timeout\), an optional alias definition for canary routing, the artifact source \(S3 ZIP or ECR image\), config files, and service-level variables.

Services are independent of pipelines; configure one once and reuse it across stages and pipelines.

Go to Lambda services to configure function definitions, artifact sources, and alias definitions.
* * *

## Environment and infrastructureDirect link to heading(environment-and-infrastructure)

An **environment** is a logical deployment target such as development, staging, or production. An **infrastructure definition** within an environment points to the AWS account and region where Harness deploys the function.

The infrastructure definition references an **AWS connector**, which authenticates to AWS using an IAM role. The connector uses a delegate running in your network to reach the AWS APIs; no inbound access to your environment is required.

Go to Lambda infrastructure to configure environments, infrastructure definitions, and connectors.
* * *

## Deployment strategiesDirect link to heading(deployment-strategies)

Harness supports the following Lambda strategies. Select one when you add a stage.

Strategy

What it does

**Rolling**

Deploys the new function version directly, then shifts 100% of traffic to it immediately.

**Canary**

Deploys the new version, shifts a configurable percentage of traffic via an alias, then shifts the remainder once validated. Requires an `AwsLambdaFunctionAliasDefinition` manifest for ZIP artifacts \(S3, Artifactory, Nexus\); managed automatically for ECR images.
* * *

### Stage settingsDirect link to heading(stage-settings)

Each stage has settings accessible from the stage editor, organized into sections: **Runtime Environment**, **Inputs & outputs**, and **Execution controls**.
* * *

#### Runtime environmentDirect link to heading(runtime-environment)

The **Runtime Environment** section configures where the stage's steps execute. Harness supports three runtime options:

Runtime

Description

**Harness Cloud**

Steps run on Harness-hosted infrastructure. No delegate or cluster setup required.

**Delegate**

Steps run on any installed Classic Delegate or \(on Harness Cloud for deployments\). Harness selects one automatically, or you can inherit from a delegate installed in your environment.

**Kubernetes**

Steps run as containers on a Kubernetes cluster you specify. Requires a Kubernetes connector and a namespace on the delegate's cluster.

Example — Kubernetes runtime:
* * *

#### Inputs & outputsDirect link to heading(inputs-and-outputs)

The **Inputs & outputs** section defines the stage's inputs, environment variables, and outputs. Use this section to declare values the stage accepts as runtime inputs, environment variables available to step containers during execution, and outputs the stage exposes to downstream stages.
* * *

#### Execution controlsDirect link to heading(execution-controls)

The **Execution controls** section sets conditions, looping strategy, concurrency, failure strategy, and timeout for the stage.

**On failure** defines what Harness does when the stage fails. For Lambda deployments, `stage-rollback` triggers the rollback step and restores the previous function version.

**Strategy** configures a looping strategy so the stage runs multiple times across a matrix of values, for example to deploy the same function to multiple regions.
* * *

## Next stepsDirect link to heading(next-steps)
- Go to Lambda services to configure function definitions, artifact sources, and alias definitions.
- Go to Lambda infrastructure to configure environments and infrastructure definitions.
- Go to Lambda canary deployment to configure the canary strategy.
- Go to Lambda rolling deployment to configure the rolling strategy.

| [Previous Google Cloud Functions Rollback](../../../continuous-delivery/new-experience/use-deployments/google-cloud-functions-deployments/step-library/google-cloud-functions-rollback.md) | [Next Lambda services](../../../continuous-delivery/new-experience/use-deployments/aws-lambda-deployments/lambda-services.md) |

Last updated 2 months ago

Was this helpful?
```
runtime:
 kubernetes:
  namespace: <your-delegate-namespace>
  connector: <your-k8s-connector>
  automount-service-token: true
  pull: always
```
```
on-failure:
 errors: all
 action: stage-rollback
```
```
strategy:
 matrix:
  region: [us-east-1, eu-west-1]
 max-concurrency: 2
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

An AWS Lambda stage deploys your Lambda function code and configuration to AWS. You define the service \(function definition and artifact\), the target infrastructure \(AWS account and region\), and the deployment strategy. Harness manages the rollout and rolls back automatically on failure.