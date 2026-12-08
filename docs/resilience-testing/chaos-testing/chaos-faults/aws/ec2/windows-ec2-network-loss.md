---
title: "windows-ec2-network-loss"
path: /resilience-testing/chaos-testing/chaos-faults/aws/ec2/windows-ec2-network-loss.md
depth: 5
in_degree: 5
out_degree: 12
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Retry behaviour:** When `NETWORK_PACKET_LOSS_PERCENTAGE` percent of packets to a specific dependency is dropped, do retries recover requests?
- **TCP congestion control:** Does the connection survive, or does it back off so far that it stalls?
- **Replica failover:** For workloads with cross-AZ or cross-region replicas, does traffic shift away from the lossy path?
- **Monitoring fidelity:** Do dashboards and alerts identify the packet loss quickly?
- **Recovery time:** When the chaos ends, how quickly does throughput return to baseline?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **Target Windows EC2 instances:** Each instance is in the `running` state and registered with AWS Systems Manager.
- **Selection criteria:** Either `EC2_INSTANCE_ID` is set or `EC2_INSTANCE_TAG` is set.
- **Destinations:** At least one of `DESTINATION_IPS` or `DESTINATION_HOSTS` is set.

### PermissionsDirect link to heading(permissions)

The IAM principal the fault authenticates as needs the following AWS actions.

Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the combined permissions that cover every AWS fault.

### AuthenticationDirect link to heading(authentication)

The fault authenticates with a Harness file secret in `AWS_AUTHENTICATION_SECRET`, an IAM role for the chaos service account \(IRSA\), or a role in `ASSUME_ROLE_ARN`. Go to [AWS fault authentication](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/authentication.md) to set one up.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add Windows EC2 network loss to an experiment in Chaos Studio.

**Required**

Tunable

Description

Default

`REGION`

AWS region that hosts the target instances \(for example `us-east-1`\).

`NETWORK_PACKET_LOSS_PERCENTAGE`

Percentage of packets to drop on the affected path \(0-100\).

`100`

**Targeting**

`EC2_INSTANCE_ID`

Comma-separated list of EC2 instance IDs to affect.

`""`

`EC2_INSTANCE_TAG`

Tag in `Key:Value` form matching candidate instances when `EC2_INSTANCE_ID` is empty.

`""`

`INSTANCE_AFFECTED_PERC`

Percentage of matching instances \(by tag\) to affect.

`0`

`DESTINATION_IPS`

Comma-separated list of destination IPs/CIDRs to drop traffic for.

`""`

`DESTINATION_HOSTS`

Comma-separated list of destination hostnames to drop traffic for.

`""`

**Chaos**

`TOTAL_CHAOS_DURATION`

Duration of the fault in seconds.

`60`

`INSTALL_DEPENDENCIES`

Install the traffic-shaping tooling on the Windows host if missing.

`true`

`SEQUENCE`

Order in which multiple instances are affected: `parallel` applies the rule on all selected instances at once; `serial` does so one at a time.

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

The fault resolves the target instance list from `EC2_INSTANCE_ID` \(or by `EC2_INSTANCE_TAG`\), dispatches a Windows traffic-shaping command via AWS Systems Manager Run Command to each selected instance, installs a packet-drop rule for traffic destined for `DESTINATION_IPS` and `DESTINATION_HOSTS`, holds the rule for `TOTAL_CHAOS_DURATION` seconds, then removes the rule.
- New packets leaving the target instances destined for the configured IPs or hosts are dropped at the configured percentage.
- TCP connections experience retransmissions; congestion windows shrink. Throughput drops sharply.
- UDP-based workloads see lost datagrams; application-level error counters rise.
- Application timeouts may fire if retransmissions exceed the configured timeout.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Loss observation:** Use a [command probe](../../../../../resilience-testing/chaos-testing/probes/command-probe.md) that runs `ping <dest>` and asserts packet-loss percentage.
- **Application errors:** Use a [Prometheus probe](../../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on application-level retry and error counters.
- **Throughput:** Use a Prometheus probe on network throughput metrics to see the drop in throughput.
- **Application availability:** Use an [HTTP probe](../../../../../resilience-testing/chaos-testing/probes/http-probe.md) and assert success rate stays above SLO.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm packets are dropped and then recover:
1. Ping from the affected host \(via SSM Session Manager\).
Reply success ratio should drop to approximately `100 - NETWORK_PACKET_LOSS_PERCENTAGE` during the chaos window.
2. Inspect SSM command status.
3. Compare to a control host. Run Test-Connection from a peer Windows instance that is not part of the experiment; loss should remain at baseline.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The chaos pod removes the loss rule on each host.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio cancels the SSM command and removes the rule.
- **Manual recovery:** If the fault exits before the rule is removed, send an SSM command \(PowerShell\) to clear the rule, or reboot the host.
- **Workload recovery:** TCP throughput may take a few seconds to recover as congestion windows grow.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Windows-only.**
- **SSM-managed hosts only.**
- **One direction only:** Loss is applied on egress; return-path losses are unaffected.
- **At 100% loss the destination is effectively isolated.**
- **Cross-region targeting:** A single experiment targets one region \(the value of `REGION`\).
* * *

## TroubleshootingDirect link to heading(troubleshooting)

Windows EC2 network loss fails with AccessDeniedException

The credentials supplied to the chaos pod do not have the required EC2 or SSM permissions. Confirm the IAM policy attached to the user, role, or IRSA service account includes `ec2:DescribeInstances`, `ssm:SendCommand`, `ssm:GetCommandInvocation`, and the `ec2messages:*` actions used by SSM. Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the actions each fault needs.

Loss is applied but application keeps working without errors

The most common causes are: `NETWORK_PACKET_LOSS_PERCENTAGE` is low enough that TCP retransmissions absorb the loss invisibly; the dependency resolves to an IP not in `DESTINATION_IPS`; or a long-lived TCP connection bypasses the rule. Add the resolved IPs to `DESTINATION_IPS` explicitly, raise `NETWORK_PACKET_LOSS_PERCENTAGE`, or force a fresh connection.

Loss rule persists after the chaos window

If the cleanup SSM command failed, the rule may persist. Use SSM Session Manager to log in to the host and remove the traffic-shaping rule using the PowerShell command shown in the chaos pod logs, or reboot the host.

Tags match more instances than expected

`EC2_INSTANCE_TAG` matches any instance carrying that tag in the target `REGION`. Use a more specific tag or set `INSTANCE_AFFECTED_PERC` to bound the blast radius. Verify with `aws ec2 describe-instances --filters "Name=tag:<key>,Values=<value>"`.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [Windows EC2 network latency](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/windows-ec2-network-latency.md): Add latency instead of dropping packets.
- [Windows EC2 blackhole chaos](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/windows-ec2-blackhole-chaos.md): Blackhole specific IPs/hosts entirely.
- [EC2 network loss](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-network-loss.md): Network loss on Linux EC2 instances.

| [Previous Windows EC2 Network Latency](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/windows-ec2-network-latency.md) | [Next Windows EC2 Process Kill](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/windows-ec2-process-kill.md) |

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
Test-Connection -ComputerName <destination> -Count 20
```
```bash
aws ssm list-command-invocations --region <region> --details --filters "key=Status,value=InProgress"
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Windows EC2 network loss drops `NETWORK_PACKET_LOSS_PERCENTAGE` percent of network packets destined for `DESTINATION_IPS` and/or `DESTINATION_HOSTS` on one or more Windows EC2 instances for a configurable duration. Targets are selected by `EC2_INSTANCE_ID` or `EC2_INSTANCE_TAG`. The fault dispatches a Windows traffic-shaping command via AWS Systems Manager Run Command and removes the rule at the end of the fault.

Use Windows EC2 network loss to test how a Windows-hosted workload behaves when the network becomes lossy on a specific path: whether retries recover requests, whether TCP backoff is acceptable, and whether monitoring detects the loss correctly.

Property

Value

**Fault ID**

`windows-ec2-network-loss`

**Target**

Windows EC2 instances

**Failure type**

Network

**Chaos infrastructure**

Kubernetes

**Supported environments**

All except Linux EC2 instances

**Reversible**

Yes. The fault removes its network rule when it ends.