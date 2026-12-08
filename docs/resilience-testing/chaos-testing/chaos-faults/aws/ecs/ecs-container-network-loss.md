---
title: "ecs-container-network-loss"
path: /resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-container-network-loss.md
depth: 5
in_degree: 3
out_degree: 11
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Retry behaviour:** When `NETWORK_PACKET_LOSS_PERCENTAGE` percent of packets is dropped, do application-level retries recover requests within SLO?
- **TCP congestion control:** Does the connection survive, or does it back off so far that it stalls?
- **UDP-based workloads:** For UDP applications \(DNS, metrics, video\), does the application detect and respond to loss?
- **Long-lived streams:** Do gRPC, WebSocket, and other long-lived streams survive a loss window, or do they drop?
- **Monitoring fidelity:** Do dashboards and alerts identify the packet loss quickly?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **Target ECS service or cluster:** `CLUSTER_NAME` exists in `REGION` and uses the EC2 launch type.
- **Container instances are SSM-managed.**
- **ECS container metadata enabled.**

### PermissionsDirect link to heading(permissions)

The IAM principal the fault authenticates as needs the following AWS actions.

Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the combined permissions that cover every AWS fault.

### AuthenticationDirect link to heading(authentication)

The fault authenticates with a Harness file secret in `AWS_AUTHENTICATION_SECRET`, an IAM role for the chaos service account \(IRSA\), or a role in `ASSUME_ROLE_ARN`. Go to [AWS fault authentication](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/authentication.md) to set one up.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add ECS container network loss to an experiment in Chaos Studio.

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

`NETWORK_PACKET_LOSS_PERCENTAGE`

Percentage of packets to drop on the affected interface \(0-100\).

`NETWORK_INTERFACE`

Network interface inside the container on which to apply the loss. `auto` discovers the primary egress interface.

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

The fault resolves the running tasks for `SERVICE_NAME` \(or all tasks in `CLUSTER_NAME`\), picks `TASK_REPLICA_AFFECTED_PERC` of them, and dispatches a packet-loss rule via AWS Systems Manager Run Command to the EC2 host of each selected task. The rule is applied inside the target container on `NETWORK_INTERFACE` and held for `TOTAL_CHAOS_DURATION` seconds, then reversed.
- New network packets leaving the affected containers via `NETWORK_INTERFACE` are dropped at the configured percentage.
- TCP connections experience retransmissions; congestion windows shrink. Throughput drops sharply.
- UDP-based workloads see lost datagrams; application-level error counters rise.
- Application-level timeouts may fire if retransmissions exceed the configured timeout.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Application errors:** Use a [Prometheus probe](../../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on application-level retry and error counters.
- **TCP retransmissions:** Use a Prometheus probe on host-level `node_netstat_Tcp_RetransSegs` \(if exported\).
- **Application availability:** Use an [HTTP probe](../../../../../resilience-testing/chaos-testing/probes/http-probe.md) and assert success rate stays above SLO.
- **Throughput:** Use a Prometheus probe on `aws_ecs_network_tx_bytes` to see the drop in throughput during the loss window.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm packets are dropped and then recover:
1. Probe from a peer with ping.
Loss percentage should be approximately `NETWORK_PACKET_LOSS_PERCENTAGE` during the chaos window.
2. Inspect the loss rule on the host \(via SSM\).
Output should show a netem rule with loss during the chaos window.
3. Inspect SSM command status.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The chaos pod removes the loss rule on each host.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio cancels the SSM command and removes the rule.
- **Manual recovery:** If the fault exits before the rule is removed, send an SSM command to clear the rule.
- **Workload recovery:** TCP connections may experience reduced throughput briefly after the loss ends while congestion windows recover; application behaviour should return to baseline within seconds.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **EC2 launch type only.**
- **Container metadata must be enabled.**
- **SSM-managed hosts only.**
- **Linux-only.**
- **One direction only:** Loss is applied on egress from the container; return-path losses from peers are unaffected.
- **Cross-region targeting:** A single experiment targets one region \(the value of `REGION`\).
- **At 100% loss the container is effectively isolated:** Health checks and other probes will fail; expect ECS to restart the tasks if probes have a tight failure threshold.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

ECS container network loss fails with AccessDeniedException

The credentials supplied to the chaos pod do not have the required ECS or SSM permissions. Confirm the IAM policy attached to the user, role, or IRSA service account includes `ecs:DescribeServices`, `ecs:DescribeTasks`, `ssm:SendCommand`, and `ssm:GetCommandInvocation`. Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the actions each fault needs.

Loss is applied but application keeps working without errors

The most common causes are: `NETWORK_PACKET_LOSS_PERCENTAGE` is low enough that TCP retransmissions absorb the loss invisibly; the application uses long-lived idempotent gRPC calls that automatically retry; or the affected interface is not the path the traffic takes \(set `NETWORK_INTERFACE` explicitly\). Try a higher loss percentage or choose a different interface.

Tasks are killed by health checks during the loss window

With high loss percentages, health probes may fail, causing ECS to restart the task. Either lower `NETWORK_PACKET_LOSS_PERCENTAGE`, increase the health check failure threshold during the experiment, or disable health-check-driven restarts on a test service used only for chaos.

Loss rule remains after the chaos window

If the cleanup SSM command failed \(timeout, transient SSM error\), the rule may persist. Send an SSM `AWS-RunShellScript` command to the affected container instance that removes the `tc qdisc` rule from the root of the chosen network interface. The exact command is recorded in the chaos pod logs.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [ECS container network latency](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-container-network-latency.md): Add latency instead of dropping packets.
- [ECS container HTTP latency](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-container-http-latency.md): Affect only HTTP traffic on a specific port.
- [EC2 network loss](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-network-loss.md): Drop packets at the EC2 host level instead of the container.

| [Previous ECS Container Network Latency](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-container-network-latency.md) | [Next ECS Container Volume Detach](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-container-volume-detach.md) |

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
ping -c 20 <service-endpoint>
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

ECS container network loss drops `NETWORK_PACKET_LOSS_PERCENTAGE` percent of network packets on the network interface `NETWORK_INTERFACE` inside a percentage of running ECS tasks \(EC2 launch type\) for a configurable duration. The fault uses AWS Systems Manager Run Command on the EC2 host of each selected task and applies the rule inside the affected container, scoped via ECS container metadata.

Use ECS container network loss to test how a workload behaves when the network becomes lossy: whether application retries recover, whether TCP backoff and congestion control degrade gracefully, and whether monitoring detects the packet loss correctly.

Property

Value

**Fault ID**

`ecs-container-network-loss`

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