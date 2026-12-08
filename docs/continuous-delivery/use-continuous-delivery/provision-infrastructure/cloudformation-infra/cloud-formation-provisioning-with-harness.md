---
title: "CloudFormation Ad Hoc Provisioning Pipeline"
path: /continuous-delivery/use-continuous-delivery/provision-infrastructure/cloudformation-infra/cloud-formation-provisioning-with-harness.md
depth: 4
in_degree: 5
out_degree: 9
images_b64: 0
---
# CloudFormation Ad Hoc Provisioning Pipeline
# This pipeline demonstrates ad hoc provisioning: CloudFormation provisions infrastructure
# as a standalone task in the Execution section without deploying an application.

pipeline:
name: CloudFormation Ad Hoc Provisioning
identifier: CloudFormation_Ad_Hoc_Provisioning
projectIdentifier: your_project # Replace with your project identifier
orgIdentifier: default
tags:
provisioner: cloudformation

# Pipeline variables for CloudFormation stack configuration
variables:
  - name: stack_name
type: String
description: CloudFormation stack name
required: true
value: my-adhoc-stack
  - name: aws_region
type: String
description: AWS Region for stack deployment
required: true
value: us-east-2

stages:
  - stage:
name: Provision Infrastructure
identifier: Provision_Infrastructure
description: Ad hoc CloudFormation provisioning in Deploy stage
type: Deployment
spec:
deploymentType: AwsLambda
service:
serviceRef: your_service # Replace with your service reference
serviceInputs:
serviceDefinition:
type: AwsLambda
spec:
artifacts:
primary:
primaryArtifactRef: <+input>
sources: <+input>

environment:
environmentRef: your_environment # Replace with your environment reference
deployToAll: false
infrastructureDefinitions:
       - identifier: your_infrastructure # Replace with your infrastructure definition

# Execution section: CloudFormation steps run here for ad hoc provisioning
execution:
steps:
# Step 1: Create CloudFormation Stack
       - step:
type: CreateStack # CloudFormation Create Stack step type
name: Create S3 Bucket Stack
identifier: Create_Stack
spec:
# Provisioner Identifier links Create, Delete, and Rollback steps
provisionerIdentifier: s3_provisioner
configuration:
connectorRef: your_aws_connector # AWS connector reference
region: <+pipeline.variables.aws_region>
stackName: <+pipeline.variables.stack_name>

# Template file configuration - using inline template
templateFile:
type: Inline # Options: Inline, S3Url, Git
spec:
templateBody: |
AWSTemplateFormatVersion: '2010-09-09'
Description: Ad hoc S3 bucket provisioning example

# CloudFormation Resources section
Resources:
S3Bucket:
Type: AWS::S3::Bucket
Properties:
BucketName: !Sub 'my-bucket-${AWS::AccountId}'
Tags:
                  - Key: ManagedBy
Value: Harness
                  - Key: Purpose
Value: AdHoc-Provisioning

# Outputs section: Required for Harness to access CloudFormation stack outputs
Outputs:
BucketName:
Description: Name of the S3 bucket
Value: !Ref S3Bucket
BucketArn:
Description: ARN of the S3 bucket
Value: !GetAtt S3Bucket.Arn
Region:
Description: AWS Region
Value: !Ref AWS::Region
timeout: 10m

# Step 2: Display CloudFormation Stack Outputs
       - step:
type: ShellScript
name: Display Stack Outputs
identifier: Display_Stack_Outputs
spec:
shell: Bash
executionTarget: {}
source:
type: Inline
spec:
script: |
echo "=========================================="
echo "CloudFormation Stack Outputs"
echo "=========================================="
echo "Stack Name: <+pipeline.variables.stack_name>"
echo "Region: <+pipeline.variables.aws_region>"
echo ""
echo "=== CloudFormation Outputs ==="
# Ad hoc provisioning expression format:
# <+pipeline.stages.STAGE_ID.spec.execution.steps.STEP_ID.output.OUTPUT_NAME>
echo "Bucket Name: <+pipeline.stages.Provision_Infrastructure.spec.execution.steps.Create_Stack.output.BucketName>"
echo "Bucket ARN: <+pipeline.stages.Provision_Infrastructure.spec.execution.steps.Create_Stack.output.BucketArn>"
echo "Region: <+pipeline.stages.Provision_Infrastructure.spec.execution.steps.Create_Stack.output.Region>"
echo "=========================================="
timeout: 10m

# Step 3: Delete CloudFormation Stack
       - step:
type: DeleteStack # CloudFormation Delete Stack step type
name: Delete S3 Bucket Stack
identifier: Delete_Stack
spec:
configuration:
type: Inline # Options: Inline, InheritFromCreate
spec:
connectorRef: your_aws_connector
region: <+pipeline.variables.aws_region>
stackName: <+pipeline.variables.stack_name>
connectorRef: your_aws_connector # Required at configuration level
timeout: 10m

# Rollback steps: Execute if any step in execution fails
rollbackSteps:
       - step:
type: RollbackStack # CloudFormation Rollback Stack step type
name: Rollback Stack
identifier: Rollback_Stack
spec:
configuration:
# Must match the Create Stack provisionerIdentifier
provisionerIdentifier: s3_provisioner
timeout: 10m

tags: {}
failureStrategies:
     - onFailure:
errors:
        - AllErrors
action:
type: StageRollback # Triggers rollback steps on failure
```
```bash
# CloudFormation Dynamic Provisioning Pipeline - Working Example
# This pipeline demonstrates dynamic provisioning: CloudFormation provisions infrastructure
# in the environment.provisioner section, and CloudFormation outputs are accessible in execution steps.

pipeline:
name: CloudFormation Dynamic Provisioning
identifier: CloudFormation_Dynamic_Provisioning
projectIdentifier: your_project # Replace with your project identifier
orgIdentifier: default
tags:
provisioner: cloudformation

# Pipeline variables for CloudFormation stack configuration
variables:
  - name: stack_name
type: String
value: my-dynamic-stack
  - name: aws_region
type: String
value: us-east-2

stages:
  - stage:
name: Dynamic Provision and Deploy
identifier: Dynamic_Provision_Deploy
type: Deployment
spec:
deploymentType: AwsLambda
service:
serviceRef: your_service # Replace with your service reference
serviceInputs:
serviceDefinition:
type: AwsLambda
spec:
artifacts:
primary:
primaryArtifactRef: <+input>
sources: <+input>

# Environment configuration with provisioner section
# This is where "dynamic provisioning" happens - CloudFormation runs BEFORE execution
environment:
environmentRef: your_environment # Replace with your environment reference
deployToAll: false

# PROVISIONER SECTION: CloudFormation runs here (before execution section)
# This is the key difference between ad hoc and dynamic provisioning
provisioner:
steps:
# CloudFormation Create Stack step
        - step:
type: CreateStack # CloudFormation Create Stack step type
name: Create Lambda Infrastructure
identifier: Create_Stack # Used in expressions to reference outputs
timeout: 10m
spec:
# Provisioner Identifier: Links Create Stack and Rollback Stack
provisionerIdentifier: lambda_provisioner

configuration:
connectorRef: your_aws_connector # AWS connector reference
region: <+pipeline.variables.aws_region> # AWS region for stack deployment
stackName: <+pipeline.variables.stack_name> # CloudFormation stack name

# CloudFormation template configuration
templateFile:
type: Inline # Options: Inline, S3Url, Git
spec:
templateBody: |
AWSTemplateFormatVersion: '2010-09-09'
Description: Dynamic Lambda infrastructure provisioning

# Parameters allow runtime configuration
Parameters:
EnvironmentStage:
Type: String
Default: dev
Description: Environment stage name

# CloudFormation Resources section
Resources:
LambdaExecutionRole:
Type: AWS::IAM::Role
Properties:
AssumeRolePolicyDocument:
Version: '2012-10-17'
Statement:
                    - Effect: Allow
Principal:
Service: lambda.amazonaws.com
Action: sts:AssumeRole
ManagedPolicyArns:
                   - arn:aws:iam::aws:policy/service-role/AWSLambdaBasicExecutionRole
Tags:
                   - Key: ManagedBy
Value: Harness

# Outputs section: REQUIRED to access CloudFormation stack values in Harness
# These outputs become available in execution steps via expressions
Outputs:
Region:
Description: AWS Region for Lambda deployment
Value: !Ref AWS::Region
Stage:
Description: Environment stage
Value: !Ref EnvironmentStage
RoleArn:
Description: Lambda execution role ARN
Value: !GetAtt LambdaExecutionRole.Arn

# Rollback steps: Execute if Create Stack or any Execution step fails
rollbackSteps:
        - step:
type: RollbackStack # CloudFormation Rollback Stack step type
name: Rollback Lambda Infrastructure
identifier: Rollback_Stack
timeout: 10m
spec:
configuration:
# Must match the Create Stack provisionerIdentifier
provisionerIdentifier: lambda_provisioner

# Infrastructure Definition: References pre-configured infrastructure in the environment
# IMPORTANT: For CloudFormation, the infrastructure definition must be stored in the
# environment and cannot be dynamically mapped from CloudFormation outputs
infrastructureDefinitions:
       - identifier: your_infrastructure # Must match infrastructure definition ID in environment

# EXECUTION SECTION: Runs AFTER infrastructure is provisioned
# At this point, CloudFormation stack is already created
execution:
steps:
# Display provisioned infrastructure details
       - step:
type: ShellScript
name: Display Provisioned Infrastructure
identifier: Display_Provisioned_Infrastructure
timeout: 10m
spec:
shell: Bash
executionTarget: {}
source:
type: Inline
spec:
script: |
echo "=========================================="
echo "CloudFormation Dynamic Provisioning"
echo "=========================================="
echo ""
echo "=== CloudFormation Outputs (from provisioner) ==="
# Dynamic provisioning expression format for Execution section:
# <+stage.spec.provisioner.steps.STEP_ID.output.OUTPUT_NAME>
echo "Region: <+stage.spec.provisioner.steps.Create_Stack.output.Region>"
echo "Stage: <+stage.spec.provisioner.steps.Create_Stack.output.Stage>"
echo "Role ARN: <+stage.spec.provisioner.steps.Create_Stack.output.RoleArn>"
echo ""
echo "=== Infrastructure Definition ==="
echo "Infra Name: <+infra.name>"
echo "Infra ID: <+infra.identifier>"
echo "Connector: <+infra.connectorRef>"
echo "Region: <+infra.region>"
echo ""
echo "=== Pipeline Execution ==="
echo "Stack Name: <+pipeline.variables.stack_name>"
echo "Pipeline: <+pipeline.name>"
echo "Execution ID: <+pipeline.executionId>"
echo "=========================================="

rollbackSteps: []

failureStrategies:
     - onFailure:
errors:
        - AllErrors
action:
type: StageRollback # Triggers provisioner rollback steps on failure
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Harness supports [AWS CloudFormation](https://aws.amazon.com/cloudformation/) as an infrastructure provisioner. You can use CloudFormation templates to provision AWS resources as part of your deployment process.

Harness can provision any AWS resource that is supported by CloudFormation. You can use CloudFormation to provision infrastructure for deployments or to provision any AWS resources on demand.
* * *

## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- Understand the for CloudFormation provisioning.
- How to choose between and for CloudFormation.
- How to use CloudFormation steps to , , and stacks in your pipelines.
- How to configure for both ad hoc and dynamic provisioning modes.
* * *

## Supported deployment types and modesDirect link to heading(supported-deployment-types-and-modes)

The following deployment types and resource categories are supported:
- Harness CloudFormation provisioning is supported in the following deployment types:
 - Basic
 - Canary
 - Blue-Green
- Harness can provision any AWS resource that is supported by CloudFormation.
- CloudFormation templates must be in JSON or YAML format.

**Service Instance licensing**

Harness does not consume Service Instances \(SIs\) when you use CloudFormation for infrastructure provisioning alone, so you can provision infrastructure at no additional licensing cost. SI licensing applies only when Harness deploys an application to the provisioned infrastructure in the same stage or pipeline.

**AWS OIDC connector support**

CloudFormation provisioning supports AWS connectors with OIDC authentication. This requires Delegate version `854xx` or later. Go to [AWS connector settings reference](../../../../harness-platform/use-harness-platform/connectors/cloud-providers/add-aws-connector/aws-connector-settings-reference.md) to configure AWS OIDC authentication.
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Harness project access**: View, Create/Edit, and Execute permissions on Pipelines, Environments, and Infrastructure Definitions. Go to [RBAC in Harness](../../../../harness-platform/use-harness-platform/platform-access-control.md) to configure roles.
- **AWS connector**: A Harness AWS connector with permissions to provision resources in your target AWS account. Go to [AWS connector settings reference](../../../../harness-platform/use-harness-platform/connectors/cloud-providers/add-aws-connector/aws-connector-settings-reference.md) to configure the connector and review required AWS IAM roles for CloudFormation provisioning.
- **Harness Delegate**: A delegate installed in an environment that can connect to AWS. Go to [Delegate installation overview](../../../../harness-platform/use-harness-platform/delegates/delegate/install-delegates/overview.md) to install a delegate.
- **CloudFormation template**: A JSON or YAML CloudFormation template that defines the AWS resources to provision.
* * *

## Provisioning modesDirect link to heading(provisioning-modes)

Harness supports two CloudFormation provisioning modes:
- : Provision infrastructure as a standalone task without deploying an application in the same flow.
- : Provision the target infrastructure and deploy your application to it in the same stage.

The pipeline steps are configured the same way for both modes. Choose the mode that matches your goal: use ad hoc provisioning to manage infrastructure on its own, and dynamic provisioning to provision and deploy in one stage.

Go to [Provisioning overview](../../../../continuous-delivery/use-continuous-delivery/provision-infrastructure/provisioning-overview.md) to understand Harness provisioning concepts and use cases.

### Ad hoc provisioningDirect link to heading(a-d-hoc-provisioning)

Ad hoc provisioning lets you provision infrastructure as a standalone workflow without deploying an application in the same flow. This mode is useful to create test environments, set up shared resources, or make infrastructure changes independently of application deployments.

For ad hoc provisioning, add the CloudFormation Create Stack step to the **Execution** section of a CD Deploy stage. The step provisions your resources when the stage runs.

Example use cases:
- Provision a shared AWS VPC, subnets, and security groups that other pipelines consume.
- Stand up a temporary test environment for validation, then destroy it in a later step.
- Run a one-time infrastructure change defined in a CloudFormation template.

### Dynamic provisioningDirect link to heading(dynamic-provisioning)

For dynamic provisioning, add the CloudFormation Create Stack step to the **Environment** section of a CD Deploy stage and map the CloudFormation stack outputs to the Infrastructure Definition. Harness then deploys your application to the provisioned infrastructure in the same stage.
- Provision an AWS EC2 instance and deploy your application to it in a single pipeline.
- Create ephemeral AWS resources per pull request, deploy to them, and tear them down afterward.

Go to [Provision target deployment infrastructure dynamically with CloudFormation](../../../../continuous-delivery/use-continuous-delivery/provision-infrastructure/cloudformation-infra/provision-target-deployment-infra-dynamically-with-cloud-formation.md) for detailed steps on configuring dynamic provisioning.
* * *

## CloudFormation stepsDirect link to heading(cloudformation-steps)

Harness provides the following CloudFormation steps for your CD pipelines:
- **CloudFormation Create Stack**: Provisions AWS resources using a CloudFormation template. Go to [Provision with the CloudFormation Create Stack step](../../../../continuous-delivery/use-continuous-delivery/provision-infrastructure/cloudformation-infra/provision-with-the-cloud-formation-create-stack-step.md) to configure the Create Stack step.
- **CloudFormation Delete Stack**: Deletes a CloudFormation stack to clean up provisioned resources. Go to [Remove provisioned infrastructure with the CloudFormation Delete step](../../../../continuous-delivery/use-continuous-delivery/provision-infrastructure/cloudformation-infra/remove-provisioned-infra-with-the-cloud-formation-delete-step.md) to configure the Delete Stack step.
- **CloudFormation Rollback Stack**: Rolls back a CloudFormation stack to the last successfully provisioned version. Go to [Rollback provisioned infrastructure with the CloudFormation Rollback step](../../../../continuous-delivery/use-continuous-delivery/provision-infrastructure/cloudformation-infra/rollback-provisioned-infra-with-the-cloud-formation-rollback-step.md) to configure the Rollback step.
* * *

## Pipeline examplesDirect link to heading(pipeline-examples)

The following examples show complete pipeline YAML for ad hoc provisioning and dynamic provisioning using CloudFormation.

### Ad hoc provisioning exampleDirect link to heading(a-d-hoc-provisioning-example)

This example provisions infrastructure using CloudFormation without deploying an application. The CloudFormation Create Stack step is in the **Execution** section of the stage.

Ad hoc provisioning pipeline YAML

### Dynamic provisioning exampleDirect link to heading(dynamic-provisioning-example)

This example provisions infrastructure using CloudFormation in the **Environment** section. CloudFormation stack outputs are accessible in execution steps. The application is then deployed to the provisioned infrastructure in the **Execution** section.

**CloudFormation dynamic provisioning limitations**

CloudFormation does **not** automatically map stack outputs to infrastructure definition fields \(unlike AWS CDK\). Infrastructure definitions must be pre-configured in the environment. CloudFormation outputs are accessible in execution steps via expressions.

Dynamic provisioning pipeline YAML
* * *

## Next stepsDirect link to heading(next-steps)
- [Provision target deployment infrastructure dynamically with CloudFormation](../../../../continuous-delivery/use-continuous-delivery/provision-infrastructure/cloudformation-infra/provision-target-deployment-infra-dynamically-with-cloud-formation.md): Configure dynamic provisioning to create infrastructure at runtime.
- [Kubernetes deployments](../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/kubernetes/kubernetes-deployments-overview.md): Deploy applications to Kubernetes infrastructure provisioned with CloudFormation.
- [Provisioning overview](../../../../continuous-delivery/use-continuous-delivery/provision-infrastructure/provisioning-overview.md): Understand Harness provisioning concepts across all cloud providers.

| [Previous CloudFormation](../../../../continuous-delivery/use-continuous-delivery/provision-infrastructure/cloudformation-infra.md) | [Next Provision Infrastructure Dynamically](../../../../continuous-delivery/use-continuous-delivery/provision-infrastructure/cloudformation-infra/provision-target-deployment-infra-dynamically-with-cloud-formation.md) |

Last updated 4 days ago

Was this helpful?
```