---
title: "ecs-run-taskdef"
path: /continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/aws/ecs/ecs-run-taskdef.md
depth: 5
in_degree: 2
out_degree: 8
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to run individual tasks in your ECS pipelines using the .
- How to meet the for the ECS Run Task step.
- How to specify a using a remote file or a task definition ARN.
- How to use the setting to control task monitoring.

## Before you beginDirect link to heading(before-you-begin)

Confirm the following before you configure the ECS Run Task step:
- **Harness ECS deployment configured**: You need an ECS deployment stage configured in Harness. Go to [ECS deployments](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/aws/ecs/ecs-deployment-tutorial.md) to set one up.
- **AWS connector with IAM permissions**: The AWS connector in your stage's infrastructure definition must have the minimum IAM policies for running tasks. Go to to review the permissions.
- **ECS cluster**: You need an active Amazon ECS cluster in the target region.

## Important notesDirect link to heading(important-notes)

Note the following when using the ECS Run Task step:
- You cannot enter multiple task definitions in the same ECS Run Task step. Use multiple steps instead.
- Harness supports JSON and YAML for all ECS manifests. You can use both JSON and YAML for your task and service definitions.

Go to the following AWS documentation to learn about running ECS tasks and capacity provider configurations:
- [Run a standalone task in the classic Amazon ECS console](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs_run_task.md)
- [RunTask](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_RunTask.md)
- [Amazon ECS capacity providers](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/clusters.md#capacity-providers)

Follow the AWS schema syntax for each manifest type so your deployments succeed:
- [RegisterTaskDefinition](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_RegisterTaskDefinition.md)
- [Run Task](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_RunTask.md)

## Required AWS IAM policiesDirect link to heading(required-aws-iam-policies)

The ECS Run Task step uses the Harness AWS connector set up in the stage's environment's infrastructure definition. The AWS credentials provided to the AWS connector must meet the minimum IAM policies for running tasks:
- `AmazonECSTaskExecutionRolePolicy`: This policy allows Amazon ECS to manage tasks on your behalf.
- `AmazonEC2ContainerRegistryReadOnly`: This policy grants read-only access to the Amazon ECR registry to pull the container images required for your task.
- `AmazonSSMManagedInstanceCore`: This policy is required if you plan to use AWS Systems Manager to manage your container instances. It grants necessary permissions to interact with managed instances.
- `AmazonEC2ContainerServiceforEC2Role`: This policy grants Amazon ECS the necessary permissions to manage container instances in your EC2 instances.

Depending on your specific requirements and configuration, you may need to modify or create additional policies to allow other AWS services to interact with your ECS tasks.

## ECS tasks summaryDirect link to heading(running-ecs-tasks-summary)

The ECS Run Task step uses the target region and cluster settings of the Harness stage's **Environment** settings.

The ECS Run Task step is equivalent to using the [run-task command](https://docs.aws.amazon.com/cli/latest/reference/ecs/run-task.md) in the AWS ECS CLI.

The ECS Run Task step has two stages:
1. Harness registers the task you define in the step and verifies the registration.
2. Harness triggers the task, and determines if it was triggered successfully.

The output in the step's deployment looks something like this:

Go to the following AWS documentation to learn about ECS task scheduling and running tasks manually:
- [Scheduling Amazon ECS tasks](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/scheduling_tasks.md)
- [Running tasks](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs_run_task.md)
- [RunTask API](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_RunTask.md)

## Add the ECS Run Task stepDirect link to heading(add-the-ecs-run-task-step)

You can only add the step to a stage deploying a Harness service using the ECS deployment type.

If you are new to Harness ECS support, go to [ECS deployments](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/aws/ecs/ecs-deployment-tutorial.md).

Perform the following step to add the ECS Run Task step to your pipeline:
1. In your stage, in **Execution**, select **Add Step**, and then select **ECS Run Task**.

### Task definitionDirect link to heading(task-definition)

There are two ways to add the ECS task definition to the Harness service:
- **Task Definition**: Add a connection to the task definition file in a remote Git repository, local Harness File Store, or object storage \(AWS S3\).
- **Task Definition ARN**: Add the task definition ARN.
 - The task definition ARN points to an existing task created and available in the AWS cluster with the required definition.
 - The task definition will be fetched using the task ARN provided and added to the ECS service configuration provided in the Harness ECS service Service Definition.
 - During deployment, the required task is deployed with the desired count provided in the Service Definition.

Go to [ECS Task Definitions](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/task_definitions.md) to review the AWS documentation on ECS task definitions.

### ECS Run Task request definitionDirect link to heading(ecs-run-task-request-definition)

In **ECS Run Task Request Definition**, you can customize how Amazon ECS places tasks using placement constraints and placement strategies just like using a Capacity provider strategy in the ECS console.

All of the parameters supported by the [RunTask API](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_RunTask.md) can be updated using the **ECS Run Task Request Definition**.

### Skip steady-state checkDirect link to heading(skip-steady-state-check)

The skip steady-state check setting controls how Harness monitors task execution after triggering:
- When the **Skip Steady-State Check** is not selected: Harness waits for the ECS tasks to reach the `RUNNING` state, but does not wait for them to complete \(that is, transition to `STOPPED`\). Harness does not check if the tasks succeed or fail after reaching the RUNNING state. A task may enter the `RUNNING` state and still fail afterward.
- When the **Skip Steady-State Check** is selected: Harness ensures that the ECS tasks were triggered successfully but does not wait for the tasks to enter the `RUNNING` state.

## Advanced settingsDirect link to heading(advanced-settings)

In **Advanced**, you can use the following options:
- [Delegate Selector](../../../../../harness-platform/use-harness-platform/delegates/delegate/manage-delegates/select-delegates-with-selectors.md)
- [Conditional Execution](../../../../../harness-platform/use-harness-platform/pipelines/step-skip-condition-settings.md)
- [Failure Strategy](../../../../../harness-platform/use-harness-platform/pipelines/failure-handling/define-a-failure-strategy-on-stages-and-steps.md)
- [Looping Strategy](../../../../../harness-platform/use-harness-platform/pipelines/looping-strategies/looping-strategies-matrix-repeat-and-parallelism.md)
- [Policy Enforcement](../../../../../harness-platform/use-harness-platform/governance/policy-as-code/harness-governance-overview.md)

## Next stepsDirect link to heading(next-steps)
- Go to [ECS deployments](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/aws/ecs/ecs-deployment-tutorial.md) to set up a complete ECS deployment pipeline.
- Go to [Deployment concepts](../../../../../continuous-delivery/use-continuous-delivery/manage-deployments/deployment-concepts.md) to understand the deployment strategies available for ECS.
- Go to [ECS deployment strategies](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/aws/ecs/ecs-deployment-tutorial.md) to learn how to use rolling, canary, and blue-green strategies with the ECS Run Task step.

| [Previous ECS deployments overview](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/aws/ecs/ecs-deployment-tutorial.md) | [Next ECS basic deployments with phased traffic shifting and scaling](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/aws/ecs/ecs-canary-phased-traffic-shift.md) |

Last updated 4 days ago

Was this helpful?
```
Deploying..

TaskDefinition: arn:aws:ecs:us-east-1:012345678910:task-definition/task-auto:1899

 ECS Task Request Definition Content
launchType: FARGATE
networkConfiguration:
 awsvpcConfiguration:
  securityGroups:
  - sg-afc848e7
  subnets:
  - subnet-9757dc98
  assignPublicIp: ENABLED
count: null
Triggering 1 tasks with task definition task-auto:1899
1 Tasks were triggered successfully and 0 failures were received.
Task => arn:aws:ecs:us-east-1:012345678910:task/ecs-cluster-3/c1d7b47aa35c4a6d94b466c429aa6846 succeeded
Skipped Steady State Check
Success.
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

In addition to deploying tasks as part of your standard ECS deployment, you can use the ECS Run Task step to run individual tasks separately in your ECS pipelines.

The ECS Run Task step is available in all ECS [deployment strategies](../../../../../continuous-delivery/use-continuous-delivery/manage-deployments/deployment-concepts.md).

Go to [Running tasks from AWS](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs_run_task.md) to learn more about running ECS tasks.

An example of when you run a task separately is a one-time or periodic batch job that does not need to keep running or restart when it finishes.