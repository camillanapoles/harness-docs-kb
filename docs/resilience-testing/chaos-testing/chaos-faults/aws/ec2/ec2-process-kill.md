---
title: "ec2-process-kill"
path: /resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-process-kill.md
depth: 5
in_degree: 7
out_degree: 12
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Supervisor recovery:** When a managed process \(systemd unit, container, custom worker\) is killed, does the supervisor restart it within the expected window?
- **Crash semantics vs graceful shutdown:** When you kill a process with `SIGKILL` \(`FORCE=true`\) instead of `SIGTERM` \(`FORCE=false`\), does the application recover identically, or does state corruption surface?
- **Liveness probe correctness:** For containerized workloads, do liveness probes detect the failure and trigger a restart at the correct cadence?
- **Caller-side resilience:** When the process is unavailable, do upstream callers retry, fall back, or fail gracefully?
- **Observability coverage:** Does the kill surface in logs, traces, and alerts with enough context to drive a runbook?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **Target instance is reachable via SSM:** The instance has the SSM Agent running and an instance profile with the `AmazonSSMManagedInstanceCore` policy \(or equivalent\). Confirm with `aws ssm describe-instance-information --filters "Key=InstanceIds,Values=<id>"`.
- **Selector provided:** Either `EC2_INSTANCE_ID` or `EC2_INSTANCE_TAG` is set.
- **Processes identified:** `PROCESS_IDS` lists the PIDs to kill on the target instance.

### PermissionsDirect link to heading(permissions)
- `ec2:DescribeInstances` / `ec2:DescribeInstanceStatus` resolve the target instance and confirm reachability.
- `ssm:SendCommand` and `ssm:GetCommandInvocation` send the kill command and read its result.
- `ssm:CancelCommand` is used to roll back if the experiment is aborted mid-flight.
- `ssm:DescribeInstanceInformation` confirms the SSM Agent is online before the fault starts.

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

`PROCESS_IDS`

Comma-separated list of PIDs to kill on the target instance \(for example `1234,1235`\).

`EC2_INSTANCE_ID` *or* `EC2_INSTANCE_TAG`

One of these must be set to select the target instance\(s\).

`""`

**Chaos**

`TOTAL_CHAOS_DURATION`

Duration of the fault in seconds.

`30`

`INSTANCE_AFFECTED_PERC`

Percentage of matching instances to target \(applies only when using `EC2_INSTANCE_TAG`\). `0` targets one instance.

`0`

`FORCE`

When `true`, kills with `SIGKILL` \(force kill\); when `false`, sends `SIGTERM` for graceful shutdown.

`false`

`INSTALL_DEPENDENCIES`

Install dependencies inside the target instance if missing. Set to `False` to skip.

`True`

`PROXY`

HTTP/HTTPS proxy used by the in-instance installer \(for example `https_proxy=http://proxy.server`\). Leave empty when no proxy is needed.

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

The fault also supports the [common tunables](../../../../../resilience-testing/chaos-testing/chaos-faults/common-tunables.md) shared by every fault.

**Use force deliberately**

`FORCE=false` \(SIGTERM\) tests graceful-shutdown paths. `FORCE=true` \(SIGKILL\) simulates a hard crash and skips the application's shutdown hooks. Run both to validate full coverage.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The fault sends an SSM Run Command to the selected instance\(s\) in `REGION` that kills the PIDs listed in `PROCESS_IDS` \(using `SIGKILL` when `FORCE=true`, otherwise `SIGTERM`\), held for `TOTAL_CHAOS_DURATION` seconds before the experiment exits.
- The named processes terminate on the target instance\(s\).
- If a supervisor \(systemd, container runtime, custom watchdog\) is responsible for the process, a replacement starts and the application recovers; if not, the process stays gone until the host is rebooted or the application is redeployed.
- Callers of the process may see connection resets, 5xx responses, or timeouts depending on what the process serves.
- Logs on the target instance typically show the kill signal received by the process.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Process state on the target:** Use a [command probe](../../../../../resilience-testing/chaos-testing/probes/command-probe.md) running `aws ssm send-command --document-name AWS-RunShellScript --parameters 'commands=["pgrep <process>"]'` to confirm the kill.
- **Application availability:** Use an [HTTP probe](../../../../../resilience-testing/chaos-testing/probes/http-probe.md) against an endpoint served by the killed process to detect downtime and measure restart time.
- **Supervisor restart events:** Use a [Prometheus probe](../../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on `node_systemd_unit_state{state="active"}` \(or the equivalent for your supervisor\) to confirm the restart.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the processes are gone:
1. Run a process query via SSM.
2. Check supervisor logs. For systemd:
You should see a stop event followed by a restart.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its own change when it ends, but not everything it disrupted. Observe the following cases:
- **End of duration:** The chaos pod stops issuing kill commands.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio cancels any in-flight SSM command.
- **Manual recovery:** If the killed process has no supervisor, restart it manually \(`systemctl restart <service>` via SSM, `kubectl rollout restart` for a Kubernetes workload, or your platform's equivalent\).
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **PID stability:** PIDs change across reboots and supervisor restarts. Capture the PID immediately before the experiment or target a long-lived process whose PID file is stable.
- **SSM Agent required:** Instances without the SSM Agent running cannot be targeted. Bake the agent into your AMI or install it via cloud-init.
- **Single command per instance:** Multiple PIDs are passed to a single kill command; if the command fails midway, some processes may have already exited and others may not.
- **No payload control:** The fault only kills processes. The fault does not modify their behavior or arguments. Use `ec2-cpu-hog` or `ec2-memory-hog` for resource-level chaos.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

EC2 process kill fails with InvalidInstanceId

The SSM Agent is not online for the target instance. Confirm with `aws ssm describe-instance-information --filters "Key=InstanceIds,Values=<instance-id>"`. If the instance is missing, install the SSM Agent \(it ships with Amazon Linux 2 and most official AMIs\) and attach an instance profile that includes `AmazonSSMManagedInstanceCore`.

EC2 process kill reports success but the process is still running

The most common causes are: the PID in `PROCESS_IDS` does not exist on the target instance; `FORCE=false` sent `SIGTERM` and the process ignored or trapped the signal; or a supervisor restarted the process instantly. Verify by running `ps -p <pid>` via SSM during the fault, and rerun with `FORCE=true` to use `SIGKILL` if the process traps `SIGTERM`.

EC2 process kill fails with AccessDeniedException calling ssm:SendCommand

The chaos pod's IAM principal lacks `ssm:SendCommand` or related SSM permissions. Add `ssm:SendCommand`, `ssm:GetCommandInvocation`, `ssm:DescribeInstanceInformation`, `ssm:CancelCommand`, `ssm:GetDocument`, and `ssm:DescribeDocument` to the policy. If using `ASSUME_ROLE_ARN`, also confirm the trust policy allows the source identity. Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the actions each fault needs.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [EC2 stop by ID](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-stop-by-id.md): Stop the whole host instead of killing a single process.
- [EC2 CPU hog](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-cpu-hog.md): Stress CPU inside the instance via SSM instead of killing a process.
- [SSM chaos by ID](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ssm/ssm-chaos-by-id.md): Run any SSM document for arbitrary in-instance chaos.

| [Previous EC2 Network Loss](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-network-loss.md) | [Next EC2 Stop by ID](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-stop-by-id.md) |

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

 --parameters 'commands=["ps -p <pid> -o pid,comm || echo missing"]'
```
--parameters 'commands=["journalctl -u <service> --since \"5 minutes ago\""]'
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

EC2 process kill kills one or more processes identified by PID inside a target EC2 instance for a configurable duration. The host stays running; only the named processes are terminated. The fault dispatches the kill via AWS Systems Manager Run Command, so the target instance must have the SSM Agent installed and an IAM role that permits SSM messages.

Use EC2 process kill to test how the workload reacts when a critical process disappears: does a supervisor \(systemd, container runtime, custom watchdog\) restart it cleanly, does the application surface the failure to its callers, and how long until traffic recovers?

Property

Value

**Fault ID**

`ec2-process-kill`

**Target**

EC2 instances

**Failure type**

State

**Chaos infrastructure**

Kubernetes

**Supported environments**

All

**Reversible**

Partial. The fault does not restart the killed processes; a process manager such as systemd must.