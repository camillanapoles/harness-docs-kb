---
title: "ecs-update-task-role"
path: /resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-update-task-role.md
depth: 5
in_degree: 5
out_degree: 12
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Permission failure handling:** When the task can no longer call \(for example\) `s3:PutObject`, does the application return a clear error to the caller, or does it retry forever and burn threads?
- **Cross-service impact:** Does a permission failure in one service cascade into upstream timeouts, or is it isolated?
- **Audit trail:** Do CloudTrail and your SIEM detect the role change quickly, and is the alert wired to the on-call?
- **Default role hygiene:** When the task role is unset entirely, does the application detect the missing credentials and fail safe, or does it fall back to the EC2 instance role and continue silently?
- **Rollback safety:** Does the original task definition revision restore cleanly, and do new tasks recover the original permissions?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **Target ECS service:** `SERVICE_NAME` exists in `CLUSTER_NAME` within `REGION` and has a non-empty `taskRoleArn` \(otherwise removing the role has no effect\).
- **Chaos task role \(when used\):** If `TASK_ROLE` is set, the role exists in the same account and has a trust policy that allows ECS tasks to assume it \(`ecs-tasks.amazonaws.com`\).

### PermissionsDirect link to heading(permissions)

The IAM principal the fault authenticates as needs the following AWS actions.
- `ecs:DescribeServices` and `ecs:DescribeTaskDefinition` read the original revision.
- `ecs:RegisterTaskDefinition` and `ecs:DeregisterTaskDefinition` publish the chaos revision and clean up.
- `ecs:UpdateService` points the service at the chaos revision and back.
- `iam:PassRole` is required for both the task execution role and \(if set\) the chaos task role.

Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the combined permissions that cover every AWS fault.

### AuthenticationDirect link to heading(authentication)

The fault authenticates with a Harness file secret in `AWS_AUTHENTICATION_SECRET`, an IAM role for the chaos service account \(IRSA\), or a role in `ASSUME_ROLE_ARN`. Go to [AWS fault authentication](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/authentication.md) to set one up.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add ECS update task role to an experiment in Chaos Studio.

**Required**

Tunable

Description

Default

`CLUSTER_NAME`

Name of the target ECS cluster.

`SERVICE_NAME`

Name of the target ECS service.

`REGION`

AWS region that hosts the ECS cluster \(for example `us-east-1`\).

**Chaos**

`TASK_ROLE`

ARN of the IAM role to set as the chaos task role. Leave empty to remove the task role entirely.

`""`

`TASK_REPLICA_AFFECTED_PERC`

Percentage of task replicas to affect through the deployment \(used to compute `maximumPercent` for the chaos deployment\).

`100`

`TOTAL_CHAOS_DURATION`

Duration of the fault in seconds. The service runs on the chaos revision for this period.

`30`

`CHAOS_INTERVAL`

Delay in seconds between successive iterations when running for more than one cycle.

**Authentication**

`ASSUME_ROLE_ARN`

ARN of an IAM role to assume on top of the base credentials. Leave empty to use the base credentials directly.

`""`

`AWS_AUTHENTICATION_SECRET`

Identifier of the **File Secret in Harness Secret Manager** that contains the AWS credentials file. Not required when using IRSA.

`""`

The fault also supports the [common tunables](../../../../../resilience-testing/chaos-testing/chaos-faults/common-tunables.md) shared by every fault.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The fault reads the current task definition for `SERVICE_NAME`, registers a new revision with `taskRoleArn` set to `TASK_ROLE` \(or removed if empty\), updates the service to that revision, waits for `TOTAL_CHAOS_DURATION` seconds, then restores the original revision and deregisters the chaos revision.
- A new task definition revision is registered with the changed \(or empty\) task role.
- The service starts new tasks on the chaos revision; old tasks are drained according to the deployment configuration.
- New tasks call AWS APIs under `TASK_ROLE` \(or with no task role at all\). Any API call that the original role permitted but the chaos role does not begins to fail with `AccessDeniedException`.
- CloudWatch metrics and application error counters reflect the new permission failures.
- CloudTrail records the role change via the `RegisterTaskDefinition` and `UpdateService` calls.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Application errors:** Use a [Prometheus probe](../../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on application-level error counters \(HTTP 5xx, custom AWS-call error counters\) to detect the permission failures.
- **CloudWatch metric:** If you publish metrics on AWS-call success/failure \(recommended\), assert the failure metric spikes during the fault and returns to baseline afterwards.
- **CloudTrail:** Use a [command probe](../../../../../resilience-testing/chaos-testing/probes/command-probe.md) that queries CloudTrail for `AccessDenied` events tied to the affected service identity.
- **Deployment status:** Use `aws ecs describe-services --query "services[].deployments"` to confirm the deployment rolled over and back cleanly.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the task role changed and then restored:
1. Inspect the active task definition.
The active revision should change at the start of the chaos window and return to the original revision at the end.
2. Inspect the task role on the active task definition.
During the fault this should be `TASK_ROLE` \(or unset\). After recovery it should be the original ARN.
3. Inspect CloudTrail for permission failures.
Look for repeated `AccessDenied` events during the chaos window.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The chaos pod calls `UpdateService` with the original task definition revision and waits for the rollout to start. The chaos revision is deregistered.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio also triggers the restore-and-deregister cleanup.
- **Manual recovery:** If the fault exits before cleanup, set the service back to the original revision manually with `aws ecs update-service --task-definition <original-arn>` and deregister the chaos revision.
- **Workload recovery:** Application-level state that was not persisted because of permission failures during the chaos window is not recreated automatically; replay or reconciliation may be required.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Task execution role is not changed:** The fault changes `taskRoleArn` only. To test failures of the image pull or log push \(which use `executionRoleArn`\), use a different chaos or change the role manually.
- **Existing tasks keep their original role:** Tasks already running keep their original credentials; only new tasks scheduled during the chaos window use `TASK_ROLE`. Combine with [ECS task stop](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-task-stop.md) to force a rollover.
- `iam:PassRole`**is required:** The chaos infrastructure must be allowed to pass `TASK_ROLE` \(and the existing task execution role\) to ECS; otherwise registration fails.
- **Single service per experiment:** Use multiple experiments to target multiple services.
- **Cross-region targeting:** A single experiment targets one region \(the value of `REGION`\).
* * *

## TroubleshootingDirect link to heading(troubleshooting)

ECS update task role fails with AccessDeniedException iam:PassRole

The IAM principal of the chaos pod cannot pass `TASK_ROLE` \(or the existing task execution role\) to ECS. Add `iam:PassRole` on the role ARNs to the policy attached to the IRSA service account or the assumed role. The policy condition should allow `PassRole` for the specific role ARNs used by the service. Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the actions each fault needs.

Application does not show permission failures during the chaos window

The most common causes are: the application caches AWS SDK credentials for the lifetime of the task \(existing tasks keep their original role; new tasks get `TASK_ROLE`\); the affected API calls happen to be allowed by both the original and the chaos role; or the deployment did not roll over because of low `maximumPercent`. Force a rollover with ECS task stop, or choose a `TASK_ROLE` that explicitly denies the action you want to test.

New tasks fail to start because they cannot assume the chaos role

`TASK_ROLE` must trust the `ecs-tasks.amazonaws.com` service principal. Update the chaos role's trust policy to include `sts:AssumeRole` from `ecs-tasks.amazonaws.com`, then rerun the experiment. You can verify with `aws iam get-role --role-name <role-name>` that `AssumeRolePolicyDocument` lists the service.

Service is left on the chaos task definition after the experiment

If the experiment was stopped during cleanup, the service may still be on the chaos revision. Roll it back, then deregister the chaos revision:

The original task definition ARN is recorded in the chaos pod logs.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [ECS update container resource limit](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-update-container-resource-limit.md): Modify container CPU and memory limits.
- [ECS update container timeout](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-update-container-timeout.md): Modify container start and stop timeouts.
- [ECS invalid container image](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-invalid-container-image.md): Swap the container image to break image pulls.

| [Previous ECS Update Container Timeout](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-update-container-timeout.md) | [Next Fargate](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/fargate.md) |

Last updated 12 days ago

Was this helpful?
```
{
 "Version": "2012-10-17",
 "Statement": [
  {
   "Effect": "Allow",
   "Action": [
    "ecs:DescribeServices",
    "ecs:DescribeTaskDefinition",
    "ecs:RegisterTaskDefinition",
    "ecs:DeregisterTaskDefinition",
    "ecs:UpdateService",
    "ecs:ListTasks",
    "ecs:DescribeTasks"
   ],
   "Resource": "*"
  },
  {
   "Effect": "Allow",
   "Action": [
    "iam:PassRole"
   ],
   "Resource": "*"
  }
 ]
}
```
```bash
aws ecs describe-services \

 --cluster <cluster> \

 --services <service> \

 --query "services[].taskDefinition"
```
```bash
aws ecs describe-task-definition \

 --task-definition <active-arn> \

 --query "taskDefinition.taskRoleArn"
```
```bash
aws cloudtrail lookup-events \

 --lookup-attributes AttributeKey=Username,AttributeValue=<role-name-of-task> \

 --region <region>
```
```bash
aws ecs update-service --cluster <cluster> --service <service> --task-definition <original-task-definition-arn>
aws ecs deregister-task-definition --task-definition <chaos-task-definition-arn>
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

ECS update task role registers a new revision of the target service's task definition with the IAM task role swapped to `TASK_ROLE` \(or removed if `TASK_ROLE` is empty\), updates the service to that revision for a configurable duration, then re-registers and restores the original revision. New tasks scheduled during the chaos window run under the chaos task role and any application call that depended on the original role's permissions starts failing with `AccessDeniedException`.

Use ECS update task role to test how a workload behaves when its IAM identity loses permissions: whether the application surfaces a clear error, whether retries and circuit breakers protect downstream systems, and whether monitoring catches the regression.

Property

Value

**Fault ID**

`ecs-update-task-role`

**Target**

ECS services

**Failure type**

Configuration

**Chaos infrastructure**

Kubernetes

**Supported environments**

All

**Reversible**

Yes. The fault restores the original task definition revision when it ends.