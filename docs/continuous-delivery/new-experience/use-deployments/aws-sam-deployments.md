---
title: "aws-sam-deployments"
path: /continuous-delivery/new-experience/use-deployments/aws-sam-deployments.md
depth: 3
in_degree: 6
out_degree: 2
images_b64: 0
---
### Before you beginDirect link to heading(before-you-begin)

Before you add a SAM deployment stage to a pipeline, make sure you have:
- A Kubernetes cluster for running the containerized SAM steps, with outbound HTTPS access to `app.harness.io`.
- A Harness Kubernetes connector and a namespace in that cluster.
- An AWS connector with the permissions listed in .
- An AWS SAM service with a SAM directory manifest configured. Go to SAM services to set one up.
- A Harness environment with an AWS SAM infrastructure definition. Go to SAM infrastructure to set one up.
* * *

### AWS IAM permissionsDirect link to heading(aws-iam-permissions)

The AWS connector used in the SAM Build and SAM Deploy steps must have permissions across the following AWS services. The exact actions required depend on your SAM template, but the following are the common permissions needed for a standard SAM deployment.

**CloudFormation**

The connector must be able to create, update, describe, and delete CloudFormation stacks. At minimum: `cloudformation:CreateStack`, `cloudformation:UpdateStack`, `cloudformation:DeleteStack`, `cloudformation:DescribeStacks`, `cloudformation:DescribeStackEvents`, `cloudformation:DescribeStackResources`, `cloudformation:GetTemplate`, `cloudformation:ValidateTemplate`, `cloudformation:CreateChangeSet`, `cloudformation:ExecuteChangeSet`, `cloudformation:DescribeChangeSets`, `cloudformation:DeleteChangeSet`.

**S3**

SAM uses S3 to store deployment artifacts. Required actions: `s3:GetObject`, `s3:PutObject`, `s3:GetBucketLocation`, `s3:ListBucket`, `s3:CreateBucket`.

**Lambda**

To create or update Lambda functions: `lambda:CreateFunction`, `lambda:UpdateFunctionCode`, `lambda:UpdateFunctionConfiguration`, `lambda:GetFunction`, `lambda:DeleteFunction`, `lambda:AddPermission`, `lambda:RemovePermission`, `lambda:CreateAlias`, `lambda:UpdateAlias`, `lambda:GetAlias`, `lambda:ListFunctions`.

**IAM**

When the SAM template creates IAM roles such as Lambda execution roles: `iam:CreateRole`, `iam:DeleteRole`, `iam:GetRole`, `iam:PutRolePolicy`, `iam:DeleteRolePolicy`, `iam:AttachRolePolicy`, `iam:DetachRolePolicy`, `iam:PassRole`.

**API Gateway \(if your SAM template includes APIs\)**

`apigateway:POST`, `apigateway:GET`, `apigateway:PUT`, `apigateway:DELETE`, `apigateway:PATCH`.

**CloudWatch Logs \(if your Lambda functions write logs\)**

`logs:CreateLogGroup`, `logs:DeleteLogGroup`, `logs:DescribeLogGroups`, `logs:PutRetentionPolicy`.
* * *

### Set up a SAM deploymentDirect link to heading(set-up-a-sam-deployment)
1. Go to **Pipelines** and select **Create Pipeline**.
2. Enter a pipeline name. Under **Storage**, select **Inline** or a Git repository. Select **Start**. Harness creates an empty pipeline with no stages.
3. Select **Add Stage**, then select **Deploy**.
4. In **Specify details**, enter a stage name, set **Deployment Target** to **AWS SAM**, and select **Next**.

The wizard then walks you through configuring services, environments, deployment strategy, and runtime in sequence.

**Configure service and environment:**
1. In **Configure services**, select your AWS SAM service or create a new one. Go to SAM services to configure a service.
2. In **Configure environments**, select your environment and infrastructure definition. Go to SAM infrastructure to configure an environment and infrastructure definition.

**Select the deployment strategy:**
1. In **Choose deployment strategy**, select **AWS SAM Deploy** and select **Next**.

**Configure the runtime:**
1. In **Runtime**, select your runner: **Run on Harness Cloud**, **Run on Delegate**, or **Run as Ephemeral Pod \(Kubernetes\)**.
2. Select **Next**.

**Review and add the stage:**
1. In **Review and add stage**, confirm the summary and select **Add stage**.

Harness adds three steps to the stage and opens the execution view. Go to for details on each step.
* * *

### Execution stepsDirect link to heading(execution-steps)

Harness adds the following steps when you select the AWS SAM Deploy strategy. A Service step also runs automatically before these to fetch your SAM directory and Values YAML manifests.

**Docker in Docker \(background step\)**

The DinD step starts a Docker daemon inside the pod. SAM Build requires this daemon when `--use-container` is set, so that Lambda packages are built inside a Lambda-compatible container. The step stays active for the duration of the stage. Harness sets `/var/lib/docker` and `/var/run` as shared paths so the Docker socket is accessible to the SAM Build and SAM Deploy containers.

**AWS SAM Build**

Runs `sam build` against the downloaded SAM directory. Configure the command options, Docker registry credentials, and step container image in this step. Go to SAM Build for the full field reference.

**AWS SAM Deploy**

Runs `sam deploy` to package and deploy the CloudFormation stack. Configure the stack name, deploy command options, and container registry credentials in this step. Go to SAM Deploy for the full field reference.
* * *

### Stage settingsDirect link to heading(stage-settings)

Each stage has a set of settings accessible from the stage editor, organized into four sections: **Runtime Environment**, **Code and build**, **Inputs and outputs**, and **Execution controls**.
* * *

#### Runtime environmentDirect link to heading(runtime-environment)

Configure where the stage runs.

**Platform**: sets the operating system and CPU architecture for the stage execution environment.

**Runtime**: defines which runner executes the stage steps. All three runtime options are supported.

**Harness Cloud**: steps run on Harness-managed infrastructure.

**Delegate**: steps run on a configured Classic Delegate or \(on Harness Cloud for deployments\).

**Kubernetes \(Ephemeral Pod\)**: steps run as pods on a cluster you specify.

The following fields are available in the `runtime.kubernetes` block.

Field

Required

Description

**Connector**

Yes

A Harness Kubernetes cluster connector for the cluster where steps run.

**Namespace**

The Kubernetes namespace for the step group pods.

**Automount service token**

Optional

Mount the pod service account token. Enable this when using AWS IRSA to authenticate via a Kubernetes service account with an IAM role annotation.

**Pull**

Image pull policy for the step containers. Set to `always` to ensure the latest plugin image is used.

**Shared paths:** Harness sets the following paths automatically when you select the AWS SAM Deploy strategy. Do not remove them; SAM Build requires the Docker socket exposed by the DinD container.
* * *

#### Code and buildDirect link to heading(code-and-build)

Controls whether the stage clones source code before running steps. SAM stages do not need this; the Service step fetches SAM directory manifests separately.
* * *

#### Inputs and outputsDirect link to heading(inputs-and-outputs)

Define this stage's inputs, environment variables, and outputs.

**Inputs:** declare typed inputs available as `${{inputs.<name>}}` within the stage.

**Outputs:** declare typed outputs the stage produces, available to downstream stages.

**Environment variables:** set key-value pairs available to all steps in the stage.
* * *

#### Execution controlsDirect link to heading(execution-controls)

Set conditions, looping strategy, concurrency, failure strategy, and timeout.

**Strategy**: configures a looping strategy so the stage runs multiple times across a set of values or conditions.

Use **Matrix** to deploy the same SAM service to multiple infrastructure definitions in a single run. Reference the matrix variable with `${{matrix.<key>}}` in `deploy-to`.

Harness runs one parallel deployment per matrix value. Each deployment uses the connector and region from that infrastructure definition.

Use **For loop** to run the stage a fixed number of times.

Add `fast-fail: true` to any strategy to stop remaining iterations immediately if one fails.

**Concurrency**: limits how many instances of this stage can run simultaneously across pipeline executions.

**On failure**: defines what Harness does when the stage fails. Rollback is not triggered automatically; it only runs when `on-failure` is explicitly configured with `action: stage-rollback`. Harness adds this by default when you create a SAM stage through the wizard. CloudFormation handles the actual stack rollback independently.

**Conditional execution**: controls whether the stage runs based on an expression evaluated at runtime.

**Timeout duration**: maximum time the stage is allowed to run before Harness terminates it. Default: `24h`.
* * *

### Next stepsDirect link to heading(next-steps)
- Go to SAM services to configure the SAM directory manifest and values file.
- Go to SAM infrastructure to configure environments and infrastructure definitions.
- Go to AWS SAM Deploy for the full strategy walkthrough, step configuration, and stage YAML reference.
- Go to SAM Build for the build step field reference.
- Go to SAM Deploy for the deploy step field reference.

| [Previous AWS Lambda Rolling Rollback](../../../continuous-delivery/new-experience/use-deployments/aws-lambda-deployments/lambda-canary-deploy/lambda-rolling-rollback.md) | [Next SAM services](../../../continuous-delivery/new-experience/use-deployments/aws-sam-deployments/sam-services.md) |

Last updated 1 month ago

Was this helpful?
```
platform:
 os: linux
 arch: amd64
```
```
runtime:
 cloud: {}
```
```
runtime:
 delegate: {}
```
```
runtime:
 kubernetes:
  namespace: <target-namespace>
  connector: <kubernetes-connector-id>
  automount-service-token: true
  pull: always
```
```
shared-paths:
 - /var/lib/docker
 - /var/run
```
```
clone:
 disabled: true
```
```
environment:
 id: <environment-id>
 deploy-to: ${{matrix.infra}}
strategy:
 matrix:
  infra:
   - <infra-id-1>
   - <infra-id-2>
```
```
strategy:
 for:
  iterations: 3
```
```
on-failure:
 errors: all
 action: stage-rollback
```
```
when:
 condition: "${{inputs.deploy_env == 'prod'}}"
```
```
timeout: 20m
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

A SAM stage lets you build and deploy AWS Serverless Application Model applications by running `sam build` and `sam deploy` inside containerized steps on a Kubernetes cluster. You define the service \(your SAM directory manifest\), the target infrastructure \(AWS connector and region\), and Harness manages the build, packaging, and CloudFormation stack update.