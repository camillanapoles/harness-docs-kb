---
title: "ec2-network-loss"
path: /resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-network-loss.md
depth: 5
in_degree: 7
out_degree: 11
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Partial-loss tolerance:** When 10-20% of packets to a critical destination are dropped, does the application stay within SLO?
- **Full-loss behaviour:** When 100% of packets are dropped, does the application treat the destination as down and fall back?
- **TCP retransmission cost:** How much does throughput drop when packet loss is added, and does the application's connection pool absorb it?
- **Replica failover:** When loss to one replica is high, does the client steer traffic to a healthy replica?
- **Observability:** Does the loss show up in network metrics \(packets dropped, TCP retransmits\) and alerts at the right cadence?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **Target instance is reachable via SSM:** The instance has the SSM Agent running and an instance profile with `AmazonSSMManagedInstanceCore`.
- **Selector provided:** Either `EC2_INSTANCE_ID` or `EC2_INSTANCE_TAG` is set.
- **Network shaping tools installable:** `tc` / `iproute2` must be installable on the target. Set `INSTALL_NETEM=true` \(default\) to install them if missing.

### PermissionsDirect link to heading(permissions)

Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the combined permissions that cover every AWS fault.

### AuthenticationDirect link to heading(authentication)

The fault authenticates with a Harness file secret in `AWS_AUTHENTICATION_SECRET`, an IAM role for the chaos service account \(IRSA\), or a role in `ASSUME_ROLE_ARN`. Go to [AWS fault authentication](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/authentication.md) to set one up.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

**Required**

Tunable

Description

Default

`REGION`

AWS region that hosts the target instance.

`EC2_INSTANCE_ID` *or* `EC2_INSTANCE_TAG`

One of these must be set to select the target instance\(s\).

`""`

**Chaos**

`NETWORK_PACKET_LOSS_PERCENTAGE`

Percentage of outbound packets to drop \(0-100\).

`100`

`NETWORK_INTERFACE`

Network interface to apply shaping on.

`eth0`

`DESTINATION_HOSTS`

Comma-separated list of destination hostnames to target. Leave empty to affect all destinations.

`""`

`DESTINATION_IPS`

Comma-separated list of destination IPs/CIDRs to target. Leave empty to affect all destinations.

`""`

`TOTAL_CHAOS_DURATION`

Duration of the fault in seconds.

`30`

`INSTANCE_AFFECTED_PERC`

Percentage of matching instances to target \(only with `EC2_INSTANCE_TAG`\). `0` targets one instance.

`0`

`INSTALL_DEPENDENCIES`

Install dependencies inside the target instance if missing. Set to `False` to skip.

`True`

`INSTALL_NETEM`

Install the `tc` / netem networking tools if missing.

`PROXY`

HTTP/HTTPS proxy used by the in-instance installer \(for example `https_proxy=http://proxy.server`\).

`""`

`SEQUENCE`

Order in which multiple instances are processed: `parallel` or `serial`.

`parallel`

**Authentication**

`ASSUME_ROLE_ARN`

ARN of an IAM role to assume on top of the base credentials.

`""`

`AWS_AUTHENTICATION_SECRET`

Identifier of the **File Secret in Harness Secret Manager** that contains the AWS credentials file. Not required when using IRSA.

`""`

**Scope the blast radius with destinations**

Without `DESTINATION_HOSTS` or `DESTINATION_IPS`, packet loss applies to all outbound traffic, including the SSM control channel back to AWS. Scope to specific destinations whenever possible.

The fault also supports the [common tunables](../../../../../resilience-testing/chaos-testing/chaos-faults/common-tunables.md) shared by every fault.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The fault sends an SSM Run Command to the selected instance\(s\) in `REGION` that adds a network-shaping rule on `NETWORK_INTERFACE` to drop `NETWORK_PACKET_LOSS_PERCENTAGE` percent of outbound packets to `DESTINATION_HOSTS`/`DESTINATION_IPS` for `TOTAL_CHAOS_DURATION` seconds, then removes the rule.
- Outbound packets to the targeted destinations are dropped at the specified percentage.
- TCP connections absorb small loss percentages \(1-5%\) through retransmits, with reduced throughput.
- Larger loss percentages \(≥20%\) cause noticeable slowdown and connection drops.
- 100% loss makes destinations appear unreachable; existing connections eventually time out and new ones fail to establish.
- Network counters on the target instance \(`netstat -s`, kernel TCP retransmits\) reflect the loss.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **End-to-end availability:** Use an [HTTP probe](../../../../../resilience-testing/chaos-testing/probes/http-probe.md) against an endpoint served by the affected destination.
- **Synthetic packet loss:** Use a [command probe](../../../../../resilience-testing/chaos-testing/probes/command-probe.md) that runs `ping -c 20 <destination>` via SSM during the fault and asserts loss is close to `NETWORK_PACKET_LOSS_PERCENTAGE`.
- **TCP retransmissions:** Use a Prometheus probe on `node_netstat_Tcp_RetransSegs` to confirm the loss surfaces as retransmits.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running:
1. Confirm the shaping rule is in place via SSM.
2. Measure loss to the destination.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The chaos pod removes the network-shaping rule.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio cancels the in-flight SSM command and removes the rule.
- **Manual cleanup:** If a rule is left behind, remove it via SSM: `tc qdisc del dev <NETWORK_INTERFACE> root`.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Linux-only payload:** The fault shapes traffic on Linux instances. For Windows hosts, use `windows-ec2-network-loss`.
- **SSM Agent required:** Instances without the SSM Agent online cannot be targeted.
- **Outbound only:** Loss is applied to traffic leaving `NETWORK_INTERFACE`. Inbound loss is not directly controllable from the receiver side.
- **Control-channel impact:** Without `DESTINATION_HOSTS`/`DESTINATION_IPS`, the rule affects all outbound traffic including the SSM control channel; very high loss values may delay cleanup.
- **DNS resolution timing:** Hosts in `DESTINATION_HOSTS` are resolved once at the start of the fault.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

EC2 network loss fails with InvalidInstanceId

The SSM Agent is not online for the target instance. Confirm with `aws ssm describe-instance-information --filters "Key=InstanceIds,Values=<instance-id>"`. If missing, install the SSM Agent and attach an instance profile that includes `AmazonSSMManagedInstanceCore`.

EC2 network loss runs but no packet loss is observed

The most common causes are: `tc`/`iproute2` failed to install \(set `INSTALL_NETEM=true` and verify network egress, or use `PROXY`\); `NETWORK_INTERFACE` is wrong \(use `ip link show` to confirm\); or `DESTINATION_HOSTS` resolved to IPs that the target reaches via a different interface. Run `tc qdisc show dev <network-interface>` via SSM during the fault and use `ping` to measure loss directly.

EC2 network loss disrupted my SSM connection and the fault hangs

`DESTINATION_HOSTS` / `DESTINATION_IPS` were left empty, so loss applied to all outbound traffic including the SSM control channel. Wait for `TOTAL_CHAOS_DURATION` to elapse and the cleanup command to land, then rerun with explicit `DESTINATION_HOSTS` or `DESTINATION_IPS` that exclude the SSM endpoint.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [EC2 network latency](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-network-latency.md): Add latency instead of dropping packets.
- [EC2 DNS chaos](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-dns-chaos.md): Block DNS resolution for specific hostnames.
- [Windows EC2 network loss](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/windows-ec2-network-loss.md): Packet loss for Windows instances.

| [Previous EC2 Network Latency](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-network-latency.md) | [Next EC2 Process Kill](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-process-kill.md) |

Last updated 12 days ago

Was this helpful?
```
{
 "Version": "2012-10-17",
 "Statement": [
  {
   "Effect": "Allow",
   "Action": [
    "ec2:DescribeInstances",
    "ec2:DescribeInstanceStatus"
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
    "ssm:GetDocument",
    "ssm:DescribeDocument",
    "ssm:CreateDocument",
    "ssm:DeleteDocument"
   ],
   "Resource": "*"
  }
 ]
}
```
```bash
aws ssm send-command \

 --region <region> \

 --instance-ids <id> \

 --document-name AWS-RunShellScript \

 --parameters 'commands=["tc qdisc show dev <NETWORK_INTERFACE>"]'
```
--parameters 'commands=["ping -c 20 <destination-host>"]'
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

EC2 network loss drops a configurable percentage of outbound packets on a target EC2 instance for a configurable duration. The loss can be scoped to specific destination hosts or IPs, and applied on a specific network interface. The fault dispatches the shaping rules via AWS Systems Manager Run Command.

Use EC2 network loss to test how a workload reacts when network reliability degrades: do timeouts trigger correctly, do TCP retransmissions absorb the loss transparently, does the application fall back to a healthy replica, do connection pools recover after a churn event?

Property

Value

**Fault ID**

`ec2-network-loss`

**Target**

EC2 instances

**Failure type**

Network

**Chaos infrastructure**

Kubernetes

**Supported environments**

All except Windows instances

**Reversible**

Yes. The fault removes its network rule when it ends.