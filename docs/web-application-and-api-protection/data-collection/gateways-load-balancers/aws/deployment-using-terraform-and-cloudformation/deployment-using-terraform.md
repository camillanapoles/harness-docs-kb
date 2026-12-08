---
title: "deployment-using-terraform"
path: /web-application-and-api-protection/data-collection/gateways-load-balancers/aws/deployment-using-terraform-and-cloudformation/deployment-using-terraform.md
depth: 5
in_degree: 4
out_degree: 2
images_b64: 1
---
## Before you beginDirect link to heading(before-you-begin)

Make a note of the following points before proceeding with configurations:
- Keep Traceable's access token handy. It will be used when configuring the variables in the tfvars \(`*.tfvars)` file. You can copy the access token by logging into your Traceable account and then navigating to **Settings** \(\)**→Account** → **Agent Token**.
- Make sure that Terraform is already installed. Go to [Download Terraform](https://www.terraform.io/downloads.md) to learn about installing Terraform.

#### REST API gatewayDirect link to heading(rest-api-gateway)

To monitor the REST API gateway, complete the following:
1. Navigate to the console. [aws.amazon.com/apigateway/](https://aws.amazon.com/api-gateway/).
2. Select the API and then select the stage.
3. Navigate to Logs/tracing.
4. Select **Full Request and Response Logs** from **Cloudwatch settings → Cloudwatch Logs** drop-down list.
5. Mark **Enable Access Logging** as `true` under **Custom Access Logging** and append the following JSON in **Log Format**:

#### HTTP API gatewayDirect link to heading(http-api-gateway)

To monitor the HTTP API gateway, enable access logging and append the JSON mentioned above in the **Log Format**.

#### Configure AWSDirect link to heading(configure-aws)

Configure AWS in your shell and verify that the region is set correctly. Enter the following command to set up your AWS CLI installation:

The following example shows sample values. Replace them with your values to configure the credentials correctly.

Go to [Configuration and credential file settings](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-files.md) to learn about the `credentials` file.

If you have configured named AWS profiles, export the environment variable `AWS_PROFILE=myprofile` where the profile named `myprofile` has the credentials that you wish to use to deploy the Traceable mirroring resources.

Finally, run the following command and verify that the AWS region is set to the region where you wish to install Traceable:

Alternatively, you can configure the following environment variables:
- AWS\_ACCESS\_KEY\_ID
- AWS\_SECRET\_ACCESS\_KEY
- AWS\_REGION or AWS\_DEFAULT\_REGION
- AWS\_DEFAULT\_OUTPUT

For more configuration information, go to [AWS documentation](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-quickstart.md#cli-configure-quickstart-config).

### Multiple accountsDirect link to heading(multiple-accounts)

A single AWS API Gateway account can support multiple accounts across different regions. However, each region within an account must be configured separately. This setup requires establishing cross-account IAM roles in each account, allowing the host account to authenticate and access the necessary resources.

#### Cross account IAM roleDirect link to heading(cross-account-iam-role)

An IAM role is required to authenticate the host account to monitor the API gateways from another account. The following are the required permissions:

Alternatively, you can use the following Terraform template to create cross account role. Override the `account_id` variable with the host account’s ID.
* * *

## DownloadDirect link to heading(download)

Traceable provides AWS API gateway traffic mirroring tarball. Complete the following steps to download and untar the tarball:
1. Enter the following command to download the tarball:
2. Untar the tarball. Enter the following command:
3. Change directory. Enter the following command:
* * *

## Create tfvars fileDirect link to heading(create-tfvars-file)

Create a `terraform.tfvars` file with terraform variables as shown below:
* * *

## Configuration variablesDirect link to heading(configuration-variables)

The following tables describe the various terraform variables.

Name

Optional/Mandatory

Default value

Description

`accounts`

Mandatory

`-`

Refer to the next `accounts` section for the description.

`subnet_id`

`""`

The subnet ID where the Traceable instance is created.

`instance_type`

Optional

`m4.xlarge`

The type of Traceable instance.

`traceable_agent_endpoint`

`http://localhost`

The Traceable Platform agent reporting endpoint for the agent. Platform agent deployment will also be done on the same VM if not overridden. Go to the for details.

`traceable_agent_max_batch_size`

500

The maximum number of spans that you wish to bundle in a single request to the Traceable Platform agent.

`root_directory`

`/var/traceable/aws-api-gateway`

Root directory path for traceable files.

`log_directory`

`/var/traceable/log/aws-api-gateway`

Log directory path for traceable log files.

`api_gateway_stages_arns`

\*

Enter a comma-separated list of ARNs of stages of API Gateways for creating the IAM policy.

For Example, `arn:aws:apigateway:us-east-1::/restapis/api_id/stages/stage_name`

`log_group_arns`

\*

The ARNs of log groups used by the API gateways in this account. This is used to create the IAM policy used by the agent instance.

`tags`

Tags that should be attached to resources created.

`cluster_arn`

Mandatory if using ECS
ECS Fargate Cluster ARN for running the tasks

`deployment_mode`

`ec2`

This configuration controls whether to make an EC2-based deployment or an ECS-based one. Allowed values are `ecs` and `ec2`

`enable_logging`

`false`

On ECS, the logs can be saved to cloudwatch. Allowed values are `true` and `false`.

`agent_image`

`traceableai/awsapigw:<TEMPLATE_VERSION>`

AWS API Gateway Agent image is to be deployed.

`allow_images_from_ecr`

`true`

Configure IAM role to allow pulling images from ECR.

`cron_interval_mins`

5 minutes

Time interval \(in minutes\) at which the cron job is triggered.

### IAM roles for ECS deploymentDirect link to heading(iam-roles-for-ecs-deployment)

If you choose ECS deployment, the following IAM roles are created:

#### 1. IAM role for the ECS task to call AWS SDK APIsDirect link to heading(id-1.-iam-role-for-the-ecs-task-to-call-aws-sdk-apis)

**Key Permissions**:
- **API Gateway Access** \(`apigateway:GET`\): This allows the ECS task to perform **GET** operations on API Gateway. This could be for retrieving API configurations or monitoring API statuses.
- **CloudWatch Logs Access** \(`logs:describeLogGroups`, `logs:FilterLogEvents`\): These permissions allow the task to describe CloudWatch log groups and filter log events. This is useful for the ECS task to monitor logs if needed.
- **Cross-Account Role Assumption** \(`sts:AssumeRole`\): This permission allows the task to assume a cross-account role. This is important when the ECS task needs to access resources from a different AWS account.

#### 2. IAM role for task executionDirect link to heading(id-2.-iam-role-for-task-execution)
- **Pulling Docker Images from ECR** \(`ecr:GetDownloadUrlForLayer`, `ecr:GetAuthorizationToken`, `ecr:BatchGetImage`, `ecr:BatchCheckLayerAvailability`\): These permissions allow the ECS service to pull container images from AWS ECR, which is required to run the task.
- **CloudWatch Logs Access** \(`logs:PutLogEvents`, `logs:CreateLogStream`\): These permissions allow the ECS task to write logs to CloudWatch by creating log streams and putting log events into them.

#### 3. IAM role for EventBridge schedulerDirect link to heading(id-3.-iam-role-for-eventbridge-scheduler)
- **ECS Task Execution** \(`ecs:RunTask`\): This permission allows EventBridge to trigger the execution of ECS tasks. The resources specified here are the specific ECS task definitions that can be run.
- **IAM Role Passing** \(`iam:PassRole`\): This permission allows EventBridge to pass the necessary IAM roles \(the task execution role and instance role\) to the ECS tasks when they are triggered. Without this permission, EventBridge would not be able to assign the correct roles to the tasks it runs.

### accountsDirect link to heading(accounts)

The accounts object has the following values:

`region`

The AWS region from where you wish to capture the API traffic.

`exlude`

When set to `true`, the traffic is captured from all the API gateways **except the ones** provided in the `api_list`. When set to `false`, the traffic is captured **only from** the API listed in the `api_list`.

`api_list`

List of API IDs to consider for the above action.
- `API_ID`: If `exclude` = `false`, then monitor the API gateway that has ID = API\_ID. However, if `exclude` = `true`, then do not monitor this API gateway.
- `API_ID/STAGE_NAME`: If `exclude` = `false`, then monitor the API gateway stage with name = `STAGE_NAME` and ID = `API_ID`. If `exclude` = `true`, then do not monitor this stage.

`cross_account_role_arn`

The ARN of the IAM role that authenticates this account for accessing the required resources from another account. Provide an empty string if the listed API gateways are in the same account.

#### ExampleDirect link to heading(example)

The following example explains the configuration. The configuration is for 3 regions across 2 accounts.
1. The first object is for the region `us-east-1` in Account 1. It will capture traffic only from the API gateway instance with the ID `625vetvy0f` in this account. It is assumed that Account 1 is the host account \(where the agent instance is deployed\).
2. The second object is for the region `us-east-2` in Account 1. It will capture traffic from all the API gateway instances in this region in this account.
3. The third object is for the region `us-east-1` in Account 2. It will capture traffic from all the API gateway instances in this region in this account. The `cross_account_role_arn` in this case, it is the ARN of the IAM Role authenticating Account 1 to access required objects in Account 2.
4. The fourth object is for region `us-west-1` in Account 2. It will capture traffic only from the stage `example-stage` of the API gateway instance with the ID `example-api` in this account.
The IAM role ARN is the same as that of case number 3.

### Traceable Platform AgentDirect link to heading(traceable-platform-agent)

Configure these parameters only when you wish to deploy the Traceable Platform agent alongside the tracing agent instance. The Traceable Platform Agent will be deployed alongside the agent instance only if the parameter `traceable_agent_endpoint` of above is configured as `http://localhost`.

Parameter

`traceable_refresh_token`

Traceable Platform token. This is the token you have generated as part of a step in the section.
`traceable_environment`

Defines the Traceable environment, for example, dev, QE, staging, etc.

`aws-api-gateway`

`traceable_api_endpoint`

Traceable Platform API endpoint

`api.traceable.ai`

`service_version`

Traceable Platform Agent version to be installed.
* * *

## Apply terraformDirect link to heading(apply-terraform)

As a last step to configure, run the following command to apply the terraform changes:
* * *

## VerificationDirect link to heading(verification)

Log into your Traceable Platform account and navigate to **API Catalog → Services** to view the service name \(`traceable_service_name`\) that you configured earlier.
* * *

## UninstallDirect link to heading(uninstall)

To uninstall, run the following command from the same directory to destroy all the resources created in the installation step:
* * *

## TroubleshootingDirect link to heading(troubleshooting)

#### Loss of trafficDirect link to heading(loss-of-traffic)

If your setup is experiencing a loss of traffic or observing less amount of traffic, you may try doing the following:
1. Login to the Traceable EC2 instance you created using the Terraform template earlier. The instance's name should be with the prefix `traceable-instance-`.
Make sure to update the security group attached to this instance to allow SSH connection from your machine.
2. After you log in, check the service status of the running service. Enter the following command:

You may also view the logs generated by Traceable by navigating to the logs directory:

| [Previous Deployment using Terraform and CloudFormation](../../../../../web-application-and-api-protection/data-collection/gateways-load-balancers/aws/deployment-using-terraform-and-cloudformation.md) | [Next Deployment using CloudFormation](../../../../../web-application-and-api-protection/data-collection/gateways-load-balancers/aws/deployment-using-terraform-and-cloudformation/deployment-using-cloudformation.md) |

Last updated 1 month ago

Was this helpful?
```php
{
  "requestId":"$context.requestId","ip":"$context.identity.sourceIp","httpMethod":"$context.httpMethod","path":"$context.path","status":"$context.status","responseLength":"$context.responseLength","domainName":"$context.domainName"
}
```
```
aws configure
```
```
$ aws configure
AWS Access Key ID [None]: AKIAIOSFODNN7EXAMPLE
AWS Secret Access Key [None]: wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY
Default region name [None]: us-west-2
Default output format [None]: json
```
```
aws configure get region
```
```
  "logs:describeLogGroups"
  "logs:FilterLogEvents"
  "apigateway:GET"
```
```
data "aws_iam_policy_document" "traceable" {
  statement {
    sid = "readAccess"
    actions = [
      "logs:describeLogGroups",
      "logs:FilterLogEvents",
      "apigateway:GET"
    ]
    effect    = "Allow"
    resources = ["*"]
  }
}

resource "aws_iam_policy" "traceable" {
  name        = "traceable-cross-account-policy"
  description = "IAM policy for traceable instance"
  path        = "/"
  policy      = data.aws_iam_policy_document.traceable.json
}

resource "aws_iam_role" "traceable" {
  name                  = "traceable-cross-account-role"
  description           = "IAM role for traceable instance"
  path                  = "/"
  force_detach_policies = true
  assume_role_policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Action = "sts:AssumeRole"
        Effect = "Allow"
        Principal = {
          AWS = "arn:aws:iam::${var.account_id}:root"
        }
        Condition = {}
      }
    ]
  })
}

resource "aws_iam_role_policy_attachment" "traceable" {
  depends_on = [aws_iam_policy.traceable, aws_iam_role.traceable]
  role       = aws_iam_role.traceable.name
  policy_arn = aws_iam_policy.traceable.arn
}

variable "account_id" {
  type = string
}
```
```bash
curl -O https://downloads.traceable.ai/install/aws-api-gateway/terraform/latest/aws-api-gateway-tf.tar.gz
```
```
tar xvzf aws-api-gateway-tf.tar.gz
```
```
cd aws-api-gateway-tf/
```
```
subnet_id                = "subnet-0fbc2fd166a8e94eb"
key_name                 = "traceable-local"
traceable_refresh_token  = "***"
traceable_agent_endpoint = "https://1.2.3.4"
traceable_environment    = "awsapigw"
traceable_service_name   = "awsapigw"
traceable_api_endpoint   = "api.apac2.traceable.ai"
accounts = [
  {
    region                 = "us-east-1"
    api_list               = ["625vetvy0f/test"]
    cross_account_role_arn = ""
    exclude                = false
  },
  {
    region                 = "us-east-1"
    api_list               = []
    cross_account_role_arn = "arn:aws:iam::1234567890:role/aws-apigw-cross-account-role"
    exclude                = true
  }
]

tags = {
  owner             = "Traceable"
  reason            = "aws apigw"
  expected-end-date = "07/05/2024"
}

service_version = "1.45.0"
```
```
{
    "Action": "apigateway:GET",
    "Effect": "Allow",
    "Resource": "*",
    "Sid": "getApiGateways"
}
```
```
{
    "Action": [
        "logs:describeLogGroups",
        "logs:FilterLogEvents"
    ],
    "Effect": "Allow",
    "Resource": "*",
    "Sid": "filterLogEvents"
}
```
```
{
    "Action": "sts:AssumeRole",
    "Effect": "Allow",
    "Resource": "arn:aws:iam::909318972178:role/jacob-aws-apigw-cross-account-role"
}
```
```
{
    "Action": [
        "ecr:GetDownloadUrlForLayer",
        "ecr:GetAuthorizationToken",
        "ecr:BatchGetImage",
        "ecr:BatchCheckLayerAvailability"
    ],
    "Effect": "Allow",
    "Resource": "*"
}
```
```
{
    "Action": [
        "logs:PutLogEvents",
        "logs:CreateLogStream"
    ],
    "Effect": "Allow",
    "Resource": "arn:aws:logs:us-east-1:141020838:log-group:traceable-awsapigw-77722ddbacd:*"
}
```
```
{
    "Action": [
        "ecs:RunTask"
    ],
    "Effect": "Allow",
    "Resource": [
        "arn:aws:ecs:us-east-1:141020914838:task-definition/traceable-9093963563178-us-east-1-77722ddba6:1",
        "arn:aws:ecs:us-east-1:141020914838:task-definition/traceable-base-us-east-1-77722ddba6:1"
    ]
}
```
```
{
    "Action": [
        "iam:PassRole"
    ],
    "Effect": "Allow",
    "Resource": [
        "arn:aws:iam::141020914838:role/traceable-task-exec-role-77722ddba6",
        "arn:aws:iam::141020914838:role/traceable-instance-role-77722ddba6"
    ]
}
```
```
accounts = [
  {
    region                 = "us-east-1"
    api_list               = ["625vetvy0f"]
    cross_account_role_arn = ""
    exclude                = false
  },
  {
    region                 = "us-east-2"
    api_list               = []
    cross_account_role_arn = ""
    exclude                = true
  },
  {
    region                 = "us-east-1"
    api_list               = []
    cross_account_role_arn = "arn:aws:iam::account_2_id:role/traceable-cross-account-role"
    exclude                = true
  },
  {
    region                 = "us-west-1"
    api_list               = ["example-api/example-stage"]
    cross_account_role_arn = "arn:aws:iam::account_2_id:role/traceable-cross-account-role"
    exclude                = true
  }
]
```
```
terraform init
terraform apply
```
```
terraform destroy
```
```
sudo systemctl status traceable logstash
```
```
cd /var/traceable/log/aws-api-gateway/
less gateway.err
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The Terraform template creates AWS resources to enable the monitoring of AWS API gateway logs. The template creates an EC2 instance where Traceable services are running. Traceable fetches the cloudwatch logs every 5 minutes, parses the data, and sends it to the Traceable platform. The processed data is displayed in the Traceable UI. The following flow diagram displays how the traffic flows through:

![][img-1]

AWS API Gateway currently limits log events to 1024 bytes. It truncates log events larger than 1024 bytes, such as request and response headers/bodies, before submission to CloudWatch Logs. For information on important notes about the AWS API gateway, see the [AWS docs](https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-known-issues.md#api-gateway-known-issues-all-apis).

<!-- BASE64_IMAGES_START -->
[img-1]: data:image/png;base64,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
