---
title: "windows-ec2-memory-hog"
path: /resilience-testing/chaos-testing/chaos-faults/aws/ec2/windows-ec2-memory-hog.md
depth: 5
in_degree: 5
out_degree: 11
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Memory pressure handling:** When free memory shrinks, does the application sustain throughput, or does paging cause throughput collapse?
- **Service recovery:** Do Windows services \(IIS, SQL Server Express, application services\) recover cleanly when memory is freed?
- **Autoscaling:** Does a memory-based scaling policy fire and add capacity?
- **Monitoring SLA:** Does the alert on `Memory % Committed Bytes In Use` fire within the SLA?
- **Recovery time:** When the chaos ends, how quickly does memory return to baseline?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **Target Windows EC2 instances:** Each instance is in the `running` state and registered with AWS Systems Manager.
- **Selection criteria:** Either `EC2_INSTANCE_ID` is set or `EC2_INSTANCE_TAG` is set.

### PermissionsDirect link to heading(permissions)

The IAM principal the fault authenticates as needs the following AWS actions.

Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the combined permissions that cover every AWS fault.

### AuthenticationDirect link to heading(authentication)

The fault authenticates with a Harness file secret in `AWS_AUTHENTICATION_SECRET`, an IAM role for the chaos service account \(IRSA\), or a role in `ASSUME_ROLE_ARN`. Go to [AWS fault authentication](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/authentication.md) to set one up.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add Windows EC2 memory hog to an experiment in Chaos Studio.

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

**Chaos**

`MEMORY_CONSUMPTION`

Memory to allocate in MB. Set to `0` and use `MEMORY_PERCENTAGE` for percentage-based allocation.

`MEMORY_PERCENTAGE`

Percentage of total system memory to allocate. Used only when `MEMORY_CONSUMPTION=0`.

`50`

`TOTAL_CHAOS_DURATION`

Duration of the fault in seconds.

`60`

`INSTALL_DEPENDENCIES`

Install the stress tooling on the Windows host if missing.

`true`

`SEQUENCE`

Order in which multiple instances are stressed: `parallel` stresses all selected instances at once; `serial` stresses one at a time.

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

The fault resolves the target instance list from `EC2_INSTANCE_ID` \(or by `EC2_INSTANCE_TAG`\), dispatches a PowerShell memory-allocation command via AWS Systems Manager Run Command to each selected Windows instance, holds the allocation for `TOTAL_CHAOS_DURATION` seconds, then releases the memory.
- Free memory on the targeted Windows instances drops by approximately `MEMORY_CONSUMPTION` MB \(or to the `MEMORY_PERCENTAGE` target\).
- If the working set exceeds available physical memory, Windows pages to the paging file; throughput collapses.
- IIS and Windows services may experience increased response latency.
- CloudWatch `MemoryUtilization` \(when the CloudWatch Agent is installed\) rises.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Memory utilization:** Use a [Prometheus probe](../../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on a memory-utilization metric \(`Memory % Committed Bytes In Use` exported via CloudWatch\).
- **Application latency:** Use an [HTTP probe](../../../../../resilience-testing/chaos-testing/probes/http-probe.md) and assert percentile latency SLOs.
- **Paging activity:** Use a Prometheus probe on `Pages/sec` or equivalent to detect pressure.
- **Service availability:** Monitor that Windows services stay in the `Running` state.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm memory pressure is applied:
1. Inspect from the Windows host \(via SSM Session Manager\).
Available memory should drop by approximately `MEMORY_CONSUMPTION` during the chaos window.
2. Check CloudWatch \(if the CW Agent is installed\). In CloudWatch, `mem_used_percent` \(or the equivalent\) should rise on the affected instances.
3. Inspect SSM command status.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The chaos pod releases the memory on each host.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio cancels the SSM command.
- **Manual recovery:** If the fault exits before cleanup, kill the stress process on the host via SSM Run Command \(PowerShell `Stop-Process`\).
- **Workload recovery:** Pages swapped out during the stress are read back into memory on demand; some latency may persist briefly after recovery.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Windows-only.**
- **SSM-managed hosts only.**
- **Paging file behaviour:** If the paging file is small or disabled, Windows may BSOD or kill processes when memory is exhausted.
- **Cross-region targeting:** A single experiment targets one region \(the value of `REGION`\).
* * *

## TroubleshootingDirect link to heading(troubleshooting)

Windows EC2 memory hog fails with AccessDeniedException

The credentials supplied to the chaos pod do not have the required EC2 or SSM permissions. Confirm the IAM policy attached to the user, role, or IRSA service account includes `ec2:DescribeInstances`, `ssm:SendCommand`, `ssm:GetCommandInvocation`, and the `ec2messages:*` actions used by SSM. Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the actions each fault needs.

Windows EC2 memory hog reports instance is not SSM-managed

Confirm the SSM Agent is installed and running on the Windows host \(the `SSMAgent` service should be in `Running` state\), the host has an instance profile with `AmazonSSMManagedInstanceCore` \(or equivalent\), and the host appears in `aws ssm describe-instance-information` with `PlatformType=Windows`.

System becomes unresponsive during the chaos window

If `MEMORY_PERCENTAGE` is very high \(90\+\) and the paging file is small, Windows may freeze or BSOD as it runs out of memory. Lower `MEMORY_PERCENTAGE` to a value that leaves headroom \(60-70 is usually safe\), and ensure the paging file is sized appropriately for the workload.

Memory utilization does not rise during the chaos window

The most common causes are: the chaos process exited early \(check the SSM command output\); `MEMORY_CONSUMPTION` is small relative to total memory \(raise it\); or the host has more physical memory than expected. Check `Get-Counter '\Memory\Available MBytes'` on the host to confirm.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [Windows EC2 CPU hog](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/windows-ec2-cpu-hog.md): Stress CPU on Windows instances instead of memory.
- [EC2 memory hog](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-memory-hog.md): Memory stress on Linux EC2 instances.
- [Windows EC2 process kill](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/windows-ec2-process-kill.md): Kill specific Windows processes on the instance.

| [Previous Windows EC2 CPU Hog](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/windows-ec2-cpu-hog.md) | [Next Windows EC2 Network Latency](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/windows-ec2-network-latency.md) |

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
Get-Counter '\Memory\Available MBytes', '\Memory\% Committed Bytes In Use' -SampleInterval 1 -MaxSamples 5
```
```bash
aws ssm list-command-invocations --region <region> --details --filters "key=Status,value=InProgress"
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Windows EC2 memory hog allocates `MEMORY_CONSUMPTION` MB \(or `MEMORY_PERCENTAGE` percent of total memory\) on one or more Windows EC2 instances for a configurable duration. Targets are selected by `EC2_INSTANCE_ID` or `EC2_INSTANCE_TAG`. The fault dispatches a PowerShell allocation command via AWS Systems Manager Run Command and releases the memory at the end of the fault.

Use Windows EC2 memory hog to test how a Windows-hosted workload behaves under sustained memory pressure: whether the application sheds load when memory is tight, whether the working set spills to swap \(paging file\), and whether memory-based monitoring catches the pressure quickly.

Property

Value

**Fault ID**

`windows-ec2-memory-hog`

**Target**

Windows EC2 instances

**Failure type**

Resource

**Chaos infrastructure**

Kubernetes

**Supported environments**

All except Linux EC2 instances

**Reversible**

Yes. The fault removes its change on the instance when it ends.