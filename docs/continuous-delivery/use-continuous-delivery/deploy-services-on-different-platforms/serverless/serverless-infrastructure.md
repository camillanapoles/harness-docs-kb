---
title: "Install Node.js and npm on the Red Hat UBI image"
path: /continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless/serverless-infrastructure.md
depth: 4
in_degree: 7
out_degree: 17
images_b64: 2
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to create an AWS user with the permissions that Serverless deployments need
- How to use AWS IAM roles for service accounts \(IRSA\) with the Harness AWS connector
- How to define pre-existing or dynamically provisioned infrastructure
- How to install a delegate, and Serverless on it, for non-containerized steps
- How Harness authenticates containerized steps with AWS
* * *

## Before you beginDirect link to heading(before-you-begin)
- An AWS account. Serverless deployments require an AWS user with set permissions. Go to to create one.
- **Non-containerized steps:** A Harness Delegate with Serverless installed. The Harness Delegate is a worker process that performs all deployment tasks. Typically, you install a Kubernetes delegate in your own cluster. The cluster can be on a cloud platform, or local in minikube with Docker Desktop. The install steps are the same. The delegate pods must have Serverless installed. Go to for the script.
- **Containerized steps:** A Kubernetes cluster and namespace where each container runs. Each containerized step runs in a Kubernetes cluster you provide.
- A [Serverless service](../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless/serverless-services.md) in the Deploy stage.
* * *

## Create an AWS userDirect link to heading(create-an-aws-user)

Serverless deployments need an AWS user with the permissions described in [AWS Credentials](https://www.serverless.com/framework/docs/providers/aws/guide/credentials) from Serverless.com. To create the AWS user:
1. Log in to your AWS account and go to the Identity and Access Management \(IAM\) page.
2. Click **Users**, and then **Add user**.
3. Enter a name. Enable **Programmatic access** by selecting the checkbox.
4. Click **Next** to go to the **Permissions** page.
5. Select one of these permission options:
  - **Full Admin Access:** Click **Attach existing policies directly**. Search for and select **AdministratorAccess**, and then click **Next: Review**. Verify the settings and click **Create user**.
  - **Limited Access:** Click **Create policy**. Select the **JSON** tab, and add the JSON from the [Serverless gist](https://gist.github.com/ServerlessBot/7618156b8671840a539f405dea2704c8) IAMCredentials.json. The JSON is also included in the next section.
6. View and copy the API key and secret to a temporary place. You need them when you set up the Harness AWS connector.

IAMCredentials.json

Only a custom S3 bucket needs the `s3:GetBucketLocation` action.

**AWS OIDC connectors**

Serverless V2 deployments support AWS OIDC connectors with delegate version `857xx` or later.
* * *

## Use AWS IRSA for Harness AWS connector credentialsDirect link to heading(use-aws-irsa-for-harness-aws-connector-credentials)

The **Use IRSA** option lets the Harness Kubernetes delegate in AWS EKS use an IAM role for authenticated requests to resources. You also need this option if the delegate uses IRSA on an EKS cluster with an OIDC provider.

Harness tested this setup only on clusters created with eksctl. If you create the cluster another way, such as with Terraform or CloudFormation, you might hit unknown issues.

By default, the Harness Kubernetes delegate uses a ClusterRoleBinding to the **default** service account. With this option, you can instead use AWS [IAM roles for service accounts \(IRSA\)](https://docs.aws.amazon.com/eks/latest/userguide/iam-roles-for-service-accounts.md). IRSA links a specific IAM role to the service account of the delegate.
1. Verify your firewall policy and make sure to allowlist all AWS endpoints for the services you use. For more details, go to [view AWS service endpoints](https://docs.aws.amazon.com/general/latest/gr/rande.md#view-service-endpoints).
2. Modify your delegate YAML, as described in the next section.

Configure delegate YAML for IRSA

To configure the delegate YAML for IRSA:
1. Create the IAM role with the policies you want the Delegate to use. The policies you select depend on what AWS resources you are deploying via the delegate.
2. In the cluster where you will install the delegate, create a service account and attach the IAM role to it. This example creates a service account and attaches the IAM policy to it:
3. In Harness, download the Harness Kubernetes delegate YAML file. For instructions, go to [Install a Kubernetes delegate](../../../../harness-platform/troubleshooting-and-resources/tutorials/install-delegate.md).
4. Open the delegate YAML file in a text editor.
5. Add the service account with access to IAM role to the delegate YAML. There are two sections in the Delegate YAML that you must update:
  1. Update the `ClusterRoleBinding`. Replace the subject name `default` with the name of the service account that has the IAM role, for example:
  2. Add `serviceAccountName` to `Deployment.template.spec`. For example:
For legacy delegate, add `serviceAccountName` to the Statefulset spec.
6. Save the delegate YAML file.
7. If you have not already installed the delegate, [Install the Kubernetes delegate](../../../../harness-platform/troubleshooting-and-resources/tutorials/install-delegate.md) in your EKS cluster and register the delegate with Harness. When you install the delegate in the cluster, it uses the service account you added. EKS adds the environment variables `AWS_ROLE_ARN` and `AWS_WEB_IDENTITY_TOKEN_FILE` automatically.
* * *

## Install a delegateDirect link to heading(install-a-delegate)

The delegate is a worker process that performs the deployment operations. These steps install a Harness Kubernetes delegate in a Kubernetes cluster.
1. In **Delegates Setup**, select **Install new Delegate**. The delegate wizard appears.
2. In the **New Delegate** dialog, in **Select where you want to install your Delegate**, select **Kubernetes**.
3. In **Install your Delegate**, select **Kubernetes Manifest**.
4. Enter a delegate name.
  - Delegate names must be unique within a namespace and should be unique in your cluster.
  - A valid name includes only lowercase letters and does not start or end with a number.
  - You can use the dash character \("-"\) as a separator between letters.
5. In a terminal, run this cURL command to copy the Kubernetes YAML file to the install location:
1. Open the `harness-delegate.yaml` file. Find and set these placeholder values:

**Value**

**Description**

`PUT_YOUR_DELEGATE_NAME`

Name of the delegate.

`PUT_YOUR_ACCOUNT_ID`

Harness account ID.

`PUT_YOUR_MANAGER_ENDPOINT`

URL of your cluster. Go to the following table of Harness clusters and endpoints.

`PUT_YOUR_DELEGATE_TOKEN`

Delegate token. To find it, go to **Account Settings** > **Account Resources**, select **Delegate**, and select **Tokens**. For more information on how to add your delegate token to the harness-delegate.yaml file, go to [Secure delegates with tokens](../../../../harness-platform/use-harness-platform/delegates/delegate/secure-delegates/secure-delegates-with-tokens.md).

Your Harness manager endpoint depends on your Harness SaaS cluster location. Use this table to find the Harness manager endpoint in your Harness SaaS cluster.

**Harness cluster location**

**Harness Manager endpoint**

SaaS prod-1

https://app.harness.io

SaaS prod-2

https://app.harness.io/gratis

SaaS prod-3

https://app3.harness.io
1. Install the delegate with this command:

A successful install gives output like this:
1. Select **Verify** to make sure that the delegate is installed properly.
* * *

## Install Serverless on the delegateDirect link to heading(install-serverless-on-the-delegate)

For non-containerized execution, you need to edit the delegate YAML to install Serverless when the delegate pods are created. To install Serverless on the delegate:
1. Open the delegate YAML in a text editor.
2. Locate the Environment variable `INIT_SCRIPT` in the `StatefulSet` \(Legacy Delegate\) or `Deployment` \(Harness Delegate\) object:
3. Replace the value with a Serverless install script \(the Harness Delegate uses the Red Hat Universal Base Image \(UBI\)\).
This example uses microdnf and npm:
This example uses yum and npm:

If the delegate OS does not support `apt` \(Red Hat Linux\), you can edit this script to install `npm`. The rest of the code should remain the same. If you are using Harness Delegate, the base image is Red Hat UBI. Save the YAML file as **harness-delegate.yml**.
* * *

## Define the environmentDirect link to heading(define-the-environment)

You define the target infrastructure in the **Environment** settings of the pipeline stage. You can define an environment separately and select it in the stage, or create it in the **Environment** tab of the stage.

You can specify the target infrastructure in two ways:
- **Pre-existing:** The target infrastructure already exists and you need to provide the required settings.
- **Dynamically provisioned:** The target infrastructure is dynamically provisioned on-the-fly as part of the deployment process.

For details on Harness provisioning, go to [Provisioning overview](../../../../continuous-delivery/use-continuous-delivery/provision-infrastructure/provisioning-overview.md).
* * *

## Pre-existing infrastructureDirect link to heading(pre-existing-infrastructure)

These steps add an AWS connector that connects Harness to your Lambda service. To define the pre-existing infrastructure:
1. In **Infrastructure**, select the option to add an AWS Connector.
2. In **Infrastructure Details**, in **Specify your environment**, click **New Environment**. As with a service, you can create a new environment or select an existing one.
3. In **New Environment**, enter a name, select **Pre-Production**, and click **Save**. The new environment appears.
4. In **Infrastructure Definition**, click **AWS**.
5. In **Amazon Web Services Details**, click **Connector**.
6. In **Create or Select an Existing Connector**, click **New Connector**.
7. Enter these values and click **Save and Continue**.
  - **Name:** `AWS Serverless`
  - **Credentials:** `AWS Access Key`. Enter the AWS access key for the AWS user you created in .
  - Enter the secret key as a [Harness Text Secret](../../../../harness-platform/use-harness-platform/secrets/add-use-text-secrets.md). The Harness Delegate uses these credentials to authenticate Harness with AWS at deployment runtime.
  - **Delegates Setup:** `Only use Delegates with all of the following tags`.
  - Select the delegate you added earlier.
8. The **Connection Test** verifies the connection. Click **Finish**.
9. Back in **Amazon Web Services Details**, in **Region**, enter the region for your AWS Lambda service, such as **us-east-1**.
10. In **Stage**, enter the name of the stage in your service that you want to deploy to, such as **dev**. This is the same as the `--stage` option in the `serverless deploy` command.
![][img-1]
When you run the deployment, the logs use these settings. For example: `serverless deploy list --stage dev --region us-east-1`.
11. Click **Continue**. The **Execution** steps appear.
* * *

## Dynamically provisioned infrastructureDirect link to heading(dynamically-provisioned-infrastructure)

Harness supports several provisioner types, such as Terraform, CloudFormation, and Shell Script. Go to [Provision Infrastructure](../../../../continuous-delivery/use-continuous-delivery/provision-infrastructure.md) to see the available provisioners and set up provisioning.

To provision the target infrastructure dynamically, add dynamic provisioning to the stage. Then map the provisioner outputs to the infrastructure definition.

## Supported provisionersDirect link to heading(supported-provisioners)

Serverless Framework Lambda deployments support these provisioners:
- Terraform
- Terragrunt
- Terraform Cloud
- CloudFormation
- Shell Script

## Add dynamic provisioning to the stageDirect link to heading(add-dynamic-provisioning-to-the-stage)

To add dynamic provisioning to a Harness pipeline Deploy stage:
1. In a Harness Deploy stage, in **Environment**, enable the option **Provision your target infrastructure dynamically during the execution of your Pipeline**.
2. Select the type of provisioner that you want to use. Harness adds the provisioner steps that you need.
3. Set up the provisioner steps to run your provisioning scripts.

For each required step of the provisioner you selected, go to these topics:
<details>
<summary>Menu</summary>

- Terraform:
 - [Terraform Plan](../../../../continuous-delivery/use-continuous-delivery/provision-infrastructure/terraform-infra/run-a-terraform-plan-with-the-terraform-plan-step.md)
 - [Terraform Apply](../../../../continuous-delivery/use-continuous-delivery/provision-infrastructure/terraform-infra/run-a-terraform-plan-with-the-terraform-apply-step.md)
 - [Terraform Rollback](../../../../continuous-delivery/use-continuous-delivery/provision-infrastructure/terraform-infra/rollback-provisioned-infra-with-the-terraform-rollback-step.md). To display the Terraform Rollback step, toggle the **Rollback** setting.
- [Terragrunt](../../../../continuous-delivery/use-continuous-delivery/provision-infrastructure/terragrunt-howtos.md)
- [Terraform Cloud](../../../../continuous-delivery/use-continuous-delivery/provision-infrastructure/terraform-infra/terraform-cloud-deployments.md)
- CloudFormation:
 - [Create Stack](../../../../continuous-delivery/use-continuous-delivery/provision-infrastructure/cloudformation-infra/provision-with-the-cloud-formation-create-stack-step.md)
 - [Delete Stack](../../../../continuous-delivery/use-continuous-delivery/provision-infrastructure/cloudformation-infra/remove-provisioned-infra-with-the-cloud-formation-delete-step.md)
 - [Rollback Stack](../../../../continuous-delivery/use-continuous-delivery/provision-infrastructure/cloudformation-infra/rollback-provisioned-infra-with-the-cloud-formation-rollback-step.md). To display the Rollback Stack step, toggle the **Rollback** setting.
- [Shell Script](../../../../continuous-delivery/use-continuous-delivery/provision-infrastructure/shell-script-provisioning.md)

</details>


## Map the provisioner outputDirect link to heading(map-the-provisioner-output)

Next, map outputs from your script or template to settings in the infrastructure definition of the stage.
1. In the same CD Deploy stage where you enabled dynamic provisioning, select or create \(**New Infrastructure**\) a Harness infrastructure.
2. In the Harness infrastructure, in **Select Infrastructure Type**, select **AWS** if it is not already selected.
3. In **Amazon Web Services Details**, enable the option **Map Dynamically Provisioned Infrastructure**.
A **Provisioner** setting is added and configured as a runtime input.
4. Map the provisioning script/template outputs to the required infrastructure settings.

Harness needs details from your script to create the infrastructure. You supply them by mapping infrastructure definition settings to outputs from your template or script.

For Serverless Framework Lambda, map these settings to outputs:
- Region
- Stage

**Use the Expression option**

Ensure the **Region** and **Stage** settings are set to the **Expression** option.

This CloudFormation snippet creates the infrastructure for a Serverless Framework Lambda deployment. It includes the required outputs:

In the infrastructure definition, map each output to its setting with an expression in the format `<+provisioner.OUTPUT_NAME>`, such as `<+provisioner.region_name>`.

![][img-2]

Click to view full size image
* * *

## AWS authentication for containerized stepsDirect link to heading(aws-authentication-for-containerized-steps)

AWS authentication occurs in the Harness AWS connector of the Infrastructure Definition. It also occurs when the service artifact comes from AWS ECR or S3.

For infrastructure authentication, Harness passes two values from your AWS connectors into the containers as environment variables: the access key \(`PLUGIN_AWS_ACCESS_KEY`\) and the secret key \(`PLUGIN_AWS_SECRET_KEY`\). Harness does this when the containerized steps of the stage run.

The container images read the keys from these environment variables.
- For ECR artifacts, Harness passes in `PLUGINS_ECR_AWS_ACCESS_KEY` and `PLUGINS_ECR_AWS_SECRET_KEY` as environment variables.
- For S3 artifacts, Harness passes in `PLUGIN_S3_AWS_ACCESS_KEY` and `PLUGIN_S3_AWS_SECRET_KEY` as environment variables.

To use a Serverless Harness connector with a containerized step group, go to .
* * *

## Next stepsDirect link to heading(next-steps)
- Go to [Serverless deployment](../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless/serverless-deployment.md) to configure the execution steps.
- Go to [Step Library](../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless/step-library.md) to configure each Serverless step.

| [Previous Serverless services](../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless/serverless-services.md) | [Next Serverless deployment](../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless/serverless-deployment.md) |

Last updated 20 hours ago

Was this helpful?
```
{
 "Statement": [
  {
   "Action": [
    "apigateway:*",
    "cloudformation:CancelUpdateStack",
    "cloudformation:ContinueUpdateRollback",
    "cloudformation:CreateChangeSet",
    "cloudformation:CreateStack",
    "cloudformation:CreateUploadBucket",
    "cloudformation:DeleteStack",
    "cloudformation:DeleteChangeSet",
    "cloudformation:Describe*",
    "cloudformation:EstimateTemplateCost",
    "cloudformation:ExecuteChangeSet",
    "cloudformation:Get*",
    "cloudformation:List*",
    "cloudformation:UpdateStack",
    "cloudformation:UpdateTerminationProtection",
    "cloudformation:ValidateTemplate",
    "dynamodb:CreateTable",
    "dynamodb:DeleteTable",
    "dynamodb:DescribeTable",
    "dynamodb:DescribeTimeToLive",
    "dynamodb:UpdateTimeToLive",
    "ec2:AttachInternetGateway",
    "ec2:AuthorizeSecurityGroupIngress",
    "ec2:CreateInternetGateway",
    "ec2:CreateNetworkAcl",
    "ec2:CreateNetworkAclEntry",
    "ec2:CreateRouteTable",
    "ec2:CreateSecurityGroup",
    "ec2:CreateSubnet",
    "ec2:CreateTags",
    "ec2:CreateVpc",
    "ec2:DeleteInternetGateway",
    "ec2:DeleteNetworkAcl",
    "ec2:DeleteNetworkAclEntry",
    "ec2:DeleteRouteTable",
    "ec2:DeleteSecurityGroup",
    "ec2:DeleteSubnet",
    "ec2:DeleteVpc",
    "ec2:Describe*",
    "ec2:DetachInternetGateway",
    "ec2:ModifyVpcAttribute",
    "events:DeleteRule",
    "events:DescribeRule",
    "events:ListRuleNamesByTarget",
    "events:ListRules",
    "events:ListTargetsByRule",
    "events:PutRule",
    "events:PutTargets",
    "events:RemoveTargets",
    "iam:AttachRolePolicy",
    "iam:CreateRole",
    "iam:DeleteRole",
    "iam:DeleteRolePolicy",
    "iam:DetachRolePolicy",
    "iam:GetRole",
    "iam:PassRole",
    "iam:PutRolePolicy",
    "iam:TagRole",
    "iot:CreateTopicRule",
    "iot:DeleteTopicRule",
    "iot:DisableTopicRule",
    "iot:EnableTopicRule",
    "iot:ReplaceTopicRule",
    "kinesis:CreateStream",
    "kinesis:DeleteStream",
    "kinesis:DescribeStream",
    "lambda:*",
    "logs:CreateLogGroup",
    "logs:DeleteLogGroup",
    "logs:DescribeLogGroups",
    "logs:DescribeLogStreams",
    "logs:FilterLogEvents",
    "logs:GetLogEvents",
    "logs:PutSubscriptionFilter",
    "s3:GetBucketLocation",
    "s3:CreateBucket",
    "s3:DeleteBucket",
    "s3:DeleteBucketPolicy",
    "s3:DeleteObject",
    "s3:DeleteObjectVersion",
    "s3:GetObject",
    "s3:GetObjectVersion",
    "s3:ListAllMyBuckets",
    "s3:ListBucket",
    "s3:PutBucketNotification",
    "s3:PutBucketPolicy",
    "s3:PutBucketTagging",
    "s3:PutBucketWebsite",
    "s3:PutEncryptionConfiguration",
    "s3:PutObject",
    "sns:CreateTopic",
    "sns:DeleteTopic",
    "sns:GetSubscriptionAttributes",
    "sns:GetTopicAttributes",
    "sns:ListSubscriptions",
    "sns:ListSubscriptionsByTopic",
    "sns:ListTopics",
    "sns:SetSubscriptionAttributes",
    "sns:SetTopicAttributes",
    "sns:Subscribe",
    "sns:Unsubscribe",
    "states:CreateStateMachine",
    "states:DeleteStateMachine"
   ],
   "Effect": "Allow",
   "Resource": "*"
  }
 ],
 "Version": "2012-10-17"
}
```
```bash
eksctl create iamserviceaccount \
  --name=cdp-admin \
  --namespace=harness-delegate-ng \
  --cluster=test-eks \
  --attach-policy-arn=<policy-arn> \
  --approve \
  --override-existing-serviceaccounts \
  --region=us-east-1
```
```
---
apiVersion: rbac.authorization.k8s.io/v1beta1
kind: ClusterRoleBinding
metadata:
 name: harness-delegate-cluster-admin
subjects:
 - kind: ServiceAccount
  name: default      # Change to relevant service account name, such as myserviceaccount
  namespace: harness-delegate-ng
roleRef:
 kind: ClusterRole
 name: cluster-admin
 apiGroup: rbac.authorization.k8s.io
---
```
```
...
  spec:
   serviceAccountName: myserviceaccount # New line. Use the same service account name you used in the ClusterRole Binding.
   containers:
   - image: harness/delegate:latest
    imagePullPolicy: Always
    name: harness-delegate-instance
    ports:
     - containerPort: 8080
...
```
```bash
curl -LO https://raw.githubusercontent.com/harness/delegate-kubernetes-manifest/main/harness-delegate.yaml
```
```bash
kubectl apply -f harness-delegate.yaml
```
```
namespace/harness-delegate-ng unchanged
clusterrolebinding.rbac.authorization.k8s.io/harness-delegate-cluster-admin unchanged
secret/<DELEGATE_NAME>-account-token created
deployment.apps/<DELEGATE_NAME> created
service/delegate-service configured
role.rbac.authorization.k8s.io/upgrader-cronjob unchanged
rolebinding.rbac.authorization.k8s.io/upgrader-cronjob configured
serviceaccount/upgrader-cronjob-sa unchanged
secret/<DELEGATE_NAME>-upgrader-token created
configmap/<DELEGATE_NAME>-upgrader-config created
cronjob.batch/<DELEGATE_NAME>-upgrader-job created
```
```
...
  - name: INIT_SCRIPT
   value: ""
...
```
```bash
...
  - name: INIT_SCRIPT
  value: |-
    #!/bin/bash

    # Install Node.js and npm on the Red Hat UBI image using Microdnf
    microdnf install -y nodejs

    # Install the Serverless Framework using npm
    npm install -g serverless@2.50.0
...
```
# Install Node.js and npm on the Red Hat UBI image
yum install -y nodejs

```
AWSTemplateFormatVersion: "2010-09-09"
Description: CloudFormation template for provisioning Serverless Framework infrastructure

Parameters:
 StageName:
  Type: String
  Default: dev
  Description: The stage name for the Serverless deployment

Resources:
 ServerlessDeploymentBucket:
  Type: AWS::S3::Bucket
  Properties:
   BucketName: !Sub "${AWS::StackName}-deployment-bucket"
   AccessControl: Private

 ServerlessDeploymentApplication:
  Type: AWS::Serverless::Application
  Properties:
   Location:
    ApplicationId: arn:aws:serverlessrepo:us-east-1:112758395563:applications/awslabs/serverless-application-model
    SemanticVersion: 1.1.0
   Parameters:
    BucketName: !Ref ServerlessDeploymentBucket
    ObjectVersion: !Ref ServerlessDeploymentVersion
    AutoPublishAlias: !Ref StageName

 ServerlessDeploymentVersion:
  Type: AWS::S3::BucketVersioning
  Properties:
   BucketName: !Ref ServerlessDeploymentBucket

Outputs:
 region_name:
  Value: !Ref AWS::Region
  Description: AWS region where the Serverless Framework application is deployed

 stage_name:
  Value: !Ref StageName
  Description: The stage name for the Serverless deployment
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The infrastructure definition for a Serverless Lambda stage tells Harness which AWS account, region, and stage to deploy to. Harness also needs AWS permissions, a delegate, and a cluster to run the Serverless steps.

<!-- BASE64_IMAGES_START -->
[img-1]: data:image/png;base64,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
[img-2]: data:image/png;base64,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
