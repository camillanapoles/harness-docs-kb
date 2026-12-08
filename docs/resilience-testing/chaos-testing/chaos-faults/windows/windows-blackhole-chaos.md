---
title: "windows-blackhole-chaos"
path: /resilience-testing/chaos-testing/chaos-faults/windows/windows-blackhole-chaos.md
depth: 4
in_degree: 4
out_degree: 9
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Dependency outage:** When a downstream dependency is unreachable, does the caller honour its timeout and circuit-breaker policy?
- **Backup endpoint failover:** Does the workload fail over to a backup endpoint inside the SLA?
- **Alert fidelity:** Do downstream alerts fire inside the alerting SLA?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Windows chaos infrastructure:** The `WindowsChaosInfrastructure` service is running on the target VM and the infrastructure shows as **Connected** in Harness. Go to [Windows infrastructure](../../../../resilience-testing/chaos-testing/infrastructure/windows.md) to install it.
- **Administrator privileges:** Blackhole chaos is an Advanced fault and requires the Windows chaos infrastructure to run as administrator.
- **Destination known:** You know the destination hosts or IPs to block.

### PermissionsDirect link to heading(permissions)

The fault is classified as **Advanced**. The Windows chaos infrastructure must be installed and running with administrator privileges to mutate Windows Firewall \(or equivalent\) rules.

Go to [Windows fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/windows/permissions.md) for the combined permissions that cover every Windows fault.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

**Chaos**

Tunable

Description

Default

`DURATION`

Total duration of the fault as a Go duration string \(for example `30s`, `5m`\).

`30s`

`DESTINATION_HOSTS`

Comma-separated list of destination hostnames to block.

`""`

`IP_ADDRESSES`

Comma-separated list of destination IPs/CIDRs to block.

`""`

`SERVER_HOST`

Hostname/IP of an endpoint to exclude from the block \(typically your control-plane endpoint\).

`""`

Provide at least one of `DESTINATION_HOSTS` or `IP_ADDRESSES`. To block all egress traffic to every destination, leave both empty \(in which case `SERVER_HOST` is the only sanctioned reachable endpoint\).

The fault also supports the [common tunables](../../../../resilience-testing/chaos-testing/chaos-faults/common-tunables.md) shared by every fault.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The Windows chaos infrastructure on the target VM installs firewall rules that drop traffic to each host in `DESTINATION_HOSTS` and each IP/CIDR in `IP_ADDRESSES` \(excluding `SERVER_HOST`\) for `DURATION`, then removes the rules.
- All egress traffic from the VM to the blocked destinations is dropped.
- Callers may see timeouts and connection failures.
- After the duration ends, the firewall rules are removed and connectivity returns to baseline.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Reachability:** Use a [command probe](../../../../resilience-testing/chaos-testing/probes/command-probe.md) running `Test-NetConnection <host>` and assert success after the fault ends.
- **Workload:** Use an [HTTP probe](../../../../resilience-testing/chaos-testing/probes/http-probe.md) and assert error budget is respected.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the fault takes effect and then clears:
1. During the chaos window, from the target VM run `Test-NetConnection <DESTINATION_HOSTS_entry>` in PowerShell. The probe should report unreachable.
2. Inspect the Windows Firewall rules.
The chaos rules should be present during the window and removed afterwards.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The Windows chaos infrastructure removes the firewall rules.
- **Abort the experiment early:** Stopping the experiment also removes the rules.
- **Manual recovery:** If the rules survive, remove them with `Remove-NetFirewallRule -DisplayName "*HCE*"` as administrator.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Outbound only:** The fault blocks outbound traffic from the VM. Inbound is unaffected.
- **DNS at start:** `DESTINATION_HOSTS` is resolved when the rules are installed. DNS changes during the chaos window are not picked up.
- **Administrator required:** This is an Advanced fault and requires the Windows chaos infrastructure to run as administrator.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

Windows blackhole chaos has no observable effect

Confirm the firewall rules were installed \(`Get-NetFirewallRule | Where-Object DisplayName -like *HCE*`\). Confirm `DESTINATION_HOSTS` resolves to the IP the workload actually contacts. If your workload uses a different egress path \(proxy, VPN\), the rule may not match.

Windows blackhole chaos fails with access denied

The Windows chaos infrastructure must run as administrator to mutate firewall rules. Reinstall the infrastructure as administrator and retry. Go to [Windows fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/windows/permissions.md) to check which faults need an administrator.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [Windows network latency](../../../../resilience-testing/chaos-testing/chaos-faults/windows/windows-network-latency.md): Add latency instead of blocking traffic.
- [Windows network loss](../../../../resilience-testing/chaos-testing/chaos-faults/windows/windows-network-loss.md): Drop a percentage of packets instead of blocking entirely.

| [Previous Windows Fault Permissions](../../../../resilience-testing/chaos-testing/chaos-faults/windows/permissions.md) | [Next Windows CPU Stress](../../../../resilience-testing/chaos-testing/chaos-faults/windows/windows-cpu-stress.md) |

Last updated 12 days ago

Was this helpful?
```bash
Get-NetFirewallRule | Where-Object DisplayName -like "*HCE*"
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Windows blackhole chaos blocks all network traffic from the target Windows VM to the destinations listed in `DESTINATION_HOSTS` and `IP_ADDRESSES` for `DURATION`, then removes the block. The fault runs through the Windows chaos infrastructure service on the target VM. Use `SERVER_HOST` to spare the target VM's own management endpoint when the fault needs to reach the VM during the experiment.

Use Windows blackhole chaos to test how a workload on a Windows VM behaves when a downstream dependency is unreachable: whether retries and timeouts work, whether circuit breakers open correctly, whether the workload fails over to a backup endpoint, and whether monitoring detects the regression within the alerting SLA.

Property

Value

**Fault ID**

`windows-blackhole-chaos`

**Target**

Windows VMs

**Failure type**

Network

**Chaos infrastructure**

Windows

**Supported environments**

All

**Reversible**

Yes. The fault removes its firewall rules when it ends.