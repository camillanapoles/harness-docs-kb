---
title: "ec2-network-latency"
path: /resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-network-latency.md
depth: 5
in_degree: 9
out_degree: 12
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Cross-AZ latency simulation:** When latency to a specific destination rises by 50-100 ms, does the application degrade gracefully or do downstream timeouts cascade?
- **Database call timeouts:** When latency to the database is added, does the client-side timeout fire at the expected point and does the application surface a clean error?
- **Connection pool exhaustion:** Do connection pools \(HTTP, database, queue\) survive added latency, or do they exhaust and block all callers?
- **Retry storm protection:** Do retries with exponential backoff and jitter prevent storms, or do they pile on?
- **SLO validation:** When latency is added, does the SLO error budget burn at the expected rate?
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

`NETWORK_LATENCY`

Latency to inject \(in milliseconds\).

`3000`

`JITTER`

Random variation in latency \(in milliseconds\).

`2000`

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

Without `DESTINATION_HOSTS` or `DESTINATION_IPS`, the latency applies to all outbound traffic, including the SSM control channel back to AWS. Scope to specific destinations whenever possible.

The fault also supports the [common tunables](../../../../../resilience-testing/chaos-testing/chaos-faults/common-tunables.md) shared by every fault.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The fault sends an SSM Run Command to the selected instance\(s\) in `REGION` that adds a network-shaping rule on `NETWORK_INTERFACE` to delay outbound traffic to `DESTINATION_HOSTS`/`DESTINATION_IPS` by `NETWORK_LATENCY` ± `JITTER` milliseconds for `TOTAL_CHAOS_DURATION` seconds, then removes the rule.
- Outbound RTT to the targeted destinations rises by approximately `NETWORK_LATENCY` ± `JITTER` milliseconds.
- TCP connections established during the fault have inflated handshake times.
- Long-running connections continue working but with higher latency per round trip.
- Latency-sensitive operations \(synchronous RPCs, database queries\) may time out depending on client configuration.
- CloudWatch network metrics \(`NetworkIn`, `NetworkOut`\) typically do not visibly change; latency does not affect throughput unless callers retry aggressively.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **End-to-end latency:** Use an [HTTP probe](../../../../../resilience-testing/chaos-testing/probes/http-probe.md) against an endpoint that calls one of the affected destinations.
- **Synthetic RTT from the target:** Use a [command probe](../../../../../resilience-testing/chaos-testing/probes/command-probe.md) that runs `ping -c 3 <destination>` via SSM during the fault.
- **Connection-pool saturation:** Use Prometheus probes on application-specific pool-size metrics.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running:
1. Confirm the shaping rule is in place via SSM.
2. Measure RTT to the destination.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The chaos pod removes the network-shaping rule.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio cancels the in-flight SSM command and removes any installed rules.
- **Manual cleanup:** If a rule is left behind, remove it via SSM: `tc qdisc del dev <NETWORK_INTERFACE> root`.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Linux-only payload:** The fault shapes traffic on Linux instances. For Windows hosts, use `windows-ec2-network-latency`.
- **SSM Agent required:** Instances without the SSM Agent online cannot be targeted.
- **Outbound only:** Latency is applied to traffic leaving `NETWORK_INTERFACE`. Inbound latency is not directly controllable from the receiver side.
- **Control-channel impact:** Without `DESTINATION_HOSTS`/`DESTINATION_IPS`, the rule affects all outbound traffic including the SSM control channel; very high latency values may delay cleanup.
- **DNS resolution:** Hosts in `DESTINATION_HOSTS` are resolved once at the start of the fault. IPs that change during the experiment are not picked up.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

EC2 network latency fails with InvalidInstanceId

The SSM Agent is not online for the target instance. Confirm with `aws ssm describe-instance-information --filters "Key=InstanceIds,Values=<instance-id>"`. If missing, install the SSM Agent and attach an instance profile that includes `AmazonSSMManagedInstanceCore`.

EC2 network latency runs but RTT to the destination does not change

The most common causes are: `tc`/`iproute2` failed to install \(set `INSTALL_NETEM=true` and verify network egress from the instance, or use `PROXY`\); `NETWORK_INTERFACE` is wrong \(use `ip link show` to confirm\); or `DESTINATION_HOSTS` resolved to IPs that the target reaches via a different interface. Run `tc qdisc show dev <network-interface>` via SSM during the fault to verify the rule is in place.

EC2 network latency disrupted my SSM connection and the fault hangs

`DESTINATION_HOSTS` / `DESTINATION_IPS` were left empty, so latency applied to all outbound traffic including the SSM control channel. Wait for `TOTAL_CHAOS_DURATION` to elapse and the cleanup command to land, then rerun with explicit `DESTINATION_HOSTS` or `DESTINATION_IPS` that exclude the SSM endpoint.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [EC2 network loss](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-network-loss.md): Drop a percentage of packets instead of adding latency.
- [EC2 DNS chaos](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-dns-chaos.md): Block DNS resolution for specific hostnames.
- [EC2 HTTP latency](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-http-latency.md): Add latency only to HTTP traffic on a specific port.
- [Windows EC2 network latency](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/windows-ec2-network-latency.md): Network latency for Windows instances.

| [Previous EC2 Memory Hog](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-memory-hog.md) | [Next EC2 Network Loss](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-network-loss.md) |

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
--parameters 'commands=["ping -c 5 <destination-host>"]'
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

EC2 network latency adds a configurable amount of latency \(with optional jitter\) to outbound network traffic on a target EC2 instance for a configurable duration. The latency can be scoped to specific destination hosts or IPs, and applied on a specific network interface. The fault dispatches the shaping rules via AWS Systems Manager Run Command.

Use EC2 network latency to test how a workload reacts when network round-trip times grow: do timeouts trigger correctly, do retries amplify load, do connection pools become exhausted, does observability surface the increased latency?

Property

Value

**Fault ID**

`ec2-network-latency`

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