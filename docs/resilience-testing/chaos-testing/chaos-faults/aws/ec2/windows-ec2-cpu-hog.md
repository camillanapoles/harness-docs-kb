---
title: "windows-ec2-cpu-hog"
path: /resilience-testing/chaos-testing/chaos-faults/aws/ec2/windows-ec2-cpu-hog.md
depth: 5
in_degree: 4
out_degree: 11
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **CPU pressure on the workload:** When a fraction of replicas is CPU-saturated, do remaining replicas absorb the traffic without breaching latency SLOs?
- **Autoscaling:** Does the CPU-based scaling policy fire and add capacity within the expected window?
- **IIS / Windows-service behaviour:** Do IIS or Windows services running under high CPU pressure recover when the stress ends, or do they need manual intervention?
- **Noisy-neighbour isolation:** Does CPU pressure on one EC2 instance affect other tenants on the same Auto Scaling group?
- **Recovery time:** When the stress ends, how quickly does latency return to baseline?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **Target Windows EC2 instances:** Each instance is in the `running` state and registered with AWS Systems Manager.
- **Selection criteria:** Either `EC2_INSTANCE_ID` is set \(explicit list\) or `EC2_INSTANCE_TAG` is set \(`Key:Value` matching any tag attached to candidate instances\).

### PermissionsDirect link to heading(permissions)

The IAM principal the fault authenticates as needs the following AWS actions.

Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the combined permissions that cover every AWS fault.

### AuthenticationDirect link to heading(authentication)

The fault authenticates with a Harness file secret in `AWS_AUTHENTICATION_SECRET`, an IAM role for the chaos service account \(IRSA\), or a role in `ASSUME_ROLE_ARN`. Go to [AWS fault authentication](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/authentication.md) to set one up.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add Windows EC2 CPU hog to an experiment in Chaos Studio.

**Required**

Tunable

Description

Default

`REGION`

AWS region that hosts the target instances \(for example `us-east-1`\).

**Targeting**

`EC2_INSTANCE_ID`

Comma-separated list of EC2 instance IDs to stress.

`""`

`EC2_INSTANCE_TAG`

Tag in `Key:Value` form matching candidate instances when `EC2_INSTANCE_ID` is empty.

`""`

`INSTANCE_AFFECTED_PERC`

Percentage of matching instances \(by tag\) to affect. `0` corresponds to one instance.

`0`

**Chaos**

`CPU_CORES`

Number of CPU cores to stress on each target. `0` stresses every available core.

`CPU_PERCENTAGE`

Load percentage applied per stressed core \(0-100\).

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

The fault resolves the target instance list from `EC2_INSTANCE_ID` \(or by `EC2_INSTANCE_TAG`\), dispatches a PowerShell CPU-stress command via AWS Systems Manager Run Command to each selected Windows instance, holds the load for `TOTAL_CHAOS_DURATION` seconds, then stops the stress process.
- CPU utilization on the targeted Windows instances rises to approximately `CPU_PERCENTAGE` across `CPU_CORES` cores.
- Workloads running on the host \(IIS sites, Windows services, ECS/EKS Windows tasks\) experience CPU contention; latency and throughput degrade.
- CloudWatch `CPUUtilization` for the affected instances rises.
- CPU-based autoscaling alarms may fire.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Application latency:** Use an [HTTP probe](../../../../../resilience-testing/chaos-testing/probes/http-probe.md) and assert percentile latency SLOs.
- **CPU utilization:** Use a [Prometheus probe](../../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on `aws_ec2_cpuutilization` \(CloudWatch exporter\).
- **Autoscaling alarms:** Confirm CPU-based alarms fire.
- **Service availability:** For Windows services or IIS sites, monitor whether the service stays in the `Running` state.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm CPU pressure is applied:
1. Check CloudWatch CPU metrics. In the AWS console \(CloudWatch → EC2 → Per-Instance Metrics\), the target instance's `CPUUtilization` should rise during the chaos window and fall after recovery.
2. Inspect SSM command status.
During the fault, you should see in-progress commands on the affected instances.
3. Inspect from the Windows host \(via RDP or SSM Session Manager\).
Total processor utilization should be near the configured `CPU_PERCENTAGE`.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The chaos pod stops the stress process on each host.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio cancels the SSM command.
- **Manual recovery:** If the fault exits before cleanup, kill the stress process on the host via SSM Run Command \(PowerShell `Stop-Process`\).
- **Workload recovery:** Most CPU-bound workloads recover automatically; long-running batch jobs may have produced incorrect or incomplete results during the stress.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Windows-only:** The fault uses PowerShell and Windows process tooling. For Linux, use [EC2 CPU hog](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-cpu-hog.md).
- **SSM-managed hosts only:** Instances not registered with SSM cannot be reached.
- **CPU governor / power plans:** Some Windows power plans cap CPU below 100%; the stress may not reach the configured load.
- **Cross-region targeting:** A single experiment targets one region \(the value of `REGION`\).
* * *

## TroubleshootingDirect link to heading(troubleshooting)

Windows EC2 CPU hog fails with AccessDeniedException

The credentials supplied to the chaos pod do not have the required EC2 or SSM permissions. Confirm the IAM policy attached to the user, role, or IRSA service account includes `ec2:DescribeInstances`, `ssm:SendCommand`, `ssm:GetCommandInvocation`, and the `ec2messages:*` actions used by SSM. Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the actions each fault needs.

Windows EC2 CPU hog reports instance is not SSM-managed

Confirm the SSM Agent is installed and running on the Windows host \(the `SSMAgent` service should be in `Running` state\), the host has an instance profile with `AmazonSSMManagedInstanceCore` \(or equivalent\), and the host appears in `aws ssm describe-instance-information` with `PlatformType=Windows`. Newly bootstrapped instances may take a few minutes to register.

CPU utilization does not reach the configured percentage

The most common causes are: the Windows power plan caps the CPU \(set to High Performance for the test\); `CPU_CORES` is smaller than the available cores so total utilization is lower than expected; or another workload is throttling the chaos process. Set `CPU_CORES=0` to stress every core and verify the High Performance power plan is active.

Tags match more instances than expected

`EC2_INSTANCE_TAG` matches any instance carrying that tag in the target `REGION`; if the tag is broadly used, the fault may affect more than the intended set. Use a more specific tag \(or use `INSTANCE_AFFECTED_PERC` to bound the blast radius\), and verify the candidate list with `aws ec2 describe-instances --filters "Name=tag:<key>,Values=<value>"`.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [Windows EC2 memory hog](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/windows-ec2-memory-hog.md): Stress memory on Windows instances instead of CPU.
- [EC2 CPU hog](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-cpu-hog.md): CPU stress on Linux EC2 instances.
- [Windows EC2 process kill](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/windows-ec2-process-kill.md): Kill specific Windows processes on the instance.

| [Previous Windows EC2 Blackhole Chaos](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/windows-ec2-blackhole-chaos.md) | [Next Windows EC2 Memory Hog](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/windows-ec2-memory-hog.md) |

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
aws ssm list-command-invocations --region <region> --details --filters "key=Status,value=InProgress"
```
```bash
Get-Counter '\Processor(_Total)\% Processor Time' -SampleInterval 1 -MaxSamples 5
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Windows EC2 CPU hog stresses `CPU_CORES` cores at `CPU_PERCENTAGE` percent on one or more Windows EC2 instances for a configurable duration. Targets are selected by `EC2_INSTANCE_ID` \(explicit\) or by `EC2_INSTANCE_TAG` \(any instance carrying the tag\). The fault dispatches a PowerShell stress command via AWS Systems Manager Run Command and removes the stress at the end of the fault.

Use Windows EC2 CPU hog to test how a Windows-hosted workload behaves under sustained CPU pressure: whether request latency degrades predictably, whether autoscaling alarms fire, and whether application-level circuit breakers shed load.

Property

Value

**Fault ID**

`windows-ec2-cpu-hog`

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