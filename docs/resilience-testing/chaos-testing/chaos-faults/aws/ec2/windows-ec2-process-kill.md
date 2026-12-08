---
title: "windows-ec2-process-kill"
path: /resilience-testing/chaos-testing/chaos-faults/aws/ec2/windows-ec2-process-kill.md
depth: 5
in_degree: 5
out_degree: 12
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Service recovery:** When a Windows service is killed, does Service Control Manager restart it within the configured recovery delay?
- **Watchdog behaviour:** Does a custom watchdog or supervisor \(NSSM, FireDaemon, custom\) respawn the process?
- **Cluster failover:** For clustered Windows applications \(SQL Server AlwaysOn, MSCS\), does a peer take over correctly when the local process dies?
- **Monitoring SLA:** Does the process-down alert fire within the SLA, and does the runbook accurately describe the recovery?
- **Multi-process coordination:** For applications composed of multiple processes that share state via named pipes or shared memory, do peers detect and recover from the loss?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **Target Windows EC2 instances:** Each instance is in the `running` state and registered with AWS Systems Manager.
- **Selection criteria:** Either `EC2_INSTANCE_ID` is set or `EC2_INSTANCE_TAG` is set.
- **Process selection:** Either `PROCESS_IDS` or `PROCESS_NAMES` is set; if both are empty, the fault has nothing to kill.

### PermissionsDirect link to heading(permissions)

The IAM principal the fault authenticates as needs the following AWS actions.

Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the combined permissions that cover every AWS fault.

### AuthenticationDirect link to heading(authentication)

The fault authenticates with a Harness file secret in `AWS_AUTHENTICATION_SECRET`, an IAM role for the chaos service account \(IRSA\), or a role in `ASSUME_ROLE_ARN`. Go to [AWS fault authentication](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/authentication.md) to set one up.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add Windows EC2 process kill to an experiment in Chaos Studio.

**Required**

Tunable

Description

Default

`REGION`

AWS region that hosts the target instances \(for example `us-east-1`\).

`INSTANCE_AFFECTED_PERC`

Percentage of matching instances \(by tag\) to affect. `0` corresponds to one instance.

`0`

**Targeting**

`EC2_INSTANCE_ID`

Comma-separated list of EC2 instance IDs to affect.

`""`

`EC2_INSTANCE_TAG`

Tag in `Key:Value` form matching candidate instances when `EC2_INSTANCE_ID` is empty.

`""`

`PROCESS_IDS`

Comma-separated list of process IDs \(PIDs\) to kill on each target host.

`""`

`PROCESS_NAMES`

Comma-separated list of process executable names \(for example `w3wp.exe`, `sqlservr`\) to kill on each target host.

`""`

**Chaos**

`FORCE`

`enable` to kill processes immediately \(equivalent to `Stop-Process -Force`\); `disable` to signal termination and allow graceful shutdown.

`disable`

`TOTAL_CHAOS_DURATION`

Duration of the fault in seconds. The fault re-issues the kill command periodically so that respawned processes are killed too.

`60`

`INSTALL_DEPENDENCIES`

Install supporting tooling on the Windows host if missing.

`true`

`SEQUENCE`

Order in which multiple instances are affected: `parallel` kills on all selected instances at once; `serial` does so one at a time.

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

The fault resolves the target instance list from `EC2_INSTANCE_ID` \(or by `EC2_INSTANCE_TAG`\), dispatches a PowerShell kill command via AWS Systems Manager Run Command to each selected Windows instance for the processes named in `PROCESS_IDS` and `PROCESS_NAMES`, and continues killing matching processes for `TOTAL_CHAOS_DURATION` seconds.
- Matching processes terminate immediately \(or after `Stop-Process` signals when `FORCE=disable`\).
- Windows services configured for automatic restart re-launch; custom supervisors respawn the process. The fault kills the respawned processes too.
- Dependent processes that maintain pipes, sockets, or shared memory with the killed process see disconnects.
- CloudWatch process metrics \(if collected by the CW Agent\) show the gap.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Process presence:** Use a [command probe](../../../../../resilience-testing/chaos-testing/probes/command-probe.md) that runs `Get-Process -Name <name>` and asserts the absence \(during the fault\) and presence \(after recovery\).
- **Service status:** Use a command probe that runs `Get-Service -Name <name>` and asserts on `Status`.
- **Application errors:** Use a [Prometheus probe](../../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on application or dependent-service error counters.
- **Cluster failover:** For clustered workloads, monitor cluster role ownership.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the process is killed and recovers:
1. Check process presence from the host \(via SSM Session Manager\).
During the fault the command should return nothing \(or transient entries from respawn attempts\). After recovery the process should be back.
2. Check Windows service state.
For a service backing the killed process, `Status` should oscillate between `Running` and `Stopped` during the fault.
3. Inspect SSM command status.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its own change when it ends, but not everything it disrupted. Observe the following cases:
- **End of duration:** The chaos pod stops killing processes; the host's service manager restores the process.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio cancels the SSM command.
- **Manual recovery:** If a critical process does not auto-recover \(no Windows service, no supervisor\), start it manually with `Start-Service` or by launching the executable.
- **Workload recovery:** Long-lived connections that depended on the killed process are not re-established by the fault; clients must reconnect.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Windows-only.**
- **SSM-managed hosts only.**
- **Auto-restart dependency:** The fault does not restart the process; it relies on the host's service manager or supervisor. Processes without an auto-restart configuration stay dead.
- **No protection against kernel processes:** Killing critical Windows system processes \(`csrss.exe`, `wininit.exe`\) will likely BSOD the instance.
- **Cross-region targeting:** A single experiment targets one region \(the value of `REGION`\).
* * *

## TroubleshootingDirect link to heading(troubleshooting)

Windows EC2 process kill fails with AccessDeniedException

The credentials supplied to the chaos pod do not have the required EC2 or SSM permissions. Confirm the IAM policy attached to the user, role, or IRSA service account includes `ec2:DescribeInstances`, `ssm:SendCommand`, `ssm:GetCommandInvocation`, and the `ec2messages:*` actions used by SSM. Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the actions each fault needs.

Process keeps running despite the kill command

The most common causes are: the process is protected by Windows \(such as a critical system process\); the supervisor respawns it faster than the kill cadence \(set `FORCE=enable` for an immediate hard kill\); or `PROCESS_NAMES` does not match the process executable name \(`Get-Process` is case-insensitive but expects the bare name without `.exe`\). Verify the exact process name with `Get-Process | Select Name, Id` on the host.

Instance BSOD or becomes unresponsive after the chaos window

The most common cause is killing a Windows system process or a critical driver. Avoid `PROCESS_NAMES` like `csrss`, `wininit`, `lsass`, `services`. Use a Windows test instance, list the safe-to-kill processes explicitly in `PROCESS_NAMES` \(for example `w3wp.exe` for IIS application pools\), and validate the experiment scope before running in production.

Service does not auto-restart after the chaos window

Windows services restart on failure only if the recovery options are configured. In `Services.msc` \(or via `sc.exe failure`\), set the first/second/third failures to **Restart the Service** on the affected service. Without recovery configured, the service stays `Stopped` after the fault ends.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [Windows EC2 CPU hog](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/windows-ec2-cpu-hog.md): Stress CPU on Windows instances without killing processes.
- [Windows EC2 memory hog](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/windows-ec2-memory-hog.md): Stress memory on Windows instances.
- [EC2 process kill](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-process-kill.md): Kill processes on Linux EC2 instances.

| [Previous Windows EC2 Network Loss](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/windows-ec2-network-loss.md) | [Next ECS](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs.md) |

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
Get-Process -Name <process-name> -ErrorAction SilentlyContinue
```
```bash
Get-Service -Name <service-name>
```
```bash
aws ssm list-command-invocations --region <region> --details --filters "key=Status,value=InProgress"
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Windows EC2 process kill kills one or more processes \(selected by `PROCESS_IDS` PIDs or `PROCESS_NAMES` names, optionally with `FORCE=enable` for an immediate hard kill\) on one or more Windows EC2 instances for a configurable duration. The fault repeatedly kills matching processes during `TOTAL_CHAOS_DURATION` so that respawns are also targeted; at the end of the fault, killing stops and the host's service manager \(or supervisor\) is left to restore the process as it normally would.

Use Windows EC2 process kill to test how a Windows-hosted workload behaves when its backing process dies: whether the service auto-restarts cleanly \(Windows service recovery\), whether dependent processes detect and respond to the loss, and whether monitoring detects the process disappearance quickly.

Property

Value

**Fault ID**

`windows-ec2-process-kill`

**Target**

Windows EC2 instances

**Failure type**

State

**Chaos infrastructure**

Kubernetes

**Supported environments**

All except Linux EC2 instances

**Reversible**

Partial. The fault stops killing when it ends but does not restart the processes; a service manager must.