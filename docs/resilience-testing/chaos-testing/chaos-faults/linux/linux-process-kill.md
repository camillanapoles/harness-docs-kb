---
title: "linux-process-kill"
path: /resilience-testing/chaos-testing/chaos-faults/linux/linux-process-kill.md
depth: 4
in_degree: 2
out_degree: 11
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Restart resilience:** When a target process is killed, does systemd \(or the supervisor\) restart it within the expected window?
- **Graceful shutdown:** Does the process honor `SIGTERM` and shut down cleanly, or does it leak files, sockets, or locks?
- **Force-kill recovery:** With `FORCE_KILL=true`, does the application recover from an abrupt termination without data loss?
- **Monitoring fidelity:** Do alerts on process absence and service unavailability fire within the alerting SLA?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Linux chaos infrastructure installed:** The `linux-chaos-infrastructure` systemd service is `active` on the target VM and the infrastructure is in `CONNECTED` state. Go to [Linux chaos infrastructure](../../../../resilience-testing/chaos-testing/infrastructure/linux.md) to install it.
- **At least one selector provided:** Provide at least one of `PROCESS_IDS`, `PROCESS_NAMES`, or `PROCESS_COMMAND`. With none set, the fault has no targets and exits.

### PermissionsDirect link to heading(permissions)

The fault is classified as a **Basic** Linux fault. The fault runs with the privileges of the Linux chaos infrastructure systemd service \(root user and root user group\) on the target VM. No cloud credentials are needed.

Go to [Linux fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/linux/permissions.md) for the combined permissions that cover every Linux fault.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add Linux process kill to an experiment in Chaos Studio.

**Process selectors \(provide at least one\)**

Tunable

Description

Default

`PROCESS_IDS`

Comma-separated process IDs to kill \(for example, `1234,5678`\).

`""`

`PROCESS_NAMES`

Comma-separated process names to match \(for example, `nginx,httpd`\).

`""`

`PROCESS_COMMAND`

Substring of the command line used to select target processes.

`""`

**Chaos**

`DURATION`

Total duration of the fault. Accepts `[hours]h[minutes]m[seconds]s` format \(for example, `30s`, `1m25s`\). During the duration, the fault repeatedly kills matching processes that respawn.

`30s`

`FORCE_KILL`

Send `SIGKILL` \(`true`\) instead of `SIGTERM` \(`false`\). `SIGTERM` lets the process clean up; `SIGKILL` is immediate and cannot be trapped.

`false`

The fault also supports the [common tunables](../../../../resilience-testing/chaos-testing/chaos-faults/common-tunables.md) shared by every fault.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The fault resolves the target processes from `PROCESS_IDS`/`PROCESS_NAMES`/`PROCESS_COMMAND` and sends `SIGTERM` \(or `SIGKILL` if `FORCE_KILL` is `true`\) for `DURATION`. Processes that respawn within the duration are killed again.
- Matching processes receive the configured signal and terminate.
- If a supervisor \(systemd, runit, monit, custom script\) restarts the process, the fault kills it again until the duration ends.
- Application clients connected to the process see connection resets or timeouts.
- After the duration ends, no more kill signals are sent; the process can stay running on the next respawn.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Process presence:** Use a [command probe](../../../../resilience-testing/chaos-testing/probes/command-probe.md) running `pgrep -f <name>` and assert the PID changed \(indicating restart\).
- **Service availability:** Use an [HTTP probe](../../../../resilience-testing/chaos-testing/probes/http-probe.md) on a user-visible endpoint served by the process.
- **Restart metrics:** Use a [Prometheus probe](../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on systemd `node_systemd_unit_state` or application restart counters.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the fault takes effect and then clears:
1. Confirm the process was killed.
The PID should change \(or the service report a restart\) during the chaos window.
2. Inspect Linux chaos infrastructure logs.
Look for the resolved targets and the kill signal sent.
3. Check the service log for graceful-shutdown evidence.
With `SIGTERM`, you should see clean shutdown logs; with `SIGKILL`, the process stops without farewell entries.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its own change when it ends, but not everything it disrupted. Observe the following cases:
- **End of duration:** The fault stops killing the process when `DURATION` elapses. The supervisor restarts the process on the next attempt.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio also stops the kill loop.
- **Manual recovery:** If the process did not restart automatically \(no supervisor\), restart it manually with `sudo systemctl start <service>` or the appropriate command.
- **Workload recovery:** Clients that lost their connections must reconnect; any work-in-progress lost on a `SIGKILL` must be reconciled by the application.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Selector dependency:** A typo in `PROCESS_NAMES` or `PROCESS_COMMAND` results in no targets and no chaos.
- **Single VM scope:** Each fault run targets one VM \(the VM hosting the selected Linux chaos infrastructure\).
- **Self-kill safeguard:** The fault cannot reliably kill the Linux chaos infrastructure service itself; if your selector matches the Linux chaos infrastructure process, the fault may abort early.
- **Supervisor dependency:** Without a supervisor, killed processes stay dead until you start them manually.
- **No data recovery:** `SIGKILL` may leave open files, lock files, or in-memory state in an inconsistent state; recovery is application-specific.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

Linux process kill did not kill any process

The selectors did not match any running process. Verify with `pgrep -f <process-name>` or `pgrep -f <process-command>` on the target VM. Also confirm at least one of `PROCESS_IDS`, `PROCESS_NAMES`, or `PROCESS_COMMAND` is set.

Process keeps respawning before the fault ends

This is expected: the fault kills matching processes throughout `DURATION`. The supervisor restarts them and the fault kills them again. Increase `DURATION` to extend the disruption window or use `FORCE_KILL=true` if `SIGTERM` is not enough.

Process did not restart after the experiment ended

If no supervisor is configured \(no systemd unit, no runit or monit script\), the process will stay dead. Start it manually with `sudo systemctl start <service>` or the appropriate command and configure a supervisor for future runs.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [Linux service restart](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-service-restart.md): Stop and restart a systemd service end-to-end instead of killing a process.
- [Linux network loss](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-network-loss.md): Disrupt the process via the network instead of killing it.
- [Linux CPU stress](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-cpu-stress.md): Slow down the process via CPU starvation instead of killing it.

| [Previous Linux Network Rate Limit](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-network-rate-limit.md) | [Next Linux Service Restart](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-service-restart.md) |

Last updated 12 days ago

Was this helpful?
```bash
pgrep -f <process-name-or-command>
sudo systemctl status <service>
```
```bash
sudo journalctl -u linux-chaos-infrastructure -n 100 --no-pager
```
```bash
sudo journalctl -u <service> --since "5 minutes ago" --no-pager
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Linux process kill terminates processes matching `PROCESS_IDS`, `PROCESS_NAMES`, or `PROCESS_COMMAND` on the target Linux machine. Termination uses `SIGTERM` by default, or `SIGKILL` when `FORCE_KILL` is `true`. The fault runs through the Linux chaos infrastructure systemd service installed on the target VM.

Use Linux process kill to test how a workload behaves when a critical process disappears: whether the system restarts it via systemd or a supervisor, whether dependent services degrade gracefully, whether work-in-progress is recovered cleanly, and whether monitoring detects the absence within the alerting SLA.

Property

Value

**Fault ID**

`linux-process-kill`

**Target**

Processes on Linux hosts

**Failure type**

State

**Chaos infrastructure**

Linux

**Supported environments**

All

**Reversible**

Partial. The fault stops killing when it ends but does not restart the processes; a supervisor such as systemd must.