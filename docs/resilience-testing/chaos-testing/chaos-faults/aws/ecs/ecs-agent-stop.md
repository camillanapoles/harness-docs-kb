---
title: "ecs-agent-stop"
path: /resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-agent-stop.md
depth: 5
in_degree: 3
out_degree: 13
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Scheduler resilience:** When every agent in a cluster disconnects, does the ECS scheduler wait for reconnection, or does it move tasks to a different cluster?
- **In-flight deployment behaviour:** If a service update is rolling out when agents disconnect, does the deployment stall safely and resume when agents return?
- **Container instance lifecycle:** Do container instances reconnect cleanly when the agent is restored, and do running tasks resume reporting normally?
- **Operational alerting:** Does your alerting fire when container instances report `AGENT_DISCONNECTED`, and is the runbook for "ECS agent down" still accurate?
- **CI / autoscaling backpressure:** Does upstream CI or autoscaling that relies on ECS API responses degrade gracefully when the agent is unavailable, or does it cascade?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **Target ECS cluster:** `CLUSTER_NAME` exists in `REGION` and uses the EC2 launch type \(the fault is not applicable to Fargate-only clusters, which have no agent process to stop\).
- **Container instances are SSM-managed:** Every EC2 container instance is registered with AWS Systems Manager \(the SSM Agent is running and the host has an instance profile with SSM permissions\). Go to [Setting up Systems Manager](https://docs.aws.amazon.com/systems-manager/latest/userguide/systems-manager-setting-up.md) to enable SSM.

### PermissionsDirect link to heading(permissions)

The IAM principal the fault authenticates as needs the following AWS actions.
- `ecs:DescribeClusters`, `ecs:ListContainerInstances`, and `ecs:DescribeContainerInstances` are used to discover the EC2 hosts behind the cluster.
- `ssm:SendCommand` and related SSM actions are used to stop the `ecs-agent` service on each host.
- `ec2messages:*` are the legacy messaging permissions still required for SSM Run Command on older instance roles.

Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the combined permissions that cover every AWS fault.

### AuthenticationDirect link to heading(authentication)

The fault authenticates with a Harness file secret in `AWS_AUTHENTICATION_SECRET`, an IAM role for the chaos service account \(IRSA\), or a role in `ASSUME_ROLE_ARN`. Go to [AWS fault authentication](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/authentication.md) to set one up.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add ECS agent stop to an experiment in Chaos Studio.

**Required**

Tunable

Description

Default

`CLUSTER_NAME`

Name of the target ECS cluster.

`REGION`

AWS region that hosts the ECS cluster \(for example `us-east-1`\).

**Chaos**

`TOTAL_CHAOS_DURATION`

Duration of the fault in seconds. The agent stays stopped for this period.

`30`

`SEQUENCE`

Order in which multiple container instances are targeted: `parallel` stops the agent on all hosts at once; `serial` stops them one host at a time.

`parallel`

**Authentication**

`ASSUME_ROLE_ARN`

ARN of an IAM role to assume on top of the base credentials. Leave empty to use the base credentials directly.

`""`

The fault also supports the [common tunables](../../../../../resilience-testing/chaos-testing/chaos-faults/common-tunables.md) shared by every fault.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The fault discovers every container instance in `CLUSTER_NAME` within `REGION`, stops the `ecs-agent` service on each underlying EC2 host for `TOTAL_CHAOS_DURATION` seconds, then restarts the agent and waits for each container instance to return to the `ACTIVE` connection state.
- Container instances transition from `ACTIVE` with `agentConnected=true` to `ACTIVE` with `agentConnected=false` \(also reported in the ECS console as `AGENT_DISCONNECTED`\).
- Already-running tasks continue to run on each container instance because the workload itself is unaffected; only the control-plane channel is severed.
- New `RunTask` or `StartTask` calls targeting these container instances fail or queue, because the scheduler cannot reach the agent.
- A service deployment that was already rolling out pauses; deployments that begin during the fault are blocked.
- ECS CloudWatch metrics \(for example `ContainerInstance` health and `Service` event counts\) reflect the disconnection.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Agent connectivity:** Use a [command probe](../../../../../resilience-testing/chaos-testing/probes/command-probe.md) that runs `aws ecs describe-container-instances --cluster <cluster> --container-instances <arn>` and asserts on `agentConnected`.
- **Scheduler responsiveness:** Use a command probe that calls `aws ecs run-task` against the cluster and asserts the call fails during the fault and succeeds afterwards.
- **In-flight deployments:** Use a [Prometheus probe](../../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on `aws_ecs_running_task_count` or `aws_ecs_pending_task_count` to confirm the deployment paused and recovered.
- **Application availability:** Use an [HTTP probe](../../../../../resilience-testing/chaos-testing/probes/http-probe.md) against the service endpoint to confirm running tasks continue to serve traffic during the fault.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the agent is disconnected and then reconnected:
1. Inspect container instance connectivity.
During the fault `agentConnected` should be `false`. After `TOTAL_CHAOS_DURATION` it should return to `true`.
2. Confirm tasks keep running.
The running task list should remain stable during the fault.
3. Verify the scheduler regains placement after recovery.
This call should succeed only after the agent has reconnected.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The chaos pod starts the `ecs-agent` service on each container instance and polls until every host reports `agentConnected=true`.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio triggers the same start call.
- **Manual recovery:** If the fault exits before issuing the start call, restart the agent on each affected host with `sudo systemctl start ecs` \(Amazon Linux 2 / Amazon Linux 2023\) or `sudo start ecs` \(older AMIs\). The agent reconnects automatically once running.
- **Workload recovery:** Running tasks should not need recovery because they were never interrupted; verify deployment status if a rollout was in flight.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Fargate is not affected:** Fargate tasks have no exposed agent process; the fault is meaningful only on container instances under the EC2 launch type.
- **All container instances in the cluster are affected:** The fault does not filter by tag, AZ, or service. Use a dedicated test cluster or a `serial` sequence if you need a smaller blast radius.
- **SSM-managed hosts only:** Container instances that are not registered with SSM cannot be reached; the fault skips them and reports the host as unaffected.
- **Already-running tasks keep running:** The fault tests scheduler / control-plane resilience, not workload availability. Pair it with a workload-level fault if you also want to test task-level disruption.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

ECS agent stop fails with AccessDeniedException

The credentials supplied to the chaos pod do not have the required ECS and SSM permissions. Confirm the IAM policy attached to the IRSA role \(or the role assumed via `ASSUME_ROLE_ARN`\) includes `ecs:DescribeClusters`, `ecs:ListContainerInstances`, `ecs:DescribeContainerInstances`, `ssm:SendCommand`, `ssm:GetCommandInvocation`, and `ssm:DescribeInstanceInformation`. When using `ASSUME_ROLE_ARN`, also confirm the source identity is trusted to assume the role. Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the actions each fault needs.

ECS agent stop reports container instance is not SSM-managed

The fault uses AWS Systems Manager Run Command to stop the agent process; the underlying EC2 container instance must be registered with SSM. Confirm the SSM Agent is installed and running on the host, the host has an instance profile with `AmazonSSMManagedInstanceCore` \(or equivalent\), and the host appears in `aws ssm describe-instance-information`. After enabling SSM the instance may take a few minutes to register.

ECS agent stop completes but container instance still shows agentConnected=true

The agent restart was so fast that the disconnection window was shorter than the ECS heartbeat interval \(typically 30 seconds\). Increase `TOTAL_CHAOS_DURATION` to at least 60 seconds and rerun the experiment. You can also confirm the SSM command actually ran by inspecting the command invocation in the AWS console under Systems Manager → Run Command.

Running tasks failed during ECS agent stop and did not recover

Tasks should not be terminated by the fault. If tasks died during the experiment, the most likely cause is a health check on the service that flapped because the deployment controller could not reach the agent; the service then replaced tasks once the agent reconnected. Verify the service events with `aws ecs describe-services` and consider lowering deployment health check sensitivity or pairing the fault with longer health-check grace periods.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [ECS instance stop](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-instance-stop.md): Stop the underlying EC2 container instance instead of just its agent.
- [ECS task stop](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-task-stop.md): Stop specific ECS tasks while leaving the cluster control plane untouched.
- [ECS network restrict](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-network-restrict.md): Restrict outbound or inbound network traffic for ECS services.

| [Previous ECS](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs.md) | [Next ECS Container CPU Hog](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-container-cpu-hog.md) |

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
    "ecs:ListContainerInstances",
    "ecs:DescribeContainerInstances"
   ],
   "Resource": "*"
  },
  {
   "Effect": "Allow",
   "Action": [
    "ec2:DescribeInstances"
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
aws ecs list-container-instances --cluster <cluster> --region <region>
aws ecs describe-container-instances \

 --cluster <cluster> \

 --container-instances <arn-1> <arn-2> \

 --query "containerInstances[].[ec2InstanceId,agentConnected]"
```
```bash
aws ecs list-tasks --cluster <cluster> --region <region> --desired-status RUNNING
```
```bash
aws ecs run-task \

 --task-definition <task-def> \

 --region <region>
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

ECS agent stop stops the `ecs-agent` process on every container instance registered to a target ECS cluster for a configurable duration. While the agent is down each container instance is reported as `AGENT_DISCONNECTED` and the ECS control plane can no longer place new tasks, send signals, or collect status from those instances. The tasks already running on the instances continue to run, but they become invisible to the scheduler until the agent is restored.

Use ECS agent stop to test how an ECS cluster behaves when the control plane temporarily loses contact with its data plane: whether the scheduler waits or fails over, whether a deployment in flight stalls, whether dependent CI or autoscaling logic times out gracefully, and whether the agent reconnects cleanly when the fault ends.

Property

Value

**Fault ID**

`ecs-agent-stop`

**Target**

ECS container instances

**Failure type**

State

**Chaos infrastructure**

Kubernetes

**Supported environments**

All except Amazon ECS on Fargate launch type

**Reversible**

Yes. The fault restarts the ECS agent when it ends.