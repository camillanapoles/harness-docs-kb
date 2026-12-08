---
title: "install-delegate-ecs-fargate"
path: /harness-platform/use-harness-platform/delegates/delegate-3x-closed-beta/install-a-delegate/install-delegate-ecs-fargate.md
depth: 5
in_degree: 1
out_degree: 5
images_b64: 2
---
### Important considerationsDirect link to heading(important-considerations)

Before deploying the delegate on ECS or Fargate, review the following information:
- **Feature parity with Kubernetes:** Delegate 3.x on ECS targets the same capabilities as Kubernetes delegates, including CI builds, CD deployments, and Database DevOps tasks. Go to the [Feature Parity](../../../../../harness-platform/use-harness-platform/delegates/delegate-3x-closed-beta/feature-parity.md) page to verify support for your specific connectors and pipeline steps.
- **Manual updates required:** Delegates deployed on ECS do not auto-update. You must manually update the delegate by deploying a new task definition with the latest image. Harness recommends updating every 3 to 6 months to balance security and feature updates.
- **Infrastructure limits on Fargate:** When using AWS Fargate, tasks that exceed the specified CPU or memory limits will be terminated by AWS. This is a limitation of Fargate infrastructure. If you need more flexibility with resource limits, consider using ECS on EC2 instances or a Kubernetes-based deployment.
- **Docker image compatibility:** Delegate 3.x uses a different Docker image than legacy delegates. Ensure you use the correct image format for Delegate 3.x deployments.
- **Network requirements:** The delegate requires outbound HTTPS \(443\), HTTP \(80 for package managers\), SSH \(22 for Git\), and Git protocol \(9418\) connectivity. The security group must allow these outbound connections.

### Get Harness credentialsDirect link to heading(get-harness-credentials)

Before installation, obtain your Account ID, Delegate Token, and Harness URL from the Harness platform.

Get credentials for Delegate 3.x
1. **Open Delegate settings:** In the left nav, go to **Project Settings**, then under **Project-level Resources**, click **Delegates**.
2. **Create a new delegate:** Click **\+ New Delegate** and choose **Docker** as your delegate type.
3. **Copy the credentials** from the `docker run` command:
  - `ACCOUNT_ID` → Your Account ID
  - `DELEGATE_TOKEN` → Your Delegate Token
  - `MANAGER_HOST_AND_PORT` → Your Harness URL \(e.g., `https://app.harness.io`\)


Keep these values ready, you'll use them in the task definition.
* * *

### Choose your deployment typeDirect link to heading(choose-your-deployment-type)

Delegate 3.x supports two ECS deployment types: **Fargate \(serverless\)** and **EC2 \(container instances\)**. Choose based on your requirements:

Feature

ECS on EC2

**Infrastructure management**

Fully managed \(serverless\)

Requires managing EC2 instances

**Docker-in-Docker**

❌ Not supported

✅ Supported via Docker socket

**Privileged containers**

✅ Supported

**Ephemeral storage**

Up to 200 GiB

Unlimited \(depends on instance\)

**Task startup time**

30-60 seconds

Faster \(10-20 seconds\)

**Use cases**

CD deployments, DB DevOps, CI builds without Docker

CI builds with Docker, advanced container workflows

**Cost**

Pay per task \(vCPU \+ memory\)

Pay for EC2 instances \(even when idle\)

**Recommendation:**
- Use **Fargate** for most deployments \(simpler, no instance management\)
- Use **EC2** if you need Docker-in-Docker for building container images in CI pipelines
* * *

### Deploy a delegate to Amazon ECSDirect link to heading(deploy-a-delegate-to-amazon-ecs)

Use these steps to deploy a delegate to an ECS cluster running on EC2 instances. The delegate runs as an ECS service and connects to your AWS resources.

#### PrerequisitesDirect link to heading(prerequisites)

Before you deploy a delegate to ECS on EC2, make sure you have the following:
- An active AWS account with permissions to create ECS resources
- AWS CLI installed and configured
- An existing ECS cluster or permissions to create one

#### Step 1: Create an ECS clusterDirect link to heading(step-1-create-an-ecs-cluster)

If you don't already have an ECS cluster, create one using the AWS Console or CLI.

**Using AWS Console:**
1. Go to the [Amazon ECS Console](https://console.aws.amazon.com/ecs/).
2. Click **Clusters** in the left navigation, then click **Create Cluster**.
3. Choose **EC2 Linux \+ Networking** as the cluster template.
4. Configure your cluster:
  - **Cluster name:** Enter a name \(e.g., `harness-delegate-cluster`\)
  - **EC2 instance type:** Select an instance type with at least 2 GB RAM \(e.g., `t3.small` or larger\)
  - **Number of instances:** Start with 1 instance
  - **Networking:** Use your default VPC and subnets, or create new ones
5. Click **Create** and wait for the cluster to be ready.

**Using AWS CLI:**

#### Step 2: Create the task definitionDirect link to heading(step-2-create-the-task-definition)

The task definition specifies how the delegate container should run, including environment variables, resource limits, and the Docker image.

The image tag `3.9.0` in the following JSON is an example. Before deploying, check the [Delegate 3.0 release notes](../../../../../release-notes/delegate-v3.md) for the latest version and update the image tag accordingly.
1. Copy the following JSON into a file named `task-definition.json`:
2. Replace the placeholder values:
**Field**
**Description**
`PUT_YOUR_ACCOUNT_ID`
Your Harness account ID from the step
`PUT_YOUR_DELEGATE_TOKEN`
Your delegate token from Harness
`PUT_YOUR_HARNESS_URL`
Your Harness URL \(e.g., `https://app.harness.io`\)
`awslogs-region`
The AWS region where your ECS cluster is located
**SECURITY BEST PRACTICE**
For production deployments, store the `HARNESS_TOKEN` in AWS Secrets Manager instead of plaintext in the task definition. Replace the environment variable with a `secrets` array:
Go to [Specifying sensitive data](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/specifying-sensitive-data.md) in the AWS documentation to configure secrets.
3. **Create CloudWatch Logs group** \(required for logging\):
Replace `YOUR_AWS_REGION` with your AWS region \(e.g., `us-east-1`, `us-west-2`\).
4. **Register the task definition:**

#### Step 3: Create the ECS serviceDirect link to heading(step-3-create-the-ecs-service)

Create a service to run and maintain the delegate task.
1. Go to your ECS cluster in the AWS Console.
2. Click **Create** under the **Services** tab.
3. Configure the service:
  - **Launch type:** EC2
  - **Task Definition:** Select `harness-delegate-task`
  - **Service name:** `harness-delegate-service`
  - **Number of tasks:** 1
4. Click **Create Service**.

#### Step 4: Verify the delegateDirect link to heading(step-4-verify-the-delegate)

Confirm that the delegate connected to Harness successfully:
1. Go to your Harness account.
2. Navigate to **Project Settings** > **Delegates**.
3. Verify that your delegate \(named `ecs-delegate`\) appears in the list with a **Connected** status.
![][img-1]
Delegate connected in Harness
* * *

### Deploy a delegate to AWS FargateDirect link to heading(deploy-a-delegate-to-aws-fargate)

Use these steps to deploy a delegate to AWS Fargate. Fargate is a serverless compute engine for containers that removes the need to manage EC2 instances.

#### PrerequisitesDirect link to heading(prerequisites-1)

Before you deploy a delegate to AWS Fargate, make sure you have the following:
- An active AWS account with permissions to create ECS and IAM resources
- AWS CLI installed and configured
- **VPC with subnets**: Minimum of 2 subnets in different Availability Zones, each with outbound internet access \(public subnets via Internet Gateway, or private subnets via NAT Gateway\)
- **Security group**: Must allow outbound traffic on ports 443, 80, 22, and 9418

#### Step 1: Create an ECS clusterDirect link to heading(step-1-create-an-ecs-cluster-1)

If you don't have an ECS cluster, create one for Fargate.
1. Go to the [Amazon ECS Console](https://console.aws.amazon.com/ecs/).
2. Click **Clusters** in the left navigation, then click **Create Cluster**.
3. Choose **Networking only** \(Fargate\) as the cluster template.
4. Configure your cluster:
  - **Cluster name:** `harness-delegate-fargate-cluster`
5. Click **Create**.

#### Step 2: Create an IAM execution roleDirect link to heading(step-2-create-an-iam-execution-role)

Fargate requires an IAM execution role that grants ECS permission to pull container images and write logs.
1. Create a file named `trust-policy.json` with the following content:
2. Create the IAM role:
3. Attach the required policy:
**IAM PERMISSIONS REQUIRED**
The `ecsTaskExecutionRole` needs the following permissions:
  - **ECR**: Pull container images \(`ecr:GetAuthorizationToken`, `ecr:BatchGetImage`, `ecr:GetDownloadUrlForLayer`\)
  - **CloudWatch Logs**: Create log groups and streams \(`logs:CreateLogGroup`, `logs:CreateLogStream`, `logs:PutLogEvents`\)
  - **Secrets Manager** \(if using secrets\): Retrieve secrets \(`secretsmanager:GetSecretValue`\)

#### Step 3: Create the task definitionDirect link to heading(step-3-create-the-task-definition)

Create the task definition for the Fargate delegate:
1. Copy the following JSON into a file named `fargate-task-definition.json`:
2. Replace the placeholder values:
**Field**
**Description**
`PUT_YOUR_AWS_ACCOUNT_ID`
Your 12-digit AWS account ID
`PUT_YOUR_ACCOUNT_ID`
Your Harness account ID
`PUT_YOUR_DELEGATE_TOKEN`
Your delegate token from Harness
`PUT_YOUR_HARNESS_URL`
Your Harness URL \(e.g., `https://app.harness.io`\)
`awslogs-region`
The AWS region where your cluster is located
**SECURITY BEST PRACTICE**
For production deployments, store the `HARNESS_TOKEN` in AWS Secrets Manager instead of plaintext. Replace the environment variable with a `secrets` array as shown in the ECS section above.
3. **Create CloudWatch Logs group** \(required for logging\):
Replace `YOUR_AWS_REGION` with your AWS region \(e.g., `us-east-1`, `us-west-2`\).
The `ecsTaskExecutionRole` must have permissions to write logs to CloudWatch. If you encounter a `ResourceInitializationError` related to log creation, ensure the log group is created manually as shown above.
4. **Register the task definition:**

#### Step 4: Create the serviceDirect link to heading(step-4-create-the-service)

Create a service configuration file to define networking and launch settings for Fargate.
1. Copy the following JSON into a file named `fargate-service.json`:
2. Replace the placeholder values:
**Field**
**Description**
`PUT_YOUR_SUBNET_ID`
The subnet ID where the task should run. Use a public subnet if `assignPublicIp` is `ENABLED`, or a private subnet with NAT Gateway if `DISABLED`
`PUT_YOUR_SECURITY_GROUP_ID`
A security group ID that allows outbound traffic to the internet \(required for the delegate to communicate with Harness\)
**SECURITY BEST PRACTICE**
For production deployments, use `"assignPublicIp": "DISABLED"` and place the task in a private subnet with a NAT Gateway. This ensures the delegate only has outbound connectivity to Harness and is not exposed to the public internet. The example above uses `ENABLED` for simplicity in getting started.
3. **Find your subnet and security group IDs:**
List available subnets:
List security groups:
4. **Create the service:**

#### Step 5: Verify the delegateDirect link to heading(step-5-verify-the-delegate)
1. Check the service status:
2. Go to your Harness account.
3. Navigate to **Project Settings** > **Delegates**.
4. Verify that your delegate \(named `fargate-delegate`\) appears in the list with a **Connected** status.
![][img-2]
Delegate connected in Harness
* * *

### Configure the delegateDirect link to heading(configure-the-delegate)

After the delegate is installed, you can configure additional settings using environment variables in the task definition.

#### Common environment variablesDirect link to heading(common-environment-variables)

**Variable**

**Description**

**Required**

`HARNESS_ACCOUNT_ID`

Your Harness account ID

Yes

`HARNESS_TOKEN`

Delegate token for authentication

`HARNESS_URL`

Harness platform URL

`HARNESS_NAME`

Name for the delegate

No \(defaults to `harness-delegate`\)

`HARNESS_TAGS`

Comma-separated list of tags for the delegate \(e.g., `aws,ecs,production`\)

No

For more configuration options, go to [Configure a Delegate](../../../../../harness-platform/use-harness-platform/delegates/delegate-3x-closed-beta/install-a-delegate/configure-delegate.md).
* * *

### Configure advanced settingsDirect link to heading(configure-advanced-settings)

#### Security contextsDirect link to heading(security-contexts)

When the delegate executes CI/CD tasks, you can configure security contexts for task containers. These settings control container privileges and security options.

Security contexts are configured through the Harness platform when defining pipeline steps, not in the delegate's task definition itself.

**Field**

**Fargate**

**EC2**

`privileged`

Run container in privileged mode with extended permissions

`read_only_root_filesystem`

Mount the container's root filesystem as read-only

`run_as_user`

UID to run the container process as

`run_as_group`

GID to run the container process as

`add_capability`

Linux capabilities to add \(e.g., `NET_ADMIN`, `SYS_ADMIN`\)

`drop_capability`

Linux capabilities to drop \(e.g., `ALL`\)

**Example security context configuration:**

When configuring a pipeline step in Harness, you can specify security settings that will be applied to the task containers:
- **Privileged containers**: Required for Docker-in-Docker workflows \(EC2 only\)
- **Read-only root filesystem**: Enhances security by preventing writes to the root filesystem
- **User/Group IDs**: Run processes as non-root users for better security
- **Capabilities**: Fine-grained control over Linux capabilities \(e.g., add `NET_ADMIN` for network configuration\)

#### Volume typesDirect link to heading(volume-types)

Delegate tasks can use different volume types for storing data and sharing files between containers.

**EmptyDir volumes**

Ephemeral storage that exists for the lifetime of the task. Useful for sharing data between containers in the same task.

`empty_dir`

Ephemeral storage volume

`size_mib`

Optional size in MiB

Minimum 21 GiB \(21,504 MiB\) if specified

N/A

**Example use case:** Sharing workspace files between build steps.

**HostPath volumes**

Bind mount from the host filesystem \(EC2 only\). Useful for accessing Docker socket or host directories.

`host_path`

Path on the host to mount

`read_only`

Mount as read-only

**Example use case:** Mounting Docker socket \(`/var/run/docker.sock`\) for Docker-in-Docker builds.

**EFS volumes**

Amazon Elastic File System volumes for persistent, shared storage across multiple tasks.

`filesystem_id`

EFS filesystem ID \(e.g., `fs-12345678`\)

`root_directory`

Root directory within EFS \(e.g., `/cache`\)

`transit_encryption`

Enable TLS encryption for data in transit

`access_point_id`

EFS access point ID for IAM-based access control

`iam`

Use IAM authorization for EFS access

**Example use cases:**
- Persistent build caches shared across pipeline executions
- Shared artifacts between different stages
- Long-term storage for test results and reports

**EFS volume configuration:**

To use EFS volumes, ensure:
1. The EFS filesystem is in the same VPC as your ECS tasks
2. The security group allows NFS traffic \(port 2049\) from ECS tasks to EFS
3. The task role has permissions: `elasticfilesystem:ClientMount`, `elasticfilesystem:ClientWrite` \(if IAM authorization is enabled\)
* * *

### Update the delegateDirect link to heading(update-the-delegate)

To update the delegate to a new version:
1. Update the `image` field in your task definition JSON file to the latest delegate version. Go to the [Delegate 3.0 release notes](../../../../../release-notes/delegate-v3.md) to find it:
Check the [Harness release notes](../../../../../release-notes/platform/delegate.md) for the latest version number.
2. Register the new task definition:
**For ECS \(EC2\):**
**For Fargate:**
3. Update the service to use the new task definition:
**For ECS \(EC2\):**
**For Fargate:**
* * *

### TroubleshootingDirect link to heading(troubleshooting)

#### Delegate does not appear in HarnessDirect link to heading(delegate-does-not-appear-in-harness)

Check the following if the delegate does not appear in Harness:
- Verify that the `HARNESS_ACCOUNT_ID`, `HARNESS_TOKEN`, and `HARNESS_URL` values are correct.
- Check CloudWatch Logs for error messages:
- Ensure the security group allows outbound HTTPS traffic \(port 443\).

#### Task fails to start on FargateDirect link to heading(task-fails-to-start-on-fargate)

**Common causes:**
- **Execution role ARN is incorrect:** Verify that the execution role ARN in your task definition matches the actual role in your AWS account.
- **Subnets lack internet access:** Check that your subnets have a route to the internet \(either via an Internet Gateway for public subnets or NAT Gateway for private subnets\).
- **CloudWatch Logs permissions error:** If you see `ResourceInitializationError: failed to validate logger args` or `AccessDeniedException: User is not authorized to perform: logs:CreateLogGroup`, the execution role lacks permissions to create log groups.

**Solution for CloudWatch Logs error:**

Create the log group manually before starting the service:

Then force a new deployment:

**To diagnose task failures:**

View stopped task details to see the exact error:

#### Delegate disconnects frequentlyDirect link to heading(delegate-disconnects-frequently)

Check the following if the delegate disconnects frequently:
- Ensure the task has sufficient CPU and memory resources.
- Check for network connectivity issues between the ECS task and Harness.

#### CloudWatch Logs rate limit errorsDirect link to heading(cloudwatch-logs-rate-limit-errors)

If you're running many concurrent tasks and see `ThrottlingException` or `ResourceAlreadyExistsException` errors related to log groups:

**Problem:** AWS CloudWatch Logs has API rate limits:
- `CreateLogGroup`: 5 requests per second
- `CreateLogStream`: 50 requests per second
- `PutLogEvents`: 800 requests per second per log group

**Solution:** Use a shared log group instead of creating individual log groups per task. Update your task definition:

Then create the shared log group once:

This allows multiple delegate tasks to write to the same log group, avoiding rate limit issues.
* * *

For additional help, contact [Harness Support](https://support.harness.io/).

| [Previous Delegate Configuration Reference](../../../../../harness-platform/use-harness-platform/delegates/delegate-3x-closed-beta/install-a-delegate/configure-delegate.md) | [Next Run Initialization Scripts Before Delegate Startup](../../../../../harness-platform/use-harness-platform/delegates/delegate-3x-closed-beta/configure-init-script.md) |

Last updated 21 days ago

Was this helpful?
```bash
aws ecs create-cluster --cluster-name harness-delegate-cluster
```
```
{
 "family": "harness-delegate-task",
 "containerDefinitions": [
  {
   "name": "harness-delegate",
   "image": "us-docker.pkg.dev/gar-prod-setup/harness-public/harness/delegate:3.9.0",
   "cpu": 1024,
   "memory": 2048,
   "essential": true,
   "environment": [
    {
     "name": "HARNESS_ACCOUNT_ID",
     "value": "PUT_YOUR_ACCOUNT_ID"
    },
    {
     "name": "HARNESS_TOKEN",
     "value": "PUT_YOUR_DELEGATE_TOKEN"
    },
    {
     "name": "HARNESS_URL",
     "value": "PUT_YOUR_HARNESS_URL"
    },
    {
     "name": "HARNESS_NAME",
     "value": "ecs-delegate"
    }
   ],
   "logConfiguration": {
    "logDriver": "awslogs",
    "options": {
     "awslogs-group": "/ecs/harness-delegate",
     "awslogs-region": "us-east-1",
     "awslogs-stream-prefix": "delegate"
    }
   }
  }
 ],
 "requiresCompatibilities": ["EC2"],
 "networkMode": "bridge",
 "cpu": "1024",
 "memory": "2048"
}
```
```
"secrets": [
 {
  "name": "HARNESS_TOKEN",
  "valueFrom": "arn:aws:secretsmanager:REGION:ACCOUNT_ID:secret:harness/delegate-token"
 }
]
```
```bash
aws logs create-log-group --log-group-name /ecs/harness-delegate --region YOUR_AWS_REGION
```
```bash
aws ecs register-task-definition --cli-input-json file://task-definition.json
```
```bash
aws ecs create-service \

 --cluster harness-delegate-cluster \

 --service-name harness-delegate-service \

 --task-definition harness-delegate-task \

 --desired-count 1 \

 --launch-type EC2
```
```bash
aws ecs create-cluster --cluster-name harness-delegate-fargate-cluster
```
```
{
 "Version": "2012-10-17",
 "Statement": [
  {
   "Effect": "Allow",
   "Principal": {
    "Service": "ecs-tasks.amazonaws.com"
   },
   "Action": "sts:AssumeRole"
  }
 ]
}
```
```bash
aws iam create-role \

 --role-name ecsTaskExecutionRole \

 --assume-role-policy-document file://trust-policy.json
```
```bash
aws iam attach-role-policy \

 --policy-arn arn:aws:iam::aws:policy/service-role/AmazonECSTaskExecutionRolePolicy
```
```
{
 "family": "harness-delegate-fargate-task",
 "networkMode": "awsvpc",
 "requiresCompatibilities": ["FARGATE"],
 "cpu": "1024",
 "memory": "2048",
 "executionRoleArn": "arn:aws:iam::PUT_YOUR_AWS_ACCOUNT_ID:role/ecsTaskExecutionRole",
 "containerDefinitions": [
  {
   "name": "harness-delegate",
   "image": "us-docker.pkg.dev/gar-prod-setup/harness-public/harness/delegate:3.9.0",
   "essential": true,
   "environment": [
    {
     "name": "HARNESS_ACCOUNT_ID",
     "value": "PUT_YOUR_ACCOUNT_ID"
    },
    {
     "name": "HARNESS_TOKEN",
     "value": "PUT_YOUR_DELEGATE_TOKEN"
    },
    {
     "name": "HARNESS_URL",
     "value": "PUT_YOUR_HARNESS_URL"
    },
    {
     "name": "HARNESS_NAME",
     "value": "fargate-delegate"
    }
   ],
   "logConfiguration": {
    "logDriver": "awslogs",
    "options": {
     "awslogs-group": "/ecs/harness-delegate-fargate",
     "awslogs-region": "us-east-1",
     "awslogs-stream-prefix": "delegate"
    }
   }
  }
 ]
}
```
```bash
aws logs create-log-group --log-group-name /ecs/harness-delegate-fargate --region YOUR_AWS_REGION
```
```bash
aws ecs register-task-definition --cli-input-json file://fargate-task-definition.json
```
```
{
 "cluster": "harness-delegate-fargate-cluster",
 "serviceName": "harness-delegate-fargate-service",
 "taskDefinition": "harness-delegate-fargate-task",
 "launchType": "FARGATE",
 "desiredCount": 1,
 "networkConfiguration": {
  "awsvpcConfiguration": {
   "subnets": [
    "PUT_YOUR_SUBNET_ID"
   ],
   "securityGroups": [
    "PUT_YOUR_SECURITY_GROUP_ID"
   ],
   "assignPublicIp": "ENABLED"
  }
 },
 "platformVersion": "LATEST",
 "schedulingStrategy": "REPLICA"
}
```
```bash
aws ec2 describe-subnets --query "Subnets[*].[SubnetId,VpcId,AvailabilityZone,CidrBlock]" --output table
```
```bash
aws ec2 describe-security-groups --query "SecurityGroups[*].[GroupId,GroupName,VpcId]" --output table
```
```bash
aws ecs create-service --cli-input-json file://fargate-service.json
```
```bash
aws ecs describe-services \

 --cluster harness-delegate-fargate-cluster \

 --services harness-delegate-fargate-service
```
```
"image": "us-docker.pkg.dev/gar-prod-setup/harness-public/harness/delegate:3.9.0"
```
```bash
aws ecs update-service \

 --service harness-delegate-service \

 --force-new-deployment
```
--service harness-delegate-fargate-service \

--task-definition harness-delegate-fargate-task \

```bash
aws logs tail /ecs/harness-delegate --follow
```
```bash
aws logs create-log-group --log-group-name /ecs/harness-delegate-fargate --region us-east-1
```
--cluster YOUR_CLUSTER_NAME \

--service YOUR_SERVICE_NAME \

--region us-east-1
```
```bash
aws ecs describe-tasks \

--tasks $(aws ecs list-tasks --cluster YOUR_CLUSTER_NAME --service-name YOUR_SERVICE_NAME --desired-status STOPPED --region us-east-1 --query 'taskArns[0]' --output text) \

--query 'tasks[0].stoppedReason'
```
```
{
"logConfiguration": {
"logDriver": "awslogs",
"options": {
"awslogs-group": "/ecs/harness-delegates",
"awslogs-region": "YOUR_AWS_REGION",
"awslogs-stream-prefix": "delegate"
}
}
}
```
```bash
aws logs create-log-group --log-group-name /ecs/harness-delegates --region YOUR_AWS_REGION
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

**CLOSED BETA**

Delegate 3.x is currently in closed beta and available only to select users. Access is determined by the product team. Go to [Feature Parity](../../../../../harness-platform/use-harness-platform/delegates/delegate-3x-closed-beta/feature-parity.md) for current supported use cases.

This guide walks you through installing Delegate 3.x on Amazon Elastic Container Service \(ECS\) or AWS Fargate. The delegate runs as a container in your ECS cluster and connects to Harness to execute CI builds and other tasks. For supported connectors, CI steps, secret managers, and module support by deployment type, go to the [Feature Parity](../../../../../harness-platform/use-harness-platform/delegates/delegate-3x-closed-beta/feature-parity.md) page.

Go to the [Delegate 3.x Overview](../../../../../harness-platform/use-harness-platform/delegates/delegate-3x-closed-beta/delegate-overview.md) to review its architecture and how it compares to the legacy delegate.

<!-- BASE64_IMAGES_START -->
[img-1]: data:image/png;base64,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
[img-2]: data:image/png;base64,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
