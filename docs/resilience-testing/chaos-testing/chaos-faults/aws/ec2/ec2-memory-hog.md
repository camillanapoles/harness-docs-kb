---
title: "ec2-memory-hog"
path: /resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-memory-hog.md
depth: 5
in_degree: 4
out_degree: 12
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **OOM-killer behaviour:** When the host is starved of memory, does the OOM-killer choose the right victim, or does it kill the application instead of a noisy neighbour?
- **JVM heap pressure:** Does a Java application surface `OutOfMemoryError` cleanly, or does it freeze in GC?
- **Container memory limits:** For containerized workloads, do cgroup memory limits trigger pod restarts as expected?
- **Autoscaling on memory:** Do CloudWatch memory alarms \(custom metric or CloudWatch Agent\) trigger ASG scale-out in time?
- **Co-tenant isolation:** When one workload consumes excess memory, do neighbouring workloads stay healthy?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **Target instance is reachable via SSM:** The instance has the SSM Agent running and an instance profile with `AmazonSSMManagedInstanceCore`.
- **Selector provided:** Either `EC2_INSTANCE_ID` or `EC2_INSTANCE_TAG` is set.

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

`MEMORY_CONSUMPTION`

Memory to consume in MB. Mutually exclusive with `MEMORY_PERCENTAGE`.

`100`

`MEMORY_PERCENTAGE`

Percentage of total memory to consume \(1-100\). When set, overrides `MEMORY_CONSUMPTION`.

`""`

`NUMBER_OF_WORKERS`

Number of worker threads to spawn for memory stress.

`1`

`TOTAL_CHAOS_DURATION`

Duration of the fault in seconds.

`60`

`INSTANCE_AFFECTED_PERC`

Percentage of matching instances to target \(only with `EC2_INSTANCE_TAG`\). `0` targets one instance.

`0`

`INSTALL_DEPENDENCIES`

Install the in-instance stress tool if missing. Set to `False` to skip.

`True`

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

**Choose MEMORY\_PERCENTAGE or MEMORY\_CONSUMPTION**

Use `MEMORY_PERCENTAGE` for instance-size-independent testing \(for example "consume 80% of memory regardless of host size"\). Use `MEMORY_CONSUMPTION` when you need an absolute MB target to hit a known OOM threshold.

The fault also supports the [common tunables](../../../../../resilience-testing/chaos-testing/chaos-faults/common-tunables.md) shared by every fault.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The fault sends an SSM Run Command to the selected instance\(s\) in `REGION` that allocates the requested memory \(`MEMORY_CONSUMPTION` MB or `MEMORY_PERCENTAGE` of total\) across `NUMBER_OF_WORKERS` worker threads for `TOTAL_CHAOS_DURATION` seconds.
- Memory utilization on the target instance rises to the requested level.
- If the requested allocation exceeds available memory, the OOM-killer activates and terminates the highest-scoring victim process \(typically the stress workload itself, but possibly the application if the application has a higher OOM score\).
- Swap usage rises if swap is configured; otherwise allocations fail with `ENOMEM`.
- Application latency typically rises due to memory pressure on the page cache.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Memory utilization:** Use a [Prometheus probe](../../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on the CloudWatch Agent's `mem_used_percent` metric \(CloudWatch does not expose memory by default\).
- **OOM events:** Use a [command probe](../../../../../resilience-testing/chaos-testing/probes/command-probe.md) that greps `dmesg` for `Killed process` lines.
- **Application availability:** Use an [HTTP probe](../../../../../resilience-testing/chaos-testing/probes/http-probe.md) to detect downtime if the application is OOM-killed.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running:
1. Check memory via SSM.
2. Check for OOM-killer events.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The chaos pod terminates the stress workload; memory is released to the kernel.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio cancels the in-flight SSM command.
- **Manual recovery:** If the stress workload outlives the experiment, kill it via SSM: `pkill -f stress` or `pkill -f <stress-binary>`.
- **Application restart:** If the application was OOM-killed during the fault, restart it via your normal restart workflow \(systemd, kubelet, supervisor\).
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Linux-only payload:** The fault stresses Linux instances. For Windows hosts, use `windows-ec2-memory-hog`.
- **SSM Agent required:** Instances without the SSM Agent online cannot be targeted.
- **OOM victim is not deterministic:** The OOM-killer scores victims based on `oom_score`, which depends on process size and `oom_score_adj`. The stress workload usually scores highest, but a misconfigured application can also be killed.
- **Swap interactions:** If the instance has swap configured, the OOM threshold is delayed and the fault may appear "soft" until swap fills.
- **CloudWatch memory metric:** AWS does not expose memory utilization by default. Install the CloudWatch Agent on the target instance to track memory metrics for probes.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

EC2 memory hog fails with InvalidInstanceId

The SSM Agent is not online for the target instance. Confirm with `aws ssm describe-instance-information --filters "Key=InstanceIds,Values=<instance-id>"`. If the instance is missing, install the SSM Agent and attach an instance profile that includes `AmazonSSMManagedInstanceCore`.

EC2 memory hog runs but no memory pressure is visible

The most common causes are: the in-instance stress tool failed to install \(set `INSTALL_DEPENDENCIES=True` and check network egress from the instance, or use `PROXY`\); `MEMORY_CONSUMPTION` is far below available memory; or you are reading default CloudWatch metrics which do not include memory. Install the CloudWatch Agent on the instance to expose `mem_used_percent`, or run `free -h` via SSM during the fault.

EC2 memory hog killed the application instead of the stress workload

The OOM-killer chose your application because it scored highest on `oom_score`. Set the application's `oom_score_adj` to a negative value \(for example `-500`\) via systemd's `OOMScoreAdjust`, or run it under a cgroup with a `memory.high` limit lower than the host. Re-run with a smaller `MEMORY_CONSUMPTION` first to confirm the fix.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [EC2 CPU hog](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-cpu-hog.md): Stress CPU instead of memory.
- [EC2 IO stress](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-io-stress.md): Stress filesystem IO instead of memory.
- [Windows EC2 memory hog](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/windows-ec2-memory-hog.md): Memory stress for Windows instances.

| [Previous EC2 IO Stress](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-io-stress.md) | [Next EC2 Network Latency](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-network-latency.md) |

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

 --parameters 'commands=["free -h && cat /proc/meminfo | head -10"]'
```
--parameters 'commands=["dmesg -T | grep -i \"killed process\" | tail -5"]'
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

EC2 memory hog consumes a configurable amount of memory \(in MB or as a percentage of total\) inside a target EC2 instance for a configurable duration. The fault dispatches the stress workload via AWS Systems Manager Run Command, so the target instance must have the SSM Agent installed and an IAM role that permits SSM messages.

Use EC2 memory hog to test how a workload reacts when its host runs out of memory: do OOM kills land on the right processes, do JVM heap sizes hit hard limits, does autoscaling provision replacement capacity in time?

Property

Value

**Fault ID**

`ec2-memory-hog`

**Target**

EC2 instances

**Failure type**

Resource

**Chaos infrastructure**

Kubernetes

**Supported environments**

All except Windows instances

**Reversible**

Yes. The fault removes its change on the instance when it ends.