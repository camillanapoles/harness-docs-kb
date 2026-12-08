---
title: "ecs-container-network-latency"
path: /resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-container-network-latency.md
depth: 5
in_degree: 3
out_degree: 11
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Timeout sizing:** When the network slows by `NETWORK_LATENCY` ms, do client timeouts fire correctly without cascading failures?
- **Retry storms:** Do retries amplify the latency into an outage, or does an exponential backoff calm the system?
- **User-perceived latency:** Does the application surface user-visible latency increases, and do dashboards reflect them?
- **Synchronous-call chains:** For services with deep synchronous call graphs, does the added latency push end-to-end latency over SLO?
- **Streaming workloads:** Do long-lived streams \(gRPC, WebSocket\) tolerate the latency change, or do they drop?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **Target ECS service or cluster:** `CLUSTER_NAME` exists in `REGION` and uses the EC2 launch type.
- **Container instances are SSM-managed:** Every EC2 container instance is registered with AWS Systems Manager.
- **ECS container metadata enabled.**

### PermissionsDirect link to heading(permissions)

The IAM principal the fault authenticates as needs the following AWS actions.

Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the combined permissions that cover every AWS fault.

### AuthenticationDirect link to heading(authentication)

The fault authenticates with a Harness file secret in `AWS_AUTHENTICATION_SECRET`, an IAM role for the chaos service account \(IRSA\), or a role in `ASSUME_ROLE_ARN`. Go to [AWS fault authentication](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/authentication.md) to set one up.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add ECS container network latency to an experiment in Chaos Studio.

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

Name of the target ECS service. When set, the fault selects `TASK_REPLICA_AFFECTED_PERC` of the service's running tasks.

`""`

`TASK_REPLICA_AFFECTED_PERC`

Percentage of running tasks to affect when `SERVICE_NAME` is set.

`100`

**Chaos**

`NETWORK_LATENCY`

Amount of one-way latency to inject \(in milliseconds\).

`2000`

`NETWORK_INTERFACE`

Network interface to apply the latency on, inside the container. `auto` discovers the primary egress interface automatically.

`auto`

`TOTAL_CHAOS_DURATION`

Duration of the fault in seconds.

`30`

`INSTALL_DEPENDENCIES`

Install the networking tooling on each container instance if missing.

`true`

`DEFAULT_HEALTH_CHECK`

When `true`, the fault runs additional checks against ECS to verify task health.

`false`

`SEQUENCE`

Order in which multiple tasks are stressed: `parallel` issues the rule on all selected tasks at once; `serial` does so one at a time.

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

The fault resolves the running tasks for `SERVICE_NAME` \(or all tasks in `CLUSTER_NAME`\), picks `TASK_REPLICA_AFFECTED_PERC` of them, and dispatches a network-latency rule via AWS Systems Manager Run Command to the EC2 host of each selected task. The rule is applied inside the target container on `NETWORK_INTERFACE` and held for `TOTAL_CHAOS_DURATION` seconds, then reversed.
- New network packets leaving the affected containers via `NETWORK_INTERFACE` are delayed by `NETWORK_LATENCY` ms.
- End-to-end request latency rises by approximately `NETWORK_LATENCY` ms per hop traversed by the affected interface.
- Application timeouts that were sized below the added latency begin to fire.
- CloudWatch latency metrics \(where exported\) rise on the affected service.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Application latency:** Use an [HTTP probe](../../../../../resilience-testing/chaos-testing/probes/http-probe.md) and assert percentile latency rises by approximately `NETWORK_LATENCY` ms during the fault.
- **Timeout failures:** Use a [Prometheus probe](../../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on application-level timeout counters.
- **Network metrics:** Use a Prometheus probe on `aws_ecs_network_tx_bytes` and `aws_ecs_network_rx_bytes` to confirm traffic continues but slowly.
- **Downstream dependency calls:** Use a Prometheus probe on retry counters to detect retry storms.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm latency rose and recovered:
1. Probe from a peer.
Request time should rise by approximately `NETWORK_LATENCY` ms during the chaos window.
2. Inspect the latency rule on the host \(via SSM\).
Output should show a netem rule during the chaos window and no chaos rule afterwards.
3. Inspect SSM command status.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The chaos pod removes the latency rule on each host.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio cancels the SSM command and removes the rule.
- **Manual recovery:** If the fault exits before the rule is removed, send an SSM command to clear the rule on the affected interface.
- **Workload recovery:** Long-lived TCP connections may benefit from a reset after the latency disappears if congestion windows are stuck at the higher RTT estimate.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **EC2 launch type only:** The fault uses SSM Run Command against the underlying EC2 host. Fargate is not supported.
- **Container metadata must be enabled.**
- **SSM-managed hosts only.**
- **Linux-only.**
- **One direction only:** Latency is applied on egress from the container on `NETWORK_INTERFACE`; return-path delays from peers are unaffected. Combine with a peer-side fault for round-trip emulation.
- **Cross-region targeting:** A single experiment targets one region \(the value of `REGION`\).
* * *

## TroubleshootingDirect link to heading(troubleshooting)

ECS container network latency fails with AccessDeniedException

The credentials supplied to the chaos pod do not have the required ECS or SSM permissions. Confirm the IAM policy attached to the user, role, or IRSA service account includes `ecs:DescribeServices`, `ecs:DescribeTasks`, `ssm:SendCommand`, and `ssm:GetCommandInvocation`. Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the actions each fault needs.

ECS container network latency reports interface not found

`NETWORK_INTERFACE=auto` attempts to find the container's primary egress interface; if discovery fails, supply an explicit name \(typically `eth0` inside the container\). Confirm the interface exists with `ip link show` inside the container \(via SSM exec\). For tasks with multiple ENIs, choose the correct interface for the traffic you want to slow.

Latency rule applied but client latency does not rise

The most common causes are: the affected interface is not the path the traffic takes \(set `NETWORK_INTERFACE` explicitly\); the rule was applied to a sibling task on the same host \(verify with the SSM command output\); the load balancer routed traffic away from the affected tasks because of failing health checks; or the application uses a long-lived TCP connection that was already established before the rule \(new packets on the existing connection still see the latency, but the application may be CPU-bound on a single connection\).

Latency rule remains after the chaos window

If the cleanup SSM command failed \(timeout, transient SSM error\), the rule may persist. Send an SSM `AWS-RunShellScript` command to the affected container instance that removes the `tc qdisc` rule from the root of the chosen network interface. The exact command is recorded in the chaos pod logs.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [ECS container network loss](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-container-network-loss.md): Drop packets instead of adding latency.
- [ECS container HTTP latency](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-container-http-latency.md): Add latency only to HTTP traffic on a specific port.
- [EC2 network latency](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-network-latency.md): Add latency at the EC2 host level instead of the container.

| [Previous ECS Container Memory Hog](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-container-memory-hog.md) | [Next ECS Container Network Loss](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-container-network-loss.md) |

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
curl -w "@curl-format.txt" -o /dev/null -s http://<service-endpoint>/healthz
```
```bash
aws ssm send-command \

 --region <region> \

 --document-name AWS-RunShellScript \

 --instance-ids <container-instance-id> \

 --parameters 'commands=["tc qdisc show dev '"$NETWORK_INTERFACE"'"]'
```
```bash
aws ssm list-command-invocations --region <region> --details --filters "key=Status,value=InProgress"
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

ECS container network latency adds `NETWORK_LATENCY` milliseconds of one-way latency on the network interface `NETWORK_INTERFACE` inside a percentage of running ECS tasks \(EC2 launch type\) for a configurable duration. The fault uses AWS Systems Manager Run Command on the EC2 host of each selected task and applies the latency inside the affected container, scoped via ECS container metadata.

Use ECS container network latency to test how a workload behaves when network latency rises between an ECS task and its dependencies: whether timeouts and retries are sized correctly, whether circuit breakers engage, and whether latency-sensitive features \(synchronous calls, streaming\) degrade gracefully or fail outright.

Property

Value

**Fault ID**

`ecs-container-network-latency`

**Target**

Containers in ECS tasks on the EC2 launch type

**Failure type**

Network

**Chaos infrastructure**

Kubernetes

**Supported environments**

All except Amazon ECS on Fargate launch type and Windows container instances

**Reversible**

Yes. The fault removes its network rule when it ends.