---
title: "ecs-container-cpu-hog"
path: /resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-container-cpu-hog.md
depth: 5
in_degree: 8
out_degree: 13
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **CPU pressure on the workload:** When a fraction of replicas is CPU-saturated, do remaining replicas absorb the traffic without breaching latency SLOs?
- **Autoscaling:** Does the CPU-based scaling policy fire and add capacity within the expected window?
- **Noisy-neighbour isolation:** Does CPU pressure on one container affect sibling containers on the same task or host, and is that acceptable?
- **Circuit breaker engagement:** Does the application's internal circuit breaker engage when downstream latency rises because of CPU starvation?
- **Recovery time:** When the stress ends, how quickly does latency return to baseline?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **Target ECS service or cluster:** `CLUSTER_NAME` exists in `REGION` and uses the EC2 launch type. If `SERVICE_NAME` is set, the fault selects from that service's running tasks.
- **Container instances are SSM-managed:** Every EC2 container instance is registered with AWS Systems Manager. Go to [Setting up Systems Manager](https://docs.aws.amazon.com/systems-manager/latest/userguide/systems-manager-setting-up.md) to enable SSM.
- **ECS container metadata enabled:** Container metadata must be enabled on the cluster so the fault can locate the target container on each host. Go to [Container metadata file](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/container-metadata.md) to enable it; if your task is older than the change, restart it to populate the metadata directory.

### PermissionsDirect link to heading(permissions)

The IAM principal the fault authenticates as needs the following AWS actions.

Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the combined permissions that cover every AWS fault.

### AuthenticationDirect link to heading(authentication)

The fault authenticates with a Harness file secret in `AWS_AUTHENTICATION_SECRET`, an IAM role for the chaos service account \(IRSA\), or a role in `ASSUME_ROLE_ARN`. Go to [AWS fault authentication](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/authentication.md) to set one up.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add ECS container CPU hog to an experiment in Chaos Studio.

**Required**

Tunable

Description

Default

`CLUSTER_NAME`

Name of the target ECS cluster.

`REGION`

AWS region that hosts the ECS cluster \(for example `us-east-1`\).

**Targeting**

`SERVICE_NAME`

Name of the target ECS service. When set, the fault selects `TASK_REPLICA_AFFECTED_PERC` of the service's running tasks; leave empty to target all running tasks in the cluster.

`""`

`TASK_REPLICA_AFFECTED_PERC`

Percentage of running tasks to stress when `SERVICE_NAME` is set.

`100`

**Chaos**

`CPU_CORES`

Number of CPU cores to stress inside each affected container.

`1`

`CPU_LOAD`

Load percentage applied to each core \(0-100\).

`TOTAL_CHAOS_DURATION`

Duration of the fault in seconds.

`60`

`INSTALL_DEPENDENCIES`

Install the stress tooling on each container instance if missing. Set to `false` when your AMI already has it and you want to skip the install step.

`true`

`DEFAULT_HEALTH_CHECK`

When `true`, the fault runs additional checks against ECS to verify task health before and after the stress.

`false`

`SEQUENCE`

Order in which multiple tasks are stressed: `parallel` issues the stress on all selected tasks at once; `serial` does so one at a time.

`parallel`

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

The fault resolves the running tasks for `SERVICE_NAME` \(or all tasks in `CLUSTER_NAME`\), picks `TASK_REPLICA_AFFECTED_PERC` of them, and dispatches a CPU-stress command via AWS Systems Manager Run Command to the EC2 host of each selected task. The command is scoped to the target container via ECS container metadata, runs for `TOTAL_CHAOS_DURATION` seconds, and is cleaned up at the end.
- The targeted containers' CPU utilization rises to the configured `CPU_LOAD` across `CPU_CORES` cores.
- Application latency rises in proportion to the CPU pressure; clients may see slower responses or timeouts.
- ECS CloudWatch metrics for the service \(CPUUtilization\) reflect the elevated usage on the affected tasks.
- Other containers on the same EC2 host may experience noisy-neighbour effects depending on cgroup limits.
- Health checks may fail under sustained pressure, triggering ECS to replace tasks.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Application latency:** Use an [HTTP probe](../../../../../resilience-testing/chaos-testing/probes/http-probe.md) and assert percentile latency SLOs.
- **CPU utilization:** Use a [Prometheus probe](../../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on `aws_ecs_cpu_utilization` for the affected service.
- **Autoscaling alarms:** Confirm CPU-based scaling policy alarms fire when expected.
- **Task lifecycle:** Use a [command probe](../../../../../resilience-testing/chaos-testing/probes/command-probe.md) that runs `aws ecs describe-tasks` and asserts task health.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm CPU pressure is applied to the targeted containers:
1. Check CPU utilization metrics. In the AWS console \(CloudWatch → ECS → ClusterName → ServiceName\), `CPUUtilization` should rise sharply during the chaos window and fall after recovery.
2. Inspect SSM command status.
During the fault, you should see in-progress commands on the affected container instances.
3. List affected tasks before and after.
Task ARNs should match across the chaos window unless health checks killed and replaced them.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The chaos pod terminates the stress process on each host. CPU returns to baseline.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio cancels the SSM command and stops the stress.
- **Manual recovery:** If the fault exits before cleanup runs, you can stop the stress process by sending `aws ssm send-command --document-name AWS-RunShellScript --parameters 'commands=["pkill -f stress"]'` to the affected hosts.
- **Workload recovery:** Tasks killed by health checks during the stress are rescheduled by the ECS service controller; no manual intervention is needed.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **EC2 launch type only:** The fault uses SSM Run Command against the underlying EC2 host. Fargate has no exposed host; use [ECS Fargate CPU hog](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/fargate/ecs-fargate-cpu-hog.md).
- **Container metadata must be enabled:** Without ECS container metadata, the fault cannot locate the target container on the host.
- **SSM-managed hosts only:** Container instances that are not SSM-registered cannot be reached.
- **Linux-only:** The stress tooling installed by `INSTALL_DEPENDENCIES=true` is Linux-only.
- **Cross-region targeting:** A single experiment targets one region \(the value of `REGION`\).
* * *

## TroubleshootingDirect link to heading(troubleshooting)

ECS container CPU hog fails with AccessDeniedException

The credentials supplied to the chaos pod do not have the required ECS or SSM permissions. Confirm the IAM policy attached to the user, role, or IRSA service account includes `ecs:DescribeServices`, `ecs:DescribeTasks`, `ecs:ListContainerInstances`, `ssm:SendCommand`, and `ssm:GetCommandInvocation`. When using `ASSUME_ROLE_ARN`, also confirm the source identity is trusted to assume the role. Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the actions each fault needs.

ECS container CPU hog reports the container instance is not SSM-managed

The fault uses AWS Systems Manager Run Command on the underlying EC2 host. Confirm the SSM Agent is installed and running on the host, the host has an instance profile with `AmazonSSMManagedInstanceCore` \(or equivalent\), and the host appears in `aws ssm describe-instance-information`. After enabling SSM the instance may take a few minutes to register.

ECS container CPU hog reports container metadata is missing

ECS container metadata must be enabled on the cluster for the fault to find the target container on the host. Enable container metadata in the ECS agent configuration \(`ECS_ENABLE_CONTAINER_METADATA=true`\) on each container instance, then restart the agent. Existing tasks may need to be restarted to populate the metadata directory.

CPU utilization rises but the application keeps serving traffic normally

The most common causes are: `CPU_CORES` is small relative to the task's CPU allocation \(raise `CPU_CORES` or `CPU_LOAD`\); the load balancer routed traffic away from the stressed tasks because of failing health checks \(verify with target group health\); or the application is IO-bound and not CPU-bound. Choose a different fault \(memory hog, IO stress\) if CPU pressure is not the right signal.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [ECS container memory hog](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-container-memory-hog.md): Stress memory inside containers instead of CPU.
- [ECS container IO stress](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-container-io-stress.md): Stress filesystem IO inside containers.
- [ECS Fargate CPU hog](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/fargate/ecs-fargate-cpu-hog.md): CPU stress for Fargate tasks \(different mechanism\).

| [Previous ECS Agent Stop](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-agent-stop.md) | [Next ECS Container HTTP Latency](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-container-http-latency.md) |

Last updated 12 days ago

Was this helpful?
```
{
 "Version": "2012-10-17",
 "Statement": [
  {
   "Effect": "Allow",
   "Action": [
    "ecs:DescribeClusters",
    "ecs:DescribeServices",
    "ecs:DescribeTasks",
    "ecs:ListTasks",
    "ecs:ListContainerInstances",
    "ecs:DescribeContainerInstances"
   ],
   "Resource": "*"
  },
  {
   "Effect": "Allow",
   "Action": [
    "ssm:SendCommand",
    "ssm:CancelCommand",
    "ssm:GetCommandInvocation",
    "ssm:DescribeInstanceInformation",
    "ssm:CreateDocument",
    "ssm:DeleteDocument"
   ],
   "Resource": "*"
  },
  {
   "Effect": "Allow",
   "Action": [
    "ec2:DescribeInstances",
    "ec2messages:AcknowledgeMessage",
    "ec2messages:DeleteMessage",
    "ec2messages:FailMessage",
    "ec2messages:GetEndpoint",
    "ec2messages:GetMessages",
    "ec2messages:SendReply"
   ],
   "Resource": "*"
  }
 ]
}
```
```bash
aws ssm list-command-invocations \

 --region <region> \

 --details \

 --filters "key=Status,value=InProgress"
```
```bash
aws ecs list-tasks --cluster <cluster> --service-name <service> --desired-status RUNNING --region <region>
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

ECS container CPU hog stresses `CPU_CORES` cores at `CPU_LOAD` percent inside a percentage of running ECS tasks \(EC2 launch type\) for a configurable duration. The fault discovers the EC2 container instances hosting the target tasks and runs CPU-stress commands inside the relevant containers via AWS Systems Manager Run Command on each host, scoped by ECS container metadata. The chaos stops automatically at the end of the fault and the affected processes are cleaned up on each host.

Use ECS container CPU hog to test how an ECS workload behaves under sustained CPU pressure that is contained to a subset of tasks: whether request latency degrades predictably, whether application-level circuit breakers shed load, whether autoscaling alarms fire, and whether multi-tenant noisy-neighbour isolation works as expected.

Property

Value

**Fault ID**

`ecs-container-cpu-hog`

**Target**

Containers in ECS tasks on the EC2 launch type

**Failure type**

Resource

**Chaos infrastructure**

Kubernetes

**Supported environments**

All except Amazon ECS on Fargate launch type and Windows container instances

**Reversible**

Yes. The fault removes its change on the instance when it ends.