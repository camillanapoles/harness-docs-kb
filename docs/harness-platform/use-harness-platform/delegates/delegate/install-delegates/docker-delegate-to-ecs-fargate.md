---
title: "docker-delegate-to-ecs-fargate"
path: /harness-platform/use-harness-platform/delegates/delegate/install-delegates/docker-delegate-to-ecs-fargate.md
depth: 5
in_degree: 3
out_degree: 3
images_b64: 1
---
### Considerations before using ECS-configured Docker delegatesDirect link to heading(considerations-before-using-ecs-configured-docker-delegates)

Review the following information about using Harness ECS-configured Docker delegates to ensure seamless and secure deployment of your applications and services.
- **ECS-configured Docker delegates do not auto-update:** If you are using a delegate configured through ECS, auto-update of the delegate is not supported.
- **Concerns with auto-upgrading the delegate:** The convenience of automatic updates is obvious, but it raises certain security concerns. As delegates are updated, new binaries and tools may be introduced. There is no way to scan these additions, which can lead to potential vulnerabilities. Due to these concerns, Harness recommends using custom delegates for production use. If you use the Docker delegate on AWS ECS Fargate, Harness recommends that you manually update the delegate on a regular cadence, either every 3 or 6 months. This ensures a balance between security and feature updates.
- **Limitations with Docker delegate on an AWS ECS Fargate-backed instance:** When operating ECS delegates on AWS Fargate, it is critical to note that AWS Fargate will terminate the delegate if the tasks running on the delegate exceed the infrastructure's specified limits. This is a limitation inherent in using infrastructure not owned by the customer. Harness Delegate cannot circumvent this restriction. However, ECS delegates operating on an EC2 instance do not have this issue. To avoid this limitation, consider using Kubernetes delegates where the infrastructure and associated YAML definitions address these issues.

### Deploy a delegate to Amazon ECSDirect link to heading(deploy-a-delegate-to-amazon-ecs)

Use these steps to deploy a delegate to an ECS cluster as an ECS service. The installed delegate connects to your AWS resources.

This process requires a delegate with an immutable image type. Go to [Delegate image types](../../../../../harness-platform/use-harness-platform/delegates/delegate/delegate-concepts/delegate-image-types.md) to identify an immutable image type.

You can also .

#### Create the clusterDirect link to heading(create-the-cluster)

Create an ECS cluster. Use an EC2 instance type with networking. Go to [EC2 instance types](https://aws.amazon.com/ec2/instance-types/) in the AWS documentation to choose an instance type.

#### Create the task definitionDirect link to heading(create-the-task-definition)

Use the following steps to create a task definition.
1. Copy the following task `spec` into a file. Save the file as `task-spec.json`.
2. Copy and paste the above JSON into task definition on Amazon ECS console. Refer the image below:
![][img-1]
3. Enter the fields of the task definition as follows:
**Field**
**Description**
`ACCOUNT_ID`
Your Harness account ID.
`DELEGATE_TOKEN`
The delegate token stored in your Harness account.
`MANAGER_HOST_AND_PORT`
Information about your manager host. This depends on the Harness production cluster you use: Prod1: https://app.harness.io, Prod2: https://app.harness.io/gratis, or Prod3: https://app3.harness.io.
`DELEGATE_NAME`
The name you gave your delegate. This is usually the name you specified during delegate installation.
`IMAGE`
Use the most recent delegate image from https://hub.docker.com/r/harness/delegate/tags. The correct image uses an image tag in the following format: `harness/delegate:yy.mm.xxxxx`.

#### Create your servicesDirect link to heading(create-your-services)

Use the following steps to create a service.
1. Open AWS CLI. Use the following instruction to create your AWS services:
Replace `service-name` with the unique name of your service. Replace `task-definition` with the task definition that the service runs. For information on the specification of ECS service parameters, go to [`create-service`](https://docs.aws.amazon.com/cli/latest/reference/ecs/create-service.md).
2. Use the following instruction to increase the count of replica pods to the desired number:

### Deploy a delegate to Amazon FargateDirect link to heading(deploy-a-delegate-to-amazon-fargate)

Use the following steps to deploy a delegate to an Amazon Fargate cluster. This process requires a delegate with an immutable image. Go to [Delegate image types](../../../../../harness-platform/use-harness-platform/delegates/delegate/delegate-concepts/delegate-image-types.md) to identify an immutable image.

#### Create the clusterDirect link to heading(create-the-cluster-1)

Create a cluster on Amazon Fargate. Use an instance type with networking. Go to [EC2 instance types](https://aws.amazon.com/ec2/instance-types/) in the AWS documentation to choose an instance type.

#### Create the task definitionDirect link to heading(create-the-task-definition-1)

Use the following steps to create a task definition. For information about task definitions in Amazon ECS, go to [Task definition template](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/task-definition-template.md).
1. Copy the following task `spec` into a file. Save the file as `task-spec.json`.
2. Edit the fields of the task definition as follows.
**Field**
**Description**
`ACCOUNT_ID`
Your Harness account ID.
`DELEGATE_TOKEN`
The delegate token stored in your Harness account.
`MANAGER_HOST_AND_PORT`
Information about your manager host. This depends on the Harness production cluster you use: Prod1: https://app.harness.io, Prod2: https://app.harness.io/gratis, or Prod3: https://app3.harness.io.
`DELEGATE_NAME`
The name you gave your delegate. This is usually the name you specified during delegate installation.
`IMAGE`
Use the most recent delegate image from https://hub.docker.com/r/harness/delegate/tags. The correct image uses an image tag in the following format: `harness/delegate:yy.mm.xxxxx`.
`AWS_ACCOUNT_ID`
Your AWS account ID.

#### Create the serviceDirect link to heading(create-the-service)

Use the following steps to create the service.
1. Edit the `service.json` file as follows:
2. After the service is created and modified, use the JSON files to register the task and service definitions.
3. From AWS CLI, use the following instructions to register the task definition:
4. Then register the service definition:

### Deploy a delegate using TerraformDirect link to heading(deploy-a-delegate-using-terraform)

The above steps to are also available in a Terraform module that you can reference directly or use as a starting point for your own automation. You can use an existing ECS cluster \(EC2- or Fargate-based\) or let the module create one for you.

To access the module, go to [Harness Community GitHub](https://github.com/harness-community/terraform-aws-harness-delegate-ecs-fargate).

**DISCLAIMER: COMMUNITY-MAINTAINED RESOURCE**

The [Terraform module](https://github.com/harness-community/terraform-aws-harness-delegate-ecs-fargate) for deploying a Harness delegate on ECS Fargate is hosted in a community-maintained GitHub repository and is provided as-is for reference.
- This solution is not officially supported or maintained by Harness.
- It may be outdated and might not support features like Auto-Upgrades.
- Users are advised to treat this as sample/example code only.

| [Previous Google Cloud Run](../../../../../harness-platform/use-harness-platform/delegates/delegate/install-delegates/install-delegate-on-google-cloud-run.md) | [Next Automate Delegate Installation](../../../../../harness-platform/use-harness-platform/delegates/delegate/install-delegates/automate-delegate-installation.md) |

Last updated 1 month ago

Was this helpful?
```
 {
  "containerDefinitions": [
   {
    "cpu": 1,
    "environment": [
     {
      "name": "ACCOUNT_ID",
      "value": "<ACCOUNT_ID>"
     },
     {
      "name": "DELEGATE_TOKEN",
      "value": "<DELEGATE_TOKEN>"
     },
     {
      "name": "MANAGER_HOST_AND_PORT",
      "value": "<MANAGER_HOST_AND_PORT>"
     },
     {
      "name": "DELEGATE_NAME",
      "value": "<DELEGATE_NAME>"
     },
     {
      "name": "DELEGATE_TAGS",
      "value": ""
     },
     {
      "name": "INIT_SCRIPT",
      "value": ""
     },
     {
      "name": "DELEGATE_TYPE",
      "value": "DOCKER"
     },
     {
      "name": "NEXT_GEN",
      "value": "true"
     }
    ],
    "memory": 2048,
    "image": "<IMAGE>",
    "essential": true,
    "hostname": "<DELEGATE_HOST>",
    "name": "<DELEGATE_NAME>"
   }
  ],
  "memory": "2048",
  "requiresCompatibilities": [
   "EC2"
  ],
  "cpu": "1024",
  "family": "harness-delegate-task-spec"
 }
```
```bash
aws ecs create-service --service-name <SERVICE_NAME> --task-definition harness-delegate-task-spec --cluster <CLUSTER_NAME> --desired-count 1
```
```bash
harness-delegate-task-spec --cluster <CLUSTER_NAME> --desired-count 1
```
```
 {
  "containerDefinitions": [
   {
    "cpu": 1,
    "environment": [
     {
      "name": "ACCOUNT_ID",
      "value": "<ACCOUNT_ID>"
     },
     {
      "name": "DELEGATE_TOKEN",
      "value": "<DELEGATE_TOKEN>"
     },
     {
      "name": "MANAGER_HOST_AND_PORT",
      "value": "<MANAGER_HOST_AND_PORT>"
     },
     {
      "name": "DELEGATE_NAME",
      "value": "<DELEGATE_NAME>"
     },
     {
      "name": "DELEGATE_TAGS",
      "value": ""
     },
     {
      "name": "INIT_SCRIPT",
      "value": ""
     },
     {
      "name": "DELEGATE_TYPE",
      "value": "DOCKER"
     },
     {
      "name": "NEXT_GEN",
      "value": "true"
     }
    ],
    "memory": 2048,
    "image": "<IMAGE>",
    "essential": true,
    "name": "ecs-delegate-im"
   }
  ],
  "executionRoleArn": "arn:aws:iam::<AWS_ACCOUNT_ID>:role/ecsTaskExecutionRole",
  "memory": "6144",
  "requiresCompatibilities": [
   "FARGATE"
  ],
  "networkMode": "awsvpc",
  "cpu": "1024",
  "family": "harness-delegate-task-spec"
 }
```
```
{
  "launchType": "FARGATE",
  "cluster": "<CLUSTER_NAME>",
  "serviceName": "<SERVICE_NAME>",
  "taskDefinition": "harness-delegate-task-spec",
  "desiredCount": 1,
  "loadBalancers": [],
  "networkConfiguration": {
   "awsvpcConfiguration": {
    "subnets": [
     "<SUBNET>"
    ],
    "securityGroups": [
     "SEC_GROUP"
    ],
    "assignPublicIp": "ENABLED"
   }
  },
  "platformVersion": "LATEST",
  "schedulingStrategy": "REPLICA",
  "enableECSManagedTags": true
 }
```
```bash
aws ecs register-task-definition --cli-input-json file://task-spec.json
```
```bash
aws ecs create-service --cli-input-json file://service.json
```
```
module "delegate" {
 source          = "git::https://github.com/harness-community/terraform-aws-harness-delegate-ecs-fargate.git"
 name           = "ecs"
 harness_account_id    = "<Harness account Id>"
 delegate_token_secret_arn = "arn:aws:secretsmanager:us-west-2:012345678901:secret:harness/delegate-zBsttc"
 delegate_policy_arns   = [
  aws_iam_policy.delegate_aws_access.arn
 ]
 security_groups = [
  module.vpc.default_security_group_id
 ]
 subnets = module.vpc.private_subnets
}

module "vpc" {
 source = "terraform-aws-modules/vpc/aws"
 version = "~> 3.0"

 name = "this"
 cidr = "10.0.0.0/16"

 azs       = ["us-west-2a", "us-west-2b"]
 private_subnets = ["10.0.1.0/24", "10.0.2.0/24"]
 public_subnets = ["10.0.4.0/24", "10.0.5.0/24"]

 enable_nat_gateway  = true
 single_nat_gateway  = true
 enable_dns_hostnames = true

 public_subnet_tags = {
  "type"             = "public"
 }

 private_subnet_tags = {
  "type"              = "private"
 }
}

resource "aws_iam_policy" "delegate_aws_access" {
 name    = "delegate_aws_access"
 description = "Policy for harness delegate aws access"

 policy = <<EOF
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "GetArtifacts",
      "Effect": "Allow",
      "Action": [
        "s3:*"
      ],
      "Resource": [
       "${aws_s3_bucket.this.arn}",
       "${aws_s3_bucket.this.arn}/*"
      ]
    }
  ]
}
EOF
}
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Harness Delegate carries out the tasks in your Continuous Integration \(CI\) and Continuous Delivery \(CD\) pipelines. The delegate is a software component that installs in your environment and registers with Harness Manager. The delegate connects to Harness Manager for the assignment and completion of CI/CD tasks.

You can use Harness to deploy a Docker delegate to Amazon Elastic Container Service \(ECS\) or AWS Fargate.

<!-- BASE64_IMAGES_START -->
[img-1]: data:image/png;base64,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
