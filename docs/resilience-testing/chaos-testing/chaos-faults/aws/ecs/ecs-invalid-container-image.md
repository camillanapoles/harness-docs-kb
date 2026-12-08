---
title: "ecs-invalid-container-image"
path: /resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-invalid-container-image.md
depth: 5
in_degree: 4
out_degree: 13
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Deployment circuit breaker:** When new tasks cannot start, does the ECS deployment circuit breaker \(`deploymentCircuitBreaker.enable=true`\) roll back automatically, and within what window?
- **Failure alerting:** Do alarms on `RunningTaskCount`, `PendingTaskCount`, or service events fire and reach the on-call within the SLA?
- **Customer impact during stalled deployment:** Does the existing healthy task continue to serve traffic while the bad deployment is stuck, or does the load balancer mark the service unhealthy because of the stuck pending tasks?
- **Registry permissions:** Does a regression in registry IAM \(for example a missing `ecr:GetDownloadUrlForLayer` permission\) produce the same symptoms, and is the runbook to detect that ready?
- **Rollback procedure:** Is your manual rollback runbook still accurate when applied under time pressure during a broken deployment?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **Target ECS service:** `SERVICE_NAME` exists in `CLUSTER_NAME` within `REGION` and has at least one running task at the start of the experiment.
- **Service can register new task definition revisions:** The task execution role on the service has permission to pull from your default registry \(the fault re-uses the existing role and only swaps the image\).

### PermissionsDirect link to heading(permissions)

The IAM principal the fault authenticates as needs the following AWS actions.
- `ecs:DescribeServices` and `ecs:DescribeTaskDefinition` are used to read the original task definition.
- `ecs:RegisterTaskDefinition` and `ecs:DeregisterTaskDefinition` are used to publish the chaos revision and clean up afterwards.
- `ecs:UpdateService` is used to point the service at the chaos revision and back.
- `iam:PassRole` is required to re-register the task definition with the same task execution role.

Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the combined permissions that cover every AWS fault.

### AuthenticationDirect link to heading(authentication)

The fault authenticates with a Harness file secret in `AWS_AUTHENTICATION_SECRET`, an IAM role for the chaos service account \(IRSA\), or a role in `ASSUME_ROLE_ARN`. Go to [AWS fault authentication](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/authentication.md) to set one up.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add ECS invalid container image to an experiment in Chaos Studio.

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

`IMAGE`

Image to inject in the chaos task definition revision. The default value is treated as an obviously invalid reference. Override only if you need to test with a specific bad image \(for example a non-existent ECR tag\).

`nginx`

`TASK_REPLICA_AFFECTED_PERC`

Percentage of task replicas to affect through the deployment \(used to compute `maximumPercent` for the chaos deployment\).

`100`

`TOTAL_CHAOS_DURATION`

Duration of the fault in seconds. The service runs on the chaos revision for this period before the original revision is restored.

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

The fault reads the current task definition for `SERVICE_NAME`, registers a new revision with the container image swapped to `IMAGE`, calls `UpdateService` to point the service at the chaos revision, waits for `TOTAL_CHAOS_DURATION` seconds, then calls `UpdateService` again with the original revision and deregisters the chaos revision.
- A new task definition revision is registered with the invalid image.
- The service deployment starts launching tasks on the new revision; those tasks transition to `STOPPED` with a stopped reason of `CannotPullContainerError` \(or registry-specific error if the image is private without permissions\).
- Depending on `deploymentCircuitBreaker.enable` on the service, the deployment either stays in `IN_PROGRESS` indefinitely or rolls back automatically.
- Existing healthy tasks \(on the original revision\) continue to serve traffic while ECS retries the new revision, up to the `maximumPercent` cap.
- CloudWatch service events report repeated task start failures.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Application availability:** Use an [HTTP probe](../../../../../resilience-testing/chaos-testing/probes/http-probe.md) against the service endpoint to confirm existing healthy tasks continue to serve traffic during the bad deployment.
- **Deployment status:** Use a [command probe](../../../../../resilience-testing/chaos-testing/probes/command-probe.md) that runs `aws ecs describe-services --query "services[].deployments"` and asserts the deployment circuit breaker triggers a rollback \(or asserts that the deployment is stuck, depending on the expected behaviour\).
- **Failed tasks:** Use a [Prometheus probe](../../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on `aws_ecs_pending_task_count` to detect the buildup of failed task attempts.
- **Service events:** Inspect `aws ecs describe-services --query "services[].events"` for repeated `(service ...) was unable to place a task` messages.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm tasks fail to start and the service eventually returns to the original revision:
1. Inspect deployment list.
During the fault you should see two deployments: the new \(PRIMARY\) deployment on the chaos revision with `pendingCount > 0` and `failedTasks > 0`, and the existing deployment on the original revision serving traffic.
2. Inspect stopped tasks for failure reason.
The reason should mention `CannotPullContainerError` or `ImagePullBackOff`-like message.
3. After recovery, confirm the original revision is active.
The active task definition ARN should match the pre-fault revision.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The chaos pod calls `UpdateService` with the original task definition revision and waits for at least one task on that revision to reach `RUNNING`. The chaos revision is then deregistered.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio also triggers the restore-and-deregister cleanup.
- **Manual recovery:** If the fault exits before cleanup runs, list task definition revisions with `aws ecs list-task-definitions --family-prefix <family>` and either roll the service back manually or deregister the chaos revision.
- **Workload recovery:** No data loss is expected because the original revision keeps running on at least the minimum healthy percent of tasks; new tasks resume on recovery.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Service must have a task definition:** Standalone tasks \(no service\) cannot be targeted by the fault.
- **Requires task execution role permission:** The fault re-registers the task definition with the same task execution role; if that role is restricted such that it cannot publish a new revision \(rare\), registration will fail.
- **Single service per experiment:** Use multiple experiments to target multiple services with different bad images.
- **maximumPercent constraints:** If the service has `maximumPercent=100`, ECS will not start new tasks until existing tasks are stopped; the bad deployment may not surface until the minimum healthy percent allows it.
- **Cross-region targeting:** A single experiment targets one region \(the value of `REGION`\).
* * *

## TroubleshootingDirect link to heading(troubleshooting)

ECS invalid container image fails with AccessDeniedException

The credentials supplied to the chaos pod do not have the required ECS or IAM permissions. Confirm the IAM policy attached to the user, role, or IRSA service account includes `ecs:DescribeServices`, `ecs:DescribeTaskDefinition`, `ecs:RegisterTaskDefinition`, `ecs:DeregisterTaskDefinition`, `ecs:UpdateService`, and `iam:PassRole` for the task execution role used by the target service. Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the actions each fault needs.

ECS invalid container image deployment does not stall as expected

The most common causes are: the service has deployment circuit breaker enabled with a low failure threshold, so ECS rolled the service back almost immediately; the `IMAGE` value happens to be a valid pullable reference in your environment \(the default `nginx` will pull successfully on most clusters since Docker Hub is reachable\); or the service has very low `maximumPercent` so ECS never tried to schedule new tasks. Override `IMAGE` with an obviously invalid value such as `public.ecr.aws/nonexistent/nope:does-not-exist`, or disable the circuit breaker during the experiment.

Existing healthy tasks were terminated during the chaos window

The service's deployment configuration has `minimumHealthyPercent=0` or very low, which lets ECS drain healthy tasks before the new tasks are ready. Increase `minimumHealthyPercent` to `50` or higher on the service before running the fault, so that the existing revision continues to serve traffic while the new revision fails.

ECS invalid container image does not deregister the chaos revision

Cleanup deregisters the chaos task definition revision after the service has switched back. If the fault exits before that point or the deregister call fails on permissions, the chaos revision remains in `INACTIVE` state in the family \(no harm\). Deregister it manually with `aws ecs deregister-task-definition --task-definition <family>:<revision>` if you want to keep the revision list tidy.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [ECS update container resource limit](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-update-container-resource-limit.md): Modify container resource limits in a new revision.
- [ECS update container timeout](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-update-container-timeout.md): Modify container start/stop timeouts in a new revision.
- [ECS update task role](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-update-task-role.md): Swap the task role to test permission failures.

| [Previous ECS Instance Stop](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-instance-stop.md) | [Next ECS Network Restrict](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-network-restrict.md) |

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

 --region <region> \

 --query "services[].deployments"
```
```bash
aws ecs list-tasks --cluster <cluster> --service-name <service> --desired-status STOPPED --region <region>
aws ecs describe-tasks --cluster <cluster> --tasks <arn> --region <region> \

 --query "tasks[].[stoppedReason,containers[0].reason]"
```
--query "services[].taskDefinition"
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

ECS invalid container image registers a new revision of the target service's task definition with an invalid container image \(`IMAGE`, default `nginx` with a deliberately wrong tag in practice\), updates the service to that revision for a configurable duration, then re-registers the original revision and restores the service. The new tasks fail to start with `CannotPullContainerError` and the service deployment stalls until the fault ends.

Use ECS invalid container image to test how a deployment behaves when the build pipeline produces a broken image, when an image-tag or registry permission changes break image pulls, and to verify that deployment circuit breakers, alerting, and rollback playbooks all work as expected.

Property

Value

**Fault ID**

`ecs-invalid-container-image`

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