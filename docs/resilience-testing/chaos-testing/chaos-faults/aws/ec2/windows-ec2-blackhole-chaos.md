---
title: "windows-ec2-blackhole-chaos"
path: /resilience-testing/chaos-testing/chaos-faults/aws/ec2/windows-ec2-blackhole-chaos.md
depth: 5
in_degree: 5
out_degree: 13
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Dependency unavailability:** When a critical dependency \(database, cache, third-party API\) is unreachable, does the application fail fast with a clear error or hang waiting on the network?
- **Circuit breaker:** Does the application's circuit breaker open and serve a fallback?
- **Cross-region failover:** For multi-region workloads, does traffic shift to the alternate region when the primary becomes unreachable?
- **Monitoring fidelity:** Do alerts on "dependency unreachable" fire within the SLA?
- **Recovery time:** When the chaos ends, how quickly does the dependency become reachable and the workload return to normal?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **Target Windows EC2 instances:** Each instance is in the `running` state and registered with AWS Systems Manager.
- **Selection criteria:** Either `EC2_INSTANCE_ID` is set or `EC2_INSTANCE_TAG` is set.
- **Destinations:** At least one of `IP_ADDRESSES` or `DESTINATION_HOSTS` is set.

### PermissionsDirect link to heading(permissions)

The IAM principal the fault authenticates as needs the following AWS actions.

Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the combined permissions that cover every AWS fault.

### AuthenticationDirect link to heading(authentication)

The fault authenticates with a Harness file secret in `AWS_AUTHENTICATION_SECRET`, an IAM role for the chaos service account \(IRSA\), or a role in `ASSUME_ROLE_ARN`. Go to [AWS fault authentication](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/authentication.md) to set one up.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add Windows EC2 blackhole chaos to an experiment in Chaos Studio.

**Required**

Tunable

Description

Default

`REGION`

AWS region that hosts the target instances \(for example `us-east-1`\).

**Targeting**

`EC2_INSTANCE_ID`

Comma-separated list of EC2 instance IDs to affect.

`""`

`EC2_INSTANCE_TAG`

Tag in `Key:Value` form matching candidate instances when `EC2_INSTANCE_ID` is empty.

`""`

`INSTANCE_AFFECTED_PERC`

Percentage of matching instances \(by tag\) to affect. `0` corresponds to one instance.

`0`

`IP_ADDRESSES`

Comma-separated list of destination IPs/CIDRs to blackhole.

`""`

`DESTINATION_HOSTS`

Comma-separated list of destination hostnames to blackhole.

`""`

**Chaos**

`TOTAL_CHAOS_DURATION`

Duration of the fault in seconds. The block rule is held for this period.

`60`

`INSTALL_DEPENDENCIES`

Install supporting tooling on the Windows host if missing.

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

The fault resolves the target instance list from `EC2_INSTANCE_ID` \(or by `EC2_INSTANCE_TAG`\), dispatches a Windows firewall block-rule command via AWS Systems Manager Run Command to each selected instance for traffic destined for `IP_ADDRESSES` and `DESTINATION_HOSTS`, holds the rule for `TOTAL_CHAOS_DURATION` seconds, then removes the rule.
- New connections from the target instances to the configured destinations fail with `connect timeout` or `host unreachable`.
- Existing connections may continue or break depending on whether the firewall rule applies to established flows.
- Application timeouts fire on calls to the blackholed dependency; retries amplify briefly before backoff settles in.
- Circuit breakers \(when present\) trip open.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Reachability:** Use a [command probe](../../../../../resilience-testing/chaos-testing/probes/command-probe.md) that runs `Test-NetConnection` from the affected host.
- **Application errors:** Use a [Prometheus probe](../../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on application-level dependency-call error counters.
- **Circuit breaker state:** Use a Prometheus probe on the circuit-breaker open/closed counter.
- **Application availability:** Use an [HTTP probe](../../../../../resilience-testing/chaos-testing/probes/http-probe.md) and assert success rate stays above SLO.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the destination is blackholed:
1. Probe from the affected host \(via SSM Session Manager\).
The probe should report failure during the chaos window and success after recovery.
2. Compare to a control host. Run Test-NetConnection from a peer Windows instance that is not part of the experiment; the destination should remain reachable.
3. Inspect SSM command status.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The chaos pod removes the firewall block rule on each host.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio cancels the SSM command and removes the rule.
- **Manual recovery:** If the fault exits before the rule is removed, log in via SSM Session Manager and remove the firewall rule with `Remove-NetFirewallRule -DisplayName <name>`, or reboot the host.
- **Workload recovery:** Circuit breakers may need to be reset by the application; some workloads require an explicit restart to re-establish pooled connections.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Windows-only.**
- **SSM-managed hosts only.**
- **At least one destination required:** With both `IP_ADDRESSES` and `DESTINATION_HOSTS` empty, the rule matches nothing and the fault has no visible effect.
- **Cross-region targeting:** A single experiment targets one region \(the value of `REGION`\).
- **Existing connection handling:** Windows Firewall behaviour on already-established connections depends on the rule type; new connections are always affected.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

Windows EC2 blackhole chaos fails with AccessDeniedException

The credentials supplied to the chaos pod do not have the required EC2 or SSM permissions. Confirm the IAM policy attached to the user, role, or IRSA service account includes `ec2:DescribeInstances`, `ssm:SendCommand`, `ssm:GetCommandInvocation`, and the `ec2messages:*` actions used by SSM. Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the actions each fault needs.

Destination is still reachable during the chaos window

The most common causes are: the destination resolves to an IP not in `IP_ADDRESSES` \(verify with `Resolve-DnsName`\); the application uses a long-lived connection that was established before the rule; or another firewall rule \(corporate, GPO-pushed\) is more specific and overrides the chaos block. Add the resolved IPs explicitly, force a fresh connection, and confirm the firewall rule was created with `Get-NetFirewallRule -DisplayName <rule-name>`.

Firewall block rule persists after the chaos window

If the cleanup SSM command failed, the firewall rule may persist. Log in via SSM Session Manager and remove the rule manually with `Remove-NetFirewallRule -DisplayName <rule-name>`. The exact rule name is recorded in the chaos pod logs. Rebooting the host clears all temporary rules created in the temporary scope.

Instance becomes unreachable from outside during the chaos window

If you set `IP_ADDRESSES` or `DESTINATION_HOSTS` to a value that includes the SSM endpoint or your management station, the chaos blocks the very channel needed to manage the host. Avoid blackholing AWS service endpoints \(SSM, EC2 metadata, S3\) and your own management CIDRs. Use a peer instance to verify the chosen rule does not isolate the host completely.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [Windows EC2 network loss](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/windows-ec2-network-loss.md): Partial loss instead of full blackhole.
- [Windows EC2 network latency](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/windows-ec2-network-latency.md): Slow the path instead of blocking it.
- [AZ blackhole](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/networking/az-blackhole.md): Blackhole an entire AZ at the VPC level.

| [Previous EC2 Stop by Tag](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-stop-by-tag.md) | [Next Windows EC2 CPU Hog](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/windows-ec2-cpu-hog.md) |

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
Test-NetConnection -ComputerName <destination> -Port <port> -InformationLevel Detailed
```
```bash
aws ssm list-command-invocations --region <region> --details --filters "key=Status,value=InProgress"
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Windows EC2 blackhole chaos drops 100% of network traffic destined for `IP_ADDRESSES` and/or `DESTINATION_HOSTS` on one or more Windows EC2 instances for a configurable duration. Targets are selected by `EC2_INSTANCE_ID` or `EC2_INSTANCE_TAG`. The fault installs a Windows firewall block rule via AWS Systems Manager Run Command and removes it at the end of the fault.

Use Windows EC2 blackhole chaos to test how a Windows-hosted workload behaves when a specific dependency is completely unreachable: whether application timeouts engage, whether retries back off, whether circuit breakers open, and whether replicated services fail over to an alternate path.

Property

Value

**Fault ID**

`windows-ec2-blackhole-chaos`

**Target**

Windows EC2 instances

**Failure type**

Network

**Chaos infrastructure**

Kubernetes

**Supported environments**

All except Linux EC2 instances

**Reversible**

Yes. The fault removes its firewall rule when it ends.