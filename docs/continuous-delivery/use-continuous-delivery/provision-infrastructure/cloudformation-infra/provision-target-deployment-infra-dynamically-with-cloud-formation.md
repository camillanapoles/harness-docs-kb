---
title: "provision-target-deployment-infra-dynamically-with-cloud-formation"
path: /continuous-delivery/use-continuous-delivery/provision-infrastructure/cloudformation-infra/provision-target-deployment-infra-dynamically-with-cloud-formation.md
depth: 4
in_degree: 2
out_degree: 30
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to using the CloudFormation Create Stack step in a CD stage's Environment settings.
- How to with a template, parameters, capabilities, and tags.
- How to so Harness can deploy to the provisioned infrastructure.
- How to use the to roll back to the last successfully provisioned stack.
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Harness account with Continuous Delivery enabled**: You need **Continuous Delivery** under **Deployments** in Harness. Go to [Getting started with Harness Platform](../../../../harness-platform/new-to-harness-platform/get-started.md) to access or create a Harness account.
**Contact Harness support**
If Continuous Delivery does not appear, contact your account administrator or [Harness Support](mailto:support@harness.io).
<details>
<summary>Menu</summary>

- **Pipeline and Environment permissions**: View and Create/Edit permissions on Environments, Create/Edit on Pipelines, and View on Connectors. Go to [RBAC in Harness](../../../../harness-platform/use-harness-platform/platform-access-control.md) to configure permissions.
- **AWS account**: Access to create CloudFormation stacks and provision target resources \(EC2, EKS, ECS, Lambda, etc.\). Go to [AWS CloudFormation service role](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-iam-servicerole.md) to configure IAM roles for CloudFormation.
- **CloudFormation template knowledge**: Basic understanding of CloudFormation template structure, Outputs section, and Parameters. Go to [AWS CloudFormation template anatomy](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/template-anatomy.md) to review the template structure.
- **Existing pipeline and environment**: A CD pipeline with an environment configured. Go to [Create pipelines](../../../../harness-platform/use-harness-platform/pipelines/add-a-stage.md) and [Environments overview](../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/environments/environment-overview.md) to set up the required pipeline and environment.
- **Deployment type knowledge**: Dynamic provisioning configuration varies by deployment type. Choose your deployment type below and review its specific requirements:
 - [Kubernetes infrastructure](../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/kubernetes/define-your-kubernetes-target-infrastructure.md): Also used for Helm, Native Helm, and Kustomize
 - [Azure Web Apps](../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/azure/azure-web-apps-tutorial.md)
 - [AWS ASG](../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/aws/asg/asg-tutorial.md)
 - [AWS ECS](../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/aws/ecs/ecs-deployment-tutorial.md)
 - [AWS Lambda](../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/aws/aws-lambda-deployments.md)
 - [Spot Elastigroup](../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/aws/spot/spot-deployment.md)
 - [Serverless.com framework for AWS Lambda](../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless.md)
 - [Tanzu Application Services](../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/tanzu/tanzu-app-services-quickstart.md)
 - [VM deployments using SSH](../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/traditional/ssh-ng.md)
 - [Windows VM deployments using WinRM](../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/traditional/win-rm-tutorial.md)
* * *

</details>


## Provision target infrastructure dynamicallyDirect link to heading(provision-target-infrastructure-dynamically)

When you enable dynamic provisioning in a CD Deploy stage's **Environment** settings, Harness automatically adds the necessary CloudFormation steps to your pipeline. These steps appear in the pipeline editor under the **Environment** tab. Go to the **Environment** section of your stage to view and configure them.

The automatically-added steps include:
- **Create Stack step**: Connects to your CloudFormation template repository and creates your stack.
- **Manual Approval step**: Optional approval gate between Create Stack and Delete Stack steps. You can remove this step or configure it. Go to [Using manual approval steps in CD stages](../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/cd-steps/approvals/using-harness-approval-steps-in-cd-stages.md) or [Using Jira and ServiceNow approval steps](../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/cd-steps/approvals/using-jira-and-service-now-approval-steps-in-cd-stages.md) to use Jira or ServiceNow approvals.
- **Delete Stack step**: Removes resources provisioned by the Create Stack step. The Delete Stack step is optional. You can configure whether to delete the stack after deployment, keep it for subsequent deployments, or delete it only on pipeline failure.

**CloudFormation timing**

CloudFormation stack creation can take 10-30 minutes depending on the resources being provisioned. Monitor progress in the pipeline execution console under the Create Stack step logs. Harness waits for the stack to reach CREATE\_COMPLETE status before proceeding to the deployment steps.
* * *

### Configure the Create Stack stepDirect link to heading(configure-the-create-stack-step)

You use the **Create Stack** step in the **Environment** section of a CD stage to perform dynamic provisioning. The step provisions target infrastructure at runtime and maps CloudFormation outputs to your stage's Infrastructure Definition settings.

Go to [Provision with the CloudFormation Create Stack step](../../../../continuous-delivery/use-continuous-delivery/provision-infrastructure/cloudformation-infra/provision-with-the-cloud-formation-create-stack-step.md) to configure the Create Stack step.
* * *

### Add an AWS ConnectorDirect link to heading(add-an-aws-connector)

Add or select a Harness [AWS Connector](../../../../harness-platform/use-harness-platform/connectors/cloud-providers/add-aws-connector/aws-connector-settings-reference.md) in the Create Stack step. The connector includes the credentials needed to create CloudFormation stacks and provision target resources.

The AWS Connector requires IAM permissions to create CloudFormation stacks and provision target resources \(EC2, EKS, ECS, etc.\). Go to [AWS Connector settings reference](../../../../harness-platform/use-harness-platform/connectors/cloud-providers/add-aws-connector/aws-connector-settings-reference.md) to review required IAM permissions.

For example, to give full access to create and manage EKS clusters, you could use a policy like this:

The credentials must include the `ec2:DescribeRegions` policy. This is required by default. It can be made optional with the feature flag `CDS_AWS_DESCRIBE_REGIONS_OPTIONAL`. Go to to configure this setting.

Harness delegates execute CloudFormation operations. Ensure your delegate has network access to AWS and the AWS CLI installed. Go to [Delegate overview](../../../../docs/platform/delegates/delegate-concepts/delegate-overview.md) to install and configure a delegate.
* * *

### Select a regionDirect link to heading(select-a-region)

Select the AWS region where you want to provision resources in the **Region** field.
* * *

### Add your CloudFormation templateDirect link to heading(add-your-cloudformation-template)

You can add your CloudFormation template in the following ways:
- **Inline**: Enter the template directly in the **Template File** field. You can use CloudFormation-compliant JSON or YAML.
- **AWS S3**: Enter the URL of the S3 bucket containing the template file. This can be a public or private URL. If you use a private URL, the AWS credentials in the **AWS Connector** setting authenticate the request. Ensure the credentials include the **AmazonS3ReadOnlyAccess** policy and the `ec2:DescribeRegions` policy described in [AWS Connector settings reference](../../../../harness-platform/use-harness-platform/connectors/cloud-providers/add-aws-connector/aws-connector-settings-reference.md). The `ec2:DescribeRegions` policy is required by default. Go to to make this policy optional.
- **Remote**: Select a Git repository where your template is located. Add or select a Harness Git Connector for the repository. Go to [Code Repo Connectors](../../../../docs/platform/connectors/code-repositories/connect-to-code-repo.md) to add a connector.

**Expression and secret support in templates**

You can use Harness expressions and secrets in templates for dynamic values. They resolve at runtime. Go to [Add text secrets](../../../../harness-platform/use-harness-platform/secrets/add-use-text-secrets.md) and [Harness expressions](../../../../harness-platform/use-harness-platform/variables-and-expressions/harness-variables.md) to use expressions and secrets in templates.
* * *

### Name your stackDirect link to heading(name-your-stack)

Enter a name for the CloudFormation stack Harness will create in the **Stack Name** field.

This is the same as the `--stack-name` option in the AWS CloudFormation CLI `create-stack` command:
* * *

### CloudFormation parameter filesDirect link to heading(cloudformation-parameter-files)

You can use CloudFormation parameter files to specify input parameters for the stack.

This is the same as using the AWS CloudFormation CLI `create-stack` option `--parameters` with a JSON parameters file:

Example JSON parameter file:

To add parameter files:
1. In **CloudFormation Parameter Files**, click **Add**.
2. In **Parameter File Connector**, select your Git platform, then select or add a Git Connector. Go to [Code Repo Connectors](../../../../docs/platform/connectors/code-repositories/connect-to-code-repo.md) to add a Git connector. For AWS S3, go to [Add an AWS Connector](../../../../harness-platform/use-harness-platform/connectors/cloud-providers/add-aws-connector.md) to add an AWS connector.
3. In **Parameter File Details**, enter the following:
  - **Identifier**: Enter an Identifier for the file. This name indicates what the parameters are for.
  - **Repo Name**: If the Git Connector does not have the repository path, enter it here.
  - **Git Fetch Type**: Select **Latest from Branch** or use a Git commit ID or tag.
  - **Parameter File Details**: Enter the path to the file from the root of the repository. To add multiple files, click **Add Path File**.

**Encrypted text secrets and expressions in parameter files**

Harness expressions and secrets are supported in parameter files and **Parameter File Details** settings. They resolve at runtime. Go to [Add text secrets](../../../../harness-platform/use-harness-platform/secrets/add-use-text-secrets.md) to use secrets in parameter files.
* * *

### CloudFormation parameters overridesDirect link to heading(cloudformation-parameters-overrides)

You can override parameters added in **Parameter File Details**.

In **CloudFormation Parameters Overrides**, click **Specify Inline Parameters**.

Click **Retrieve Names from template** to retrieve the parameters from the JSON file. You can also manually enter the names and values.

For each parameter you want to override, enter a new value in **Value**.

Harness text secrets are supported. Go to [Add text secrets](../../../../harness-platform/use-harness-platform/secrets/add-use-text-secrets.md) to use secrets in overrides.
* * *

### Specify the IAM role ARNDirect link to heading(specify-the-iam-role-arn)

Enter the AWS Role ARN to use when creating the stack in the **Role ARN** field. Use an existing AWS Identity and Access Management \(IAM\) service role that CloudFormation can assume.

This is the same as the role you would use when creating a stack using the AWS console [Permissions](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/cfn-console-create-stack.md#configure-stack-options) setting or CLI.

Go to [AWS CloudFormation service role](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-iam-servicerole.md) to configure the IAM service role.
* * *

### Specify capabilitiesDirect link to heading(specify-capabilities)

To acknowledge the capabilities in the CloudFormation template, click in **Specify Capabilities** and select capabilities.

This acknowledges that the template contains certain capabilities \(for example, `CAPABILITY_AUTO_EXPAND`\), giving AWS CloudFormation the specified capabilities before it creates the stack. This is the same as using the `--capabilities` option in the `aws cloudformation create-stack` CLI command. Go to [AWS CloudFormation create-stack](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/create-stack.md) to review CLI options.
* * *

### TagsDirect link to heading(tags)

Tags are arbitrary key-value pairs that can be used to identify your stack for purposes such as cost allocation.

A **Key** consists of any alphanumeric characters or spaces. Tag keys can be up to 127 characters long.

A **Value** consists of any alphanumeric characters or spaces. Tag values can be up to 255 characters long.

Enter the tags in JSON or YAML \(lowercase is required\).

JSON example:

YAML example:

Harness supports [CloudFormation-compliant JSON or YAML for tags](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-resource-tags.md).
* * *

### Configure stack status checksDirect link to heading(configure-stack-status-checks)

In **Continue Based on Stack Statuses**, you can add the stack states that allow provisioning to continue.

Harness checks if the stack is in `ROLLBACK_COMPLETE` state before deployment. If the stack is in `ROLLBACK_COMPLETE`, Harness deletes the stack and then triggers the deployment. This prevents conflicts with existing failed stacks. Deleting the stack removes any partially-created resources and allows a clean stack creation.

CloudFormation Create Stack YAML example
* * *

## Advanced settingsDirect link to heading(advanced-settings)

Configure advanced step options:
- [Delegate Selector](../../../../harness-platform/use-harness-platform/delegates/delegate/manage-delegates/select-delegates-with-selectors.md)
- [Conditional Execution](../../../../harness-platform/use-harness-platform/pipelines/step-skip-condition-settings.md)
- [Failure Strategy](../../../../harness-platform/use-harness-platform/pipelines/failure-handling/define-a-failure-strategy-on-stages-and-steps.md)
- [Looping Strategy](../../../../harness-platform/use-harness-platform/pipelines/looping-strategies/looping-strategies-matrix-repeat-and-parallelism.md)
- [Policy Enforcement](../../../../harness-platform/use-harness-platform/governance/policy-as-code/harness-governance-overview.md)
* * *

## Map CloudFormation outputs to infrastructure settingsDirect link to heading(map-cloudformation-outputs-to-infrastructure-settings)

Now that the Create Stack step is configured in **Dynamic provisioning**, Harness provisions the infrastructure defined in your CloudFormation template.

There are two provisioning use cases:
1. **Provisioning supporting resources**: If you are provisioning a resource in your deployment infrastructure that is not the deployment target \(such as an AWS secret or IAM role\), define the deployment target in **Infrastructure Definition** as usual.
2. **Provisioning the deployment target**: If you will deploy directly into the provisioned resource as part of the deployment target \(such as an EKS cluster or VPC\), you need to map CloudFormation outputs to the required **Infrastructure Definition** settings so Harness can target and deploy to the provisioned infrastructure.

This section covers use case 2: provisioning the deployment target.

The required Infrastructure Definition settings are specific CloudFormation template outputs. Which settings are required depends on the type of target infrastructure you are provisioning. For example, a platform-agnostic Kubernetes cluster infrastructure only requires the target namespace in the target cluster.

To map CloudFormation template outputs to Infrastructure Definition settings:
1. Ensure your CloudFormation template defines the required outputs in the Outputs section. To find output names, open your CloudFormation template and locate the Outputs section. Each output key can be referenced in the mapping expression.
2. In the **Infrastructure Definition** setting that requires a value from your template output, select **Expression**.
3. Enter a Harness expression that references the output. The expression format is:
`<+infrastructureDefinition.provisioner.steps.[Create Stack step Id].output.[output name]>`
You can find the Create Stack step ID in the step settings:
For example, for a Kubernetes deployment, you need to map the `namespace` output to the **Namespace** setting in Infrastructure Definition. For a Create Stack step with the ID **create123** and an output named **namespace**, the expression is:
`<+infrastructureDefinition.provisioner.steps.create123.output.namespace>`

Now Harness has the provisioned target infrastructure configured and will deploy to the dynamically-created infrastructure.
* * *

## Approval stepDirect link to heading(approval-step)

By default, Harness adds a Manual Approval step between the Create Stack and Delete Stack steps. You can remove this step or configure it. Go to [Using manual approval steps in CD stages](../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/cd-steps/approvals/using-harness-approval-steps-in-cd-stages.md) to configure the approval step.

You can also use other approval step types. Go to [Using Jira and ServiceNow approval steps](../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/cd-steps/approvals/using-jira-and-service-now-approval-steps-in-cd-stages.md) to configure Jira or ServiceNow approvals.

The AWS Connector credentials must include the `ec2:DescribeRegions` policy. This is required by default. It can be made optional with the feature flag `CDS_AWS_DESCRIBE_REGIONS_OPTIONAL`. Go to to configure this setting.
* * *

## CloudFormation Rollback Stack stepDirect link to heading(cloudformation-rollback-stack-step)

The CloudFormation Rollback Stack step is automatically added to the **Rollback** section of your stage. This automatic addition applies only when you configure the Create Stack step as part of dynamic provisioning. For a CloudFormation Create Stack step configured outside dynamic provisioning, add the Rollback Stack step manually. Go to [CloudFormation Rollback step](../../../../continuous-delivery/use-continuous-delivery/provision-infrastructure/cloudformation-infra/rollback-provisioned-infra-with-the-cloud-formation-rollback-step.md) for rollback configuration details.

When rollback happens, Harness runs the last successfully provisioned version of the stack. The "last successfully provisioned version" means the most recent CloudFormation stack that reached CREATE\_COMPLETE or UPDATE\_COMPLETE status in a previous successful pipeline execution. If this is the first deployment and no previous successful version exists, rollback deletes the stack.

In the **CloudFormation Rollback Stack** step, in **Provisioner Identifier**, enter the same provisioner identifier you used in the Create Stack step.

The **Provisioner Identifier** is a unique name you assign to the Create Stack step. This identifier links the Create Stack, Rollback Stack, and Delete Stack steps together. You can find it in the Create Stack step's **Advanced** section under **Provisioner Identifier**.

Harness determines what to rollback using a combination of `Provisioner Identifier + Harness account id + Harness org id + Harness project id`.

If you have made these settings expressions, Harness uses the values it obtains at runtime when it evaluates the expression.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

Stack name already exists error when creating CloudFormation stack in Harness CD

Ensure the stack name is unique or delete the existing stack. Use the Continue Based on Stack Statuses setting to configure how Harness handles existing stacks.

Permission denied errors when creating AWS resources with CloudFormation in Harness CD

Verify the AWS Connector credentials include required IAM permissions for CloudFormation and target resources. Check the CloudFormation service role ARN has sufficient permissions.

CloudFormation template validation failure in Harness pipeline

Validate your CloudFormation template syntax using the AWS CloudFormation console or CLI. Ensure all required parameters are provided and resource references are correct.

Output mapping expression error in Infrastructure Definition for CloudFormation

Verify the output name exists in your CloudFormation template Outputs section. Ensure the Create Stack step ID in the expression matches the actual step ID. Check that the stack reached CREATE\_COMPLETE status before the expression is evaluated.

CloudFormation rollback step fails in Harness CD pipeline

Verify the Provisioner Identifier in the Rollback Stack step matches the Create Stack step. Check that a previous successful stack version exists. Review CloudFormation stack events in the AWS console for detailed error messages.
* * *

## Next stepsDirect link to heading(next-steps)
- [CloudFormation provisioning](../../../../continuous-delivery/use-continuous-delivery/provision-infrastructure/cloudformation-infra/cloud-formation-provisioning-with-harness.md): Understand CloudFormation provisioning modes and capabilities in Harness.
- [CloudFormation Delete Stack step](../../../../continuous-delivery/use-continuous-delivery/provision-infrastructure/cloudformation-infra/remove-provisioned-infra-with-the-cloud-formation-delete-step.md): Clean up provisioned stacks after testing or deployment.
- [Provision with Terraform](../../../../continuous-delivery/use-continuous-delivery/provision-infrastructure/terraform-infra/terraform-provisioning-with-harness.md): Use Terraform as an alternative infrastructure provisioner.

| [Previous CloudFormation Provisioning](../../../../continuous-delivery/use-continuous-delivery/provision-infrastructure/cloudformation-infra/cloud-formation-provisioning-with-harness.md) | [Next CloudFormation Create Stack Step](../../../../continuous-delivery/use-continuous-delivery/provision-infrastructure/cloudformation-infra/provision-with-the-cloud-formation-create-stack-step.md) |

Last updated 20 hours ago

Was this helpful?
```
{
   "Version": "2012-10-17",
   "Statement": [
     {
       "Effect": "Allow",
       "Action": [
         "autoscaling:*",
         "cloudformation:*",
         "ec2:*",
         "eks:*",
         "iam:*",
         "ssm:*"
       ],
       "Resource": "*"
     }
   ]
 }
```
```bash
aws cloudformation create-stack --stack-name test --template-body file://eks.yml
```
```bash
aws cloudformation create-stack --stackname startmyinstance
--template-body file:///some/local/path/templates/startmyinstance.json
--parameters https://your-bucket-name.s3.amazonaws.com/params/startmyinstance-parameters.json
```
```
[
 {
  "ParameterKey": "KeyPairName",
  "ParameterValue": "MyKey"
 },
 {
  "ParameterKey": "InstanceType",
  "ParameterValue": "m1.micro"
 }
]
```
```
{
 "Key" : String,
 "Value" : String
}
```
```
- step:
  type: CreateStack
  name: Provision EC2 Infrastructure
  identifier: ProvisionEC2
  spec:
   provisionerIdentifier: cfn_dynamic
   configuration:
    connectorRef: account.aws_connector
    region: us-east-1
    templateFile:
     type: S3Url
     spec:
      connectorRef: account.aws_connector
      region: us-east-1
      urls:
       - https://s3.amazonaws.com/my-bucket/ec2-template.yaml
    stackName: harness-dynamic-stack-<+pipeline.sequenceId>
    parameterFiles:
     - type: S3Url
      spec:
       connectorRef: account.aws_connector
       region: us-east-1
       urls:
        - https://s3.amazonaws.com/my-bucket/parameters.json
    capabilities:
     - CAPABILITY_NAMED_IAM
    tags:
     - key: Environment
      value: Production
     - key: ManagedBy
      value: Harness
  timeout: 10m
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Use CloudFormation in Harness CD pipelines to provision target deployment infrastructure dynamically during pipeline execution. Dynamic provisioning means Harness automatically creates the infrastructure your application needs before deploying to it. This guide shows you how to configure the CloudFormation Create Stack step to provision infrastructure, map outputs to your deployment targets, and set up automatic rollback.

**Dynamic provisioning scope**

Dynamic provisioning is limited to what is available in the target environment. For example, cloud-agnostic Kubernetes Cluster Connectors \(connectors that work with any Kubernetes cluster regardless of cloud provider\) require an existing cluster, so you cannot provision a new cluster. However, you can provision a namespace within an existing cluster.