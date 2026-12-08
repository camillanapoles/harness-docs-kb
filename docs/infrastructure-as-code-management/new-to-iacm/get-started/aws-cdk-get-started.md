---
title: "aws-cdk-get-started"
path: /infrastructure-as-code-management/new-to-iacm/get-started/aws-cdk-get-started.md
depth: 3
in_degree: 0
out_degree: 15
images_b64: 0
---
## What is IaCM?Direct link to heading(what-is-iacm-iacm-what-is-iacm)

IaC automates infrastructure management via code. IaCM enhances this by ensuring consistent, accountable, and repeatable deployments. Harness boosts IaCM with [**real-time cost estimation**](../../../infrastructure-as-code-management/platform/workspaces/cost-estimation.md), [**automated policy enforcement**](../../../infrastructure-as-code-management/platform/policy-and-governance/terraform-plan-cost-policy.md), and [**drift detection**](../../../infrastructure-as-code-management/platform/iacm-pipelines/operations-overview.md), ensuring efficient provisioning and compliance with standards.

**TERRAFORM TO OPENTOFU MIGRATION**

Harness IaCM supports integration with all **OpenTofu** versions.
For **Terraform**, we support all MPL versions up to **1.5.x**, any BSL versions \(from 1.6.0\) are not supported.

Follow this [**OpenTofu migration guide**](https://opentofu.org/docs/intro/migration/) to transition from Terraform to OpenTofu and leverage the benefits of this open-source alternative.

Go to [What's Supported in IaCM](../../../infrastructure-as-code-management/troubleshooting-and-resources/whats-supported.md) to see supported cloud providers and code/Git providers.

AWS Cloud Development Kit \(CDK\) lets you define cloud infrastructure using general-purpose programming languages. Harness IaCM runs your CDK workspaces and pipelines with Git-backed configuration, connectors, and a default deploy pipeline purpose-built for the CDK lifecycle.

This guide walks you from connectors and workspace creation through a standard CDK deploy pipeline \(bootstrap, synth, diff, deploy\) and an optional approval between diff and deploy.

## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- **Connectors and workspace:** Create cloud and Git connectors, then create a CDK workspace configured with your language and package manager.
- **Deploy pipeline:** Run a pipeline that executes the four CDK steps: bootstrap, synth, diff, and deploy.
- **Stack targeting:** Optionally deploy a specific stack from your CDK app rather than the full application.
- **Plugin variables:** Always set `PLUGIN_AWS_REGION` for the target AWS Region. Set `PLUGIN_AWSCDK_STACKS` only when you want specific stacks processed; otherwise all stacks in the app are included.
- **Approvals:** Optionally gate deploy behind an approval step after diff.

## Before you beginDirect link to heading(before-you-begin)

Before you use this guide, ensure you have the following:
- **Harness account with IaCM enabled:** You need **Infrastructure as Code Management** under **Infrastructure** in Harness when it is entitled on your account. Go to [Getting started with Harness Platform](../../../harness-platform/new-to-harness-platform/get-started.md) to access or create a Harness account.
**CONTACT HARNESS SUPPORT**
If IaCM does not appear, contact your account administrator or [Harness Support](mailto:support@harness.io).
- **Pipeline permissions:** You need **View**, **Create/Edit**, and **Execute** for . Go to [RBAC in Harness](../../../harness-platform/use-harness-platform/platform-access-control.md) and [Manage roles](../../../harness-platform/use-harness-platform/platform-access-control/add-manage-roles.md) to configure roles.
- **AWS account:** Access to an AWS account with permissions to deploy CloudFormation stacks. CDK bootstrapping requires permissions to create S3 buckets and ECR repositories in your target account and region.
- **Git repository:** Access to a Git provider with your CDK project.
- **Harness organization and project:** An [organization and project set up](../../../harness-platform/new-to-harness-platform/get-started.md) on the Harness Platform.

Sample CDK app

The following example CDK app creates an S3 bucket and an SQS queue. Save it as `app.py` in the root of your repository, with a standard `cdk.json` pointing to it.

Go to the [AWS CDK documentation](https://docs.aws.amazon.com/cdk/v2/guide/getting_started.md) to review supported languages and CDK app structure.
* * *

## Set up your workspaceDirect link to heading(set-up-your-workspace)

A workspace is a named environment for storing your CDK configurations and resources. Connect your AWS account and code repository through **Connectors** to manage infrastructure changes and deployments with Harness IaCM pipelines.

**CONNECTORS BEFORE WORKSPACE**

Harness recommends configuring your connectors before you create a workspace. You can also add new connectors during the .

### Create a connectorDirect link to heading(create-a-connector)

Use **Harness AI** to create and configure your AWS and code repository connectors before you create a workspace:

Create Cloud Provider Connector with Harness AI

When you add a connector, start with:
1. Sign in to [app.harness.io](https://app.harness.io/).
2. In the module pane, select **Infrastructure**.
3. Select **Project Setup**, and then select **Connectors**.
4. Select **New Connector \(AI\)**.
5. Select an option, for example "Create an AWS connector", or type your request to create a connector for your AWS account or code repository.

Harness creates a YAML file for your connector. Once you select **Create**, Harness adds it to your project.

**EDIT CONNECTOR**

Edit your connector by updating the AI-generated YAML file, or by selecting **Edit Details** in the connectors panel.

Go to [Connect your Cloud Provider](../../../harness-platform/use-harness-platform/connectors/cloud-providers.md) to set up your cloud account connection. Go to [Connect your Code Repository](../../../harness-platform/use-harness-platform/connectors/code-repositories/connect-to-code-repo.md) to set up your Git connection.

**OIDC CONNECTORS**

For easier access and token management, use the **OIDC** \(OpenID Connect\) option in the Credentials panel. This allows your connector to assume roles with permissions set in your AWS account, updated only by authorized users. Go to to review credential options.
* * *

### Create your workspaceDirect link to heading(create-your-workspace)

Once you have configured your connectors, create a workspace and select those connectors in the **New Workspace** wizard.
1. In the module pane, select **Infrastructure**.
2. Select an existing project or create a new project.
3. Select **Workspaces**, and then select **New Workspace**.
4. Select **Create new Workspace**, then select **Start from scratch** and complete the following fields:

### About workspaceDirect link to heading(about-workspace)
- **Name:** Type a unique name to identify the workspace.
- **Description \(optional\):** Type an optional description.
- **Tags \(optional\):** Add tags to identify the workspace.

### Configure repository detailsDirect link to heading(configure-repository-details)
- Select your Git provider: **Harness Code Repository** or **Third-party Git provider**.
- **Git Connector:** Select the Git connector you created in the previous step.
- **Git Fetch Type:** Select **Latest from branch**, **Git tag**, or **Commit SHA**.
- **Git Branch:** Specify the branch to use.
- **Folder Path:** Specify the path from the repository root to the directory containing your CDK app \(for example, `src/my-cdk-app`\).

### ProvisionerDirect link to heading(provisioner)
- **Connector:** Select the AWS connector you created in the previous step.
- **Workspace Type:** Select **AWS CDK**.
- **AWS CDK version:** Select the CDK version to use.
- **Programming Language:** Select the programming language for your CDK app \(**Python**, **TypeScript**, **JavaScript**, **Java**, or **Go**\).
- **Language Version:** Select the language runtime version to use.
- **Package Manager:** Select your package manager \(for example, **Pip** for Python\).
- **Package Manager Version:** Select the package manager version.

**DYNAMIC ENVIRONMENT INSTALLATION**

Harness installs your selected language runtime and package manager dynamically at pipeline execution time rather than using pre-baked Docker images. This means each run uses exactly the versions you specify in the workspace configuration.
1. Select **Create**.
* * *

### Run the deploy pipelineDirect link to heading(run-the-deploy-pipeline)

CDK workspaces come with a default deploy pipeline that runs the four CDK lifecycle steps in sequence. Go to [AWS CDK pipeline steps](../../../infrastructure-as-code-management/use-iacm/iac-provisioners/aws-cdk/cdk-pipeline-steps.md) to review what each step does and how to configure it.

### CDK plugin environment variablesDirect link to heading(cdk-plugin-environment-variables)

Before you run the pipeline, set environment variables the CDK plugin expects:
- `PLUGIN_AWS_REGION`**\(required\):** AWS Region where resources should be deployed \(for example `us-east-1`\). You always need this set explicitly, for example as a **MANUAL** row under **Environment Variables** on the workspace **Connectors and Variables** tab, or as stage, pipeline, or step variables.
- `PLUGIN_AWSCDK_STACKS`**\(optional\):** Comma-separated logical stack IDs only when you want this pipeline run to target specific stacks \(for example `s3bucket` or `SQSStack,S3Stack`\). If you omit it, every stack in the app is processed. Harness is working on a more seamless experience for stack selection.

Add them as **stage** or **pipeline** variables, on the workspace **Environment Variables** table, or under **Environment Variables** on the CDK steps. Go to [AWS Connector Authentication](../../../infrastructure-as-code-management/platform/iacm-connectors-variables/aws-connector-auth.md) to review how other IaCM steps use the `PLUGIN_*` pattern. Go to [Set up the AWS CDK provisioner](../../../infrastructure-as-code-management/use-iacm/iac-provisioners/aws-cdk/set-up-cdk-provisioner.md) to understand the CDK lifecycle and stacks.
1. Select the **Infrastructure** module.
2. Select **Pipelines**, then select **Create a Pipeline**.
3. Select an option from Harness AI chat or type a request to generate a CDK deploy pipeline, for example:
  - "Create a CDK deploy pipeline with bootstrap, synth, diff, and deploy steps."
4. Review the generated YAML and Harness AI chat summary, then select **Accept**.
5. Select **Run** to execute the pipeline.

The pipeline runs four steps:
- **Bootstrap:** Provisions the CDK toolkit resources \(an S3 bucket and ECR repository\) in your target AWS account and region. This step is required once per account and region before any CDK app can be deployed there.
- **Synth:** Compiles your CDK app code into a CloudFormation template. This step validates your code and produces the CloudFormation assets used by subsequent steps.
- **Diff:** Compares the synthesized CloudFormation template against the currently deployed stack and shows what will change.
- **Deploy:** Executes the CloudFormation change set and provisions your infrastructure.
* * *

### Target a specific stack \(optional\)Direct link to heading(target-a-specific-stack-optional)

If your CDK app defines multiple stacks, you can target a single stack for deployment rather than running against the full app. Set the **Stack Path** field on your pipeline steps to the identifier of the stack you want to deploy.

**WHEN TO USE STACK TARGETING**

Use stack targeting when you have a monorepo CDK app with independent stacks per environment or service and you want to deploy only one at a time. Go to [Set up the AWS CDK provisioner](../../../infrastructure-as-code-management/use-iacm/iac-provisioners/aws-cdk/set-up-cdk-provisioner.md) to understand how stacks relate to CDK apps.
* * *

### Add an approval step \(optional\)Direct link to heading(add-an-approval-step-optional)

Add an **Approval** step between `diff` and `deploy` to gate deployment on a manual review of the planned changes.

**APPROVAL STEPS HOLD RESOURCES**

When you add an Approval step, the underlying machine that runs the pipeline remains active until the approval is resolved. The machine continues to consume compute resources.
1. From the Pipeline > **Execution** tab, select **\+** between the `diff` and `deploy` steps.
2. Select **Add Step**.
3. Under **IACM**, select **IACM Approval**.
4. Name the approval step and select **Apply Changes**.
5. Select **Save**, then **Run** your pipeline.

## Next stepsDirect link to heading(next-steps-iacm-next-steps)

This guide introduced you to the core functionalities and setup of Harness IaCM, from creating workspaces to configuring pipelines. To enhance your experience and team efficiency, get the most out of Harness IaCM's built-in reusable features, including:
- [**Workspace Templates:**](../../../infrastructure-as-code-management/platform/workspaces/workspace-templates.md) Quickly create new workspaces using pre-defined, customizable templates.
- [**Module Registry:**](../../../infrastructure-as-code-management/registry/module-registry.md) Share and reuse infrastructure modules across teams to standardize deployments.
- [**Default Pipelines:**](../../../infrastructure-as-code-management/platform/iacm-pipelines/default-pipelines.md) Start with ready-made pipeline templates to accelerate automation and best practices.
- [**Queue Step:**](../../../infrastructure-as-code-management/platform/iacm-pipelines/operations-overview.md) Serialize your pipeline execution to track concurrent executions and prevent state conflicts.
- [**Harness CLI:**](../../../infrastructure-as-code-management/use-iacm/iacm-cli-commands/harness-cli.md) Install the unified CLI to list, get, and execute IaCM workspaces from your terminal.

Go to [Harness AI Chat use cases](../../../harness-ai/use-harness-ai/use-cases/harness-ai-chat-guide.md) for more use cases on Harness AI, and platform integration.

For an interactive onboarding experience including further use cases and features like \*\*drift detection\*\*, \*\*remote backends\*\*, and \*\*policy enforcement\*\*, go to the [**Harness IaCM self-paced training**](https://university-registration.harness.io/self-paced-training-harness-infrastructure-as-code-management).

Last updated 1 month ago

Was this helpful?
```python
import aws_cdk as cdk
from aws_cdk import (
  aws_s3 as s3,
  aws_sqs as sqs,
  Stack,
)
from constructs import Construct

class MyFirstStack(Stack):
  def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
    super().__init__(scope, construct_id, **kwargs)

    s3.Bucket(self, "MyBucket",
      versioned=True,
      removal_policy=cdk.RemovalPolicy.DESTROY,
    )

    sqs.Queue(self, "MyQueue",
      visibility_timeout=cdk.Duration.seconds(300),
    )

app = cdk.App()
MyFirstStack(app, "MyFirstStack")
app.synth()
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Use this guide to create an AWS Cloud Development Kit \(CDK\) workspace. Deploy infrastructure through Harness Infrastructure as Code Management \(IaCM\).