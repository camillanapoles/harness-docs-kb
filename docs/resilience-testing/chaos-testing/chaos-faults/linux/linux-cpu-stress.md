---
title: "linux-cpu-stress"
path: /resilience-testing/chaos-testing/chaos-faults/linux/linux-cpu-stress.md
depth: 4
in_degree: 5
out_degree: 12
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **CPU headroom:** When `WORKERS` cores are pinned at `LOAD`%, does the application stay inside its latency SLA?
- **Autoscaling fidelity:** Do CPU-driven autoscaling rules \(VM autoscaler, custom scripts\) trigger within the alerting SLA?
- **Noisy neighbour:** Do other processes co-located on the same VM degrade when the chaos workers consume their share?
- **Throttling and back-pressure:** Do upstream callers honor back-pressure when the function under test slows down?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Linux chaos infrastructure installed:** The `linux-chaos-infrastructure` systemd service is `active` on the target VM and the infrastructure is in `CONNECTED` state. Go to [Linux chaos infrastructure](../../../../resilience-testing/chaos-testing/infrastructure/linux.md) to install it.
- **CPU headroom for chaos:** The VM has at least `WORKERS` available cores. Pinning more workers than the host has cores still works but does not increase total load.
- **stress-ng available:** The fault uses [`stress-ng`](https://github.com/ColinIanKing/stress-ng), which is installed by the Linux chaos infrastructure installer. No manual install is required.

### PermissionsDirect link to heading(permissions)

The fault is classified as a **Basic** Linux fault. The fault runs with the privileges of the Linux chaos infrastructure systemd service \(root user and root user group\) on the target VM. No cloud credentials are needed.

Go to [Linux fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/linux/permissions.md) for the combined permissions that cover every Linux fault.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add Linux CPU stress to an experiment in Chaos Studio.

**Chaos**

Tunable

Description

Default

`DURATION`

Total duration of the fault. Accepts `[hours]h[minutes]m[seconds]s` format \(for example, `30s`, `1m25s`, `1h3m2s`\).

`30s`

`LOAD`

CPU load percentage to apply per worker \(0 to 100\). A value of `0` is treated as full load \(100%\).

`0`

`WORKERS`

Number of CPU workers to stress. Each worker pins one core at `LOAD` percent utilization.

`1`

The fault also supports the [common tunables](../../../../resilience-testing/chaos-testing/chaos-faults/common-tunables.md) shared by every fault.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The fault spawns `WORKERS` `stress-ng` workers at `LOAD` percent utilization for `DURATION`, then stops the workers and releases CPU back to the system.
- CPU utilization on the target VM rises by approximately `WORKERS x LOAD` percent for the duration of the fault.
- Application processes co-located on the VM slow down in proportion to their CPU share.
- CPU-driven monitoring \(`cpu_user`, `cpu_system`, `node_cpu_seconds_total{mode!="idle"}`\) reports the elevated utilization.
- After the duration ends, the workers exit and CPU returns to baseline.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **CPU utilization on the VM:** Use a [Prometheus probe](../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on `node_cpu_seconds_total` \(rate over the chaos window\) and assert it rises by the expected amount.
- **Application latency:** Use an [HTTP probe](../../../../resilience-testing/chaos-testing/probes/http-probe.md) on the user-visible endpoint and assert p95/p99 stays inside the SLA.
- **Autoscaling:** Use a [command probe](../../../../resilience-testing/chaos-testing/probes/command-probe.md) to verify the autoscaler added the expected capacity.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm CPU was loaded and then released:
1. Observe live CPU on the target VM.
You should see `WORKERS` worker cores pinned near the configured `LOAD` percent.
2. List the chaos workers.
The workers exit when the chaos duration ends.
3. Inspect Linux chaos infrastructure logs.
Look for the fault start, the worker count, and the fault end markers.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The chaos workers exit when `DURATION` elapses; CPU returns to baseline.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio signals the chaos workers to exit.
- **Manual recovery:** If a worker survives an abort, kill it with `sudo pkill -f stress-ng` on the target VM.
- **Workload recovery:** Application processes resume normal CPU share as soon as the workers exit.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Single VM scope:** Each fault run targets one VM \(the VM hosting the selected Linux chaos infrastructure\).
- **Worker pinning:** `WORKERS` is honored but pinning more workers than the host has cores does not increase total load beyond 100% per core.
- **Time-bounded only:** The fault is duration-based; there is no signal-driven exit before `DURATION` ends \(other than aborting the experiment\).
- **Same process tree:** Workers run inside the Linux chaos infrastructure service tree. If the Linux chaos infrastructure service is killed mid-experiment, the workers exit with it.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

Linux CPU stress shows no measurable CPU rise

Confirm the `linux-chaos-infrastructure` systemd service is `active` on the target VM and the infrastructure is in `CONNECTED` state in Chaos Studio. Then verify `LOAD` is greater than `0` \(or left at the default of `0`, which maps to 100%\) and that `WORKERS` is at least `1`.

Linux CPU stress fails because stress-ng is not found

`stress-ng` is installed by the Linux chaos infrastructure installer. Re-run the installer or install it manually with the distro package manager \(for example, `sudo apt install stress-ng` on Ubuntu\).

CPU stays elevated after Linux CPU stress ends

If `stress-ng` workers survive an abort, kill them with `sudo pkill -f stress-ng` on the target VM and check the `linux-chaos-infrastructure` systemd service logs with `sudo journalctl -u linux-chaos-infrastructure` for the abort path.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [Linux memory stress](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-memory-stress.md): Apply memory stress instead of CPU.
- [Linux disk I/O stress](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-disk-io-stress.md): Apply I/O stress to the disk.
- [Linux JVM CPU stress](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-jvm-cpu-stress.md): Apply CPU stress inside a target Java process instead of the whole VM.

| [Previous Linux API Status Code](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-api-status-code.md) | [Next Linux Disk Fill](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-disk-fill.md) |

Last updated 12 days ago

Was this helpful?
```bash
top -bn1 | head -5
mpstat -P ALL 1 5
```
```bash
ps -ef | grep -E "stress-ng" | grep -v grep
```
```bash
sudo journalctl -u linux-chaos-infrastructure -n 100 --no-pager
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Linux CPU stress runs `WORKERS` busy workers at `LOAD` percent utilization each on the target Linux machine for `DURATION`, then stops the workers and frees the CPU. The fault runs through the Linux chaos infrastructure systemd service installed on the target VM and consumes CPU cycles in the same process tree.

Use Linux CPU stress to test how a workload behaves when compute headroom shrinks: whether application latency stays inside the SLA, whether autoscaling reacts on CPU pressure, whether noisy-neighbour effects appear on other processes on the same VM, and whether monitoring detects the load within the alerting SLA.

Property

Value

**Fault ID**

`linux-cpu-stress`

**Target**

Linux hosts

**Failure type**

Resource

**Chaos infrastructure**

Linux

**Supported environments**

All

**Reversible**

Yes. The stress workers exit when the fault ends.