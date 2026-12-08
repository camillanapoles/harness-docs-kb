---
title: "vmware-service-stop"
path: /resilience-testing/chaos-testing/chaos-faults/vmware/linux/vmware-service-stop.md
depth: 5
in_degree: 4
out_degree: 9
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Service outage:** When the service is stopped, does the workload route around the outage inside the SLO?
- **Health-check fidelity:** Do health checks fail correctly when the service is down?
- **Recovery time:** When the service is restarted, how long until the workload is healthy again?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **vCenter reachable:** The chaos infrastructure can reach `GOVC_URL` over port 443.
- **VMware Tools running on the guest:** Verify with `vmware-toolbox-cmd -v`.
- **Service management permissions:** `VM_USER_NAME` can stop and start `SERVICE_NAME` \(typically requires `sudo systemctl stop|start <unit>`\).
- **vCenter chaos role:** `GOVC_USERNAME` is mapped to the chaos role per [VMware permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/permissions.md).

### PermissionsDirect link to heading(permissions)

**On vCenter.** Map `GOVC_USERNAME` to the chaos role described in [VMware permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/permissions.md). The role needs Guest Operations \(Program execution, Modifications, Queries\).

**On the guest OS.** `VM_USER_NAME` must be able to run `systemctl stop <unit>` and `systemctl start <unit>`.

Go to [VMware fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/permissions.md) for the combined permissions that cover every VMware fault.

### AuthenticationDirect link to heading(authentication)

The fault signs in to vCenter with `GOVC_USERNAME` and `GOVC_PASSWORD`, and to the guest with `VM_USER_NAME` and `VM_PASSWORD`. Go to [VMware fault authentication](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/authentication.md) to store them.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

**Required**

Tunable

Description

Default

`VM_NAME`

Name of the target VM as it appears in vCenter.

`VM_USER_NAME`

OS user account on the target VM.

`VM_PASSWORD`

Password for `VM_USER_NAME`.

`SERVICE_NAME`

Comma-separated list of systemd unit names to stop.

**Chaos**

`SERVICE_EXIT_TYPE`

`graceful` \(normal stop\) or `forceful` \(hard kill\).

`graceful`

`SELF_HEALING_SERVICES`

If `enable`, the fault explicitly restarts the service at the end. Set to `disable` when an external supervisor restarts it.

`disable`

`TOTAL_CHAOS_DURATION`

Total duration of the fault in seconds.

`30`

`CHAOS_INTERVAL`

Delay in seconds between iterations.

`10`

`SEQUENCE`

`parallel` or `serial` when multiple services are targeted.

`parallel`

**Authentication**

`GOVC_URL`

vCenter server URL.

`""`

`GOVC_USERNAME`

vCenter user mapped to the chaos role.

`""`

`GOVC_PASSWORD`

Password for `GOVC_USERNAME`.

`""`

`GOVC_INSECURE`

Skip SSL certificate verification when set to `true`.

`true`

The fault also supports the [common tunables](../../../../../resilience-testing/chaos-testing/chaos-faults/common-tunables.md) shared by every fault.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The fault authenticates to vCenter, opens a Guest Operations session on `VM_NAME` as `VM_USER_NAME`, runs `systemctl stop <SERVICE_NAME>` \(or a forceful equivalent when `SERVICE_EXIT_TYPE=forceful`\), waits `TOTAL_CHAOS_DURATION` seconds, and starts the service again when `SELF_HEALING_SERVICES=enable`.
- The targeted service is stopped on `VM_NAME` for the chaos window.
- Dependent workloads see connection failures or unhealthy health checks.
- After the duration ends, the service is restarted \(either by the fault when `SELF_HEALING_SERVICES=enable`, or by an external supervisor\).

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Service up:** Use a [command probe](../../../../../resilience-testing/chaos-testing/probes/command-probe.md) running `systemctl is-active <unit>` and assert the service returns to `active`.
- **Workload health:** Use an [HTTP probe](../../../../../resilience-testing/chaos-testing/probes/http-probe.md) on a user-visible endpoint.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the fault takes effect and then clears:
1. SSH into the VM during the chaos window.
The service should be `inactive (dead)` during the window.
2. After the fault ends, confirm recovery.
The service should be back to `active (running)`.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its own change when it ends, but not everything it disrupted. Observe the following cases:
- **End of duration:** If `SELF_HEALING_SERVICES=enable`, the chaos pod runs `systemctl start <SERVICE_NAME>` to restore the service. Otherwise, recovery depends on an external supervisor or the user.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio also triggers the restart when `SELF_HEALING_SERVICES=enable`.
- **Manual recovery:** SSH into the VM and run `sudo systemctl start <SERVICE_NAME>` if the service is still stopped.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Systemd-centric:** The fault expects `systemctl`. Non-systemd init systems may need a custom approach.
- **VMware Tools required:** Without VMware Tools, the fault cannot run.
- **No mid-flight resize:** Adjusting `SERVICE_NAME` or `SERVICE_EXIT_TYPE` mid-run is not supported; abort and re-run.
- **Single VM per run:** Each fault run targets one `VM_NAME`.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

VMware service stop fails with unit not found

Verify the exact systemd unit name with `systemctl list-units --type=service` inside the VM. `SERVICE_NAME` must match the unit name \(with or without the `.service` suffix, as `systemctl` accepts both\).

Service did not restart after VMware service stop ended

If `SELF_HEALING_SERVICES=disable`, the fault relies on an external supervisor to restart the service. Either set `SELF_HEALING_SERVICES=enable` or restart the service manually with `sudo systemctl start <SERVICE_NAME>`.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [VMware process kill](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/linux/vmware-process-kill.md): Kill a process by PID instead of stopping a systemd unit.

| [Previous VMware Process Kill](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/linux/vmware-process-kill.md) | [Next Linux](../../../../../resilience-testing/chaos-testing/chaos-faults/linux.md) |

Last updated 12 days ago

Was this helpful?
```
systemctl status <SERVICE_NAME>
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

VMware service stop stops the services listed in `SERVICE_NAME` \(comma-separated systemd unit names\) on the Linux VM `VM_NAME` for `TOTAL_CHAOS_DURATION` seconds, then optionally restarts them based on `SELF_HEALING_SERVICES`. Use `SERVICE_EXIT_TYPE=graceful` for a normal stop or `forceful` for a hard kill. The fault uses VMware Tools \(Guest Operations API\) to act inside the guest as `VM_USER_NAME`.

Use VMware service stop to test how a workload on a VMware-hosted VM behaves when a critical service is down: whether dependent services degrade gracefully, whether load balancers route around the outage, whether monitoring detects the regression within the alerting SLA, and whether on-call alerts fire correctly.

Property

Value

**Fault ID**

`vmware-service-stop`

**Target**

systemd services on Linux VMs on vCenter

**Failure type**

State

**Chaos infrastructure**

Kubernetes

**Supported environments**

Linux VMs with VMware Tools and systemd in all

**Reversible**

Partial. The fault starts the services again only when `SELF_HEALING_SERVICES` is `enable`; otherwise a supervisor must.