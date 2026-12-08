---
title: "linux-service-restart"
path: /resilience-testing/chaos-testing/chaos-faults/linux/linux-service-restart.md
depth: 4
in_degree: 2
out_degree: 11
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Restart resilience:** Does the service come back cleanly after a stop, or does it leave stale state behind?
- **Dependent behavior:** Do clients reconnect cleanly when the service flaps, or do connections pile up?
- **Self-healing:** With `SELF_HEALING_SERVICES=true`, does systemd auto-restart trigger within the expected window?
- **Monitoring fidelity:** Do alerts on `node_systemd_unit_state` and end-to-end availability fire within the alerting SLA?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Linux chaos infrastructure installed:** The `linux-chaos-infrastructure` systemd service is `active` on the target VM and the infrastructure is in `CONNECTED` state. Go to [Linux chaos infrastructure](../../../../resilience-testing/chaos-testing/infrastructure/linux.md) to install it.
- **Target services exist:** Each entry in `SERVICES` is a systemd unit visible to `systemctl status <name>` on the target VM.
- **systemd present:** The fault uses `systemctl` to stop and start services.

### PermissionsDirect link to heading(permissions)

The fault is classified as an **Advanced** Linux fault. The fault requires the Linux chaos infrastructure systemd service to run with the root user and root user group on the target VM so it can manage systemd units. No cloud credentials are needed.

Go to [Linux fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/linux/permissions.md) for the combined permissions that cover every Linux fault.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add Linux service restart to an experiment in Chaos Studio.

**Required**

Tunable

Description

Default

`SERVICES`

Comma-separated list of systemd services to restart \(for example, `nginx.service,postgresql.service`\).

**Chaos**

`DURATION`

Total duration of the fault. Accepts `[hours]h[minutes]m[seconds]s` format.

`30s`

`SEQUENCE`

Execution order for multiple services. Accepts `parallel` \(stop all then start all\) or `serial` \(one at a time\).

`parallel`

`SELF_HEALING_SERVICES`

When `true`, the fault stops services and relies on systemd auto-restart instead of explicitly starting them. Useful for testing systemd `Restart=on-failure`.

`false`

`INTERVAL`

Time between stop and start cycles for each service. Accepts `[hours]h[minutes]m[seconds]s`.

The fault also supports the [common tunables](../../../../resilience-testing/chaos-testing/chaos-faults/common-tunables.md) shared by every fault.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The fault stops each service in `SERVICES` \(in `parallel` or `serial`\), waits `INTERVAL`, then starts the service. Repeats until `DURATION` ends. With `SELF_HEALING_SERVICES=true`, the fault stops the services and lets systemd auto-restart handle the recovery.
- Each target service transitions to `inactive` \(or `failed`\) after the stop, then back to `active` after the start.
- `systemctl status <service>` reports the down/up cycles.
- Application clients connected to the service see connection resets during the stop window; reconnects succeed after start.
- After the duration ends, the services are left in their started state.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Service state:** Use a [Prometheus probe](../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on `node_systemd_unit_state{name="<service>"}` and assert the active/inactive flips happened.
- **Restart count:** Use a [command probe](../../../../resilience-testing/chaos-testing/probes/command-probe.md) running `systemctl show <service> -p NRestarts` and assert it incremented.
- **End-to-end availability:** Use an [HTTP probe](../../../../resilience-testing/chaos-testing/probes/http-probe.md) on a user-visible endpoint served by the service.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the fault takes effect and then clears:
1. Inspect the service state during chaos.
The active/inactive transitions and the `NRestarts` counter should reflect the chaos cycles.
2. Tail the service journal.
Look for stop and start markers for each cycle.
3. Inspect Linux chaos infrastructure logs.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The fault stops the cycle loop when `DURATION` elapses. The last action is a start, so services are left running \(unless `SELF_HEALING_SERVICES=true`\).
- **Abort the experiment early:** Stopping the experiment from Chaos Studio also stops the cycle loop and attempts a final start.
- **Manual recovery:** If a service is left in `inactive` or `failed` after the fault, start it manually with `sudo systemctl start <service>` and investigate the journal.
- **Workload recovery:** Clients reconnect on the next attempt; any work-in-progress lost during the stop window must be reconciled by the application.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **systemd only:** The fault uses `systemctl`. SysV-init or other process supervisors are not directly supported.
- **Single VM scope:** Each fault run targets one VM.
- **Service typo:** A non-existent service in `SERVICES` causes the fault to fail without affecting valid entries.
- **Self-kill safeguard:** Targeting `linux-chaos-infrastructure.service` will sever the fault's connection to the control plane and is not allowed in practice.
- **Parallel sequence:** With `SEQUENCE=parallel`, all services are stopped at the same time, which can cascade failures across dependents.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

Linux service restart failed with unit not found

One of the `SERVICES` entries does not exist on the target VM. Verify with `sudo systemctl list-units --all | grep <service>`. Use the full unit name including the `.service` suffix \(for example, `nginx.service`\).

Service did not restart with SELF\_HEALING\_SERVICES=true

systemd auto-restart only triggers when the unit has `Restart=on-failure` \(or `always`\) configured. Verify with `sudo systemctl show <service> -p Restart`. If unset, set `SELF_HEALING_SERVICES=false` to let the fault start the service explicitly.

Service left in failed state after the experiment

The service may have failed to start cleanly. Inspect with `sudo systemctl status <service>` and `sudo journalctl -u <service> --since '5 minutes ago'`. Reset and restart with `sudo systemctl reset-failed <service> && sudo systemctl start <service>`.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [Linux process kill](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-process-kill.md): Kill the underlying process without involving systemd.
- [Linux network loss](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-network-loss.md): Disrupt the service via the network instead of restarting it.
- [Linux CPU stress](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-cpu-stress.md): Slow the service via CPU starvation instead of restarting it.

| [Previous Linux Process Kill](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-process-kill.md) | [Next Linux Time Chaos](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-time-chaos.md) |

Last updated 12 days ago

Was this helpful?
```bash
sudo systemctl status <service>
sudo systemctl show <service> -p ActiveState,SubState,NRestarts
```
```bash
sudo journalctl -u <service> --since "5 minutes ago" --no-pager
```
```bash
sudo journalctl -u linux-chaos-infrastructure -n 100 --no-pager
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Linux service restart stops the systemd services in `SERVICES` on the target Linux machine and then starts them again after `INTERVAL`, repeating the stop-start cycle for `DURATION`. Multiple services run in `parallel` or `serial` based on `SEQUENCE`. When `SELF_HEALING_SERVICES` is `true`, the fault relies on systemd auto-restart instead of explicitly starting the services. The fault runs through the Linux chaos infrastructure systemd service installed on the target VM.

Use Linux service restart to test how a workload behaves when a critical service flaps: whether dependents reconnect cleanly, whether work-in-progress is recovered, whether monitoring detects the down/up transitions, and whether systemd auto-restart kicks in within the alerting SLA.

Property

Value

**Fault ID**

`linux-service-restart`

**Target**

systemd services on Linux hosts

**Failure type**

State

**Chaos infrastructure**

Linux

**Supported environments**

All

**Reversible**

Yes. The last action of each cycle starts the service, so services are left running.