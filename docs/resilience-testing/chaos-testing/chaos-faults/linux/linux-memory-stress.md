---
title: "linux-memory-stress"
path: /resilience-testing/chaos-testing/chaos-faults/linux/linux-memory-stress.md
depth: 4
in_degree: 5
out_degree: 12
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Memory headroom:** When `MEMORY` of additional memory is consumed by `WORKERS` workers, does the application stay inside its latency SLA?
- **OOM behavior:** Does the kernel OOM killer target the chaos workers or the application process when the host runs out of memory?
- **Monitoring fidelity:** Do alerts on memory pressure, swap usage, and `node_memory_MemAvailable_bytes` fire within the alerting SLA?
- **Caller behavior:** Do upstream callers degrade gracefully when the function under test slows down due to GC pressure or swap?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Linux chaos infrastructure installed:** The `linux-chaos-infrastructure` systemd service is `active` on the target VM and the infrastructure is in `CONNECTED` state. Go to [Linux chaos infrastructure](../../../../resilience-testing/chaos-testing/infrastructure/linux.md) to install it.
- **Memory headroom for chaos:** The VM has enough free memory and swap to absorb `WORKERS x MEMORY` \(or sufficient swap to back the allocation without an OOM kill, if that is not the intent\).
- **stress-ng available:** The fault uses [`stress-ng`](https://github.com/ColinIanKing/stress-ng), which is installed by the Linux chaos infrastructure installer.

### PermissionsDirect link to heading(permissions)

The fault is classified as a **Basic** Linux fault. The fault runs with the privileges of the Linux chaos infrastructure systemd service \(root user and root user group\) on the target VM. No cloud credentials are needed.

Go to [Linux fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/linux/permissions.md) for the combined permissions that cover every Linux fault.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add Linux memory stress to an experiment in Chaos Studio.

**Chaos**

Tunable

Description

Default

`DURATION`

Total duration of the fault. Accepts `[hours]h[minutes]m[seconds]s` format \(for example, `30s`, `1m25s`, `1h3m2s`\).

`30s`

`MEMORY`

Memory to consume per worker. Accepts absolute values \(for example, `256m`, `1g`\) or a percentage of total memory \(for example, `50%`\).

`256m`

`WORKERS`

Number of memory workers to start. Total memory consumed is approximately `WORKERS x MEMORY`.

`1`

The fault also supports the [common tunables](../../../../resilience-testing/chaos-testing/chaos-faults/common-tunables.md) shared by every fault.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The fault spawns `WORKERS` `stress-ng` memory workers each allocating `MEMORY` for `DURATION`, then releases the memory back to the system.
- Memory utilization on the target VM rises by approximately `WORKERS x MEMORY`.
- `MemAvailable` decreases; swap usage may rise if the host is configured with swap.
- If total allocation exceeds host memory and swap, the kernel OOM killer may terminate the largest memory consumer.
- After the duration ends, the workers exit and memory returns to baseline.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Memory utilization:** Use a [Prometheus probe](../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on `node_memory_MemAvailable_bytes` and assert it dropped during the chaos window.
- **OOM events:** Use a [command probe](../../../../resilience-testing/chaos-testing/probes/command-probe.md) to scan `dmesg` for `Out of memory: Killed process` entries on the target VM.
- **Application latency:** Use an [HTTP probe](../../../../resilience-testing/chaos-testing/probes/http-probe.md) on the user-visible endpoint and assert p95/p99 stays inside the SLA.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm memory was consumed and then released:
1. Observe live memory on the target VM.
`used` rises by approximately `WORKERS x MEMORY` during the chaos window and returns to baseline afterwards.
2. List the chaos workers.
The workers exit when the chaos duration ends.
3. Inspect Linux chaos infrastructure logs.
Look for the fault start, the configured memory and worker count, and the fault end markers.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The chaos workers exit when `DURATION` elapses; memory returns to baseline.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio signals the chaos workers to exit.
- **Manual recovery:** If a worker survives an abort, kill it with `sudo pkill -f stress-ng` on the target VM.
- **OOM kill recovery:** If the kernel OOM killer terminated the application instead of a chaos worker, restart the application service \(`sudo systemctl restart <service>`\).
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Single VM scope:** Each fault run targets one VM \(the VM hosting the selected Linux chaos infrastructure\).
- **Allocation only:** The fault allocates memory but does not exercise specific memory access patterns; for pattern-driven tests use `stress-ng` directly.
- **OOM is process-wide:** If the kernel OOM killer fires, it may choose the application process instead of a chaos worker; size `MEMORY` accordingly.
- **No mid-flight resize:** The configured memory cannot be changed during the chaos window; abort and re-run the experiment to adjust.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

Linux memory stress shows no measurable memory rise

Confirm the `linux-chaos-infrastructure` systemd service is `active` on the target VM and the infrastructure is in `CONNECTED` state. Check that `MEMORY` is a valid value \(for example, `256m`, `50%`, `1g`\) and that `WORKERS` is at least `1`.

OOM killer terminated the application instead of the chaos worker

The OOM killer scores processes by memory footprint; large applications can be picked over the chaos workers. Reduce `MEMORY` to leave more headroom or tune `oom_score_adj` on the application process if you intend the chaos workers to be the OOM target.

Memory stays elevated after the experiment ends

If `stress-ng` workers survive an abort, kill them with `sudo pkill -f stress-ng` on the target VM. The kernel may keep memory in page cache after release; this is normal and is reclaimed on demand.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [Linux CPU stress](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-cpu-stress.md): Apply CPU stress instead of memory.
- [Linux JVM memory stress](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-jvm-memory-stress.md): Apply memory pressure inside a target Java process instead of the whole VM.
- [Linux disk fill](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-disk-fill.md): Consume disk space instead of memory.

| [Previous Linux JVM Trigger GC](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-jvm-trigger-gc.md) | [Next Linux Network Corruption](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-network-corruption.md) |

Last updated 12 days ago

Was this helpful?
```bash
free -m
vmstat 1 5
```
```bash
ps -ef | grep -E "stress-ng" | grep -v grep
```
```bash
sudo journalctl -u linux-chaos-infrastructure -n 100 --no-pager
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Linux memory stress allocates `MEMORY` of memory across `WORKERS` workers on the target Linux machine for `DURATION`, then frees the memory back to the system. The fault runs through the Linux chaos infrastructure systemd service installed on the target VM.

Use Linux memory stress to test how a workload behaves when free memory shrinks: whether applications swap or get OOM-killed, whether monitoring detects the pressure within the alerting SLA, whether the kernel's OOM killer targets the right process, and whether downstream consumers degrade gracefully when callers crash.

Property

Value

**Fault ID**

`linux-memory-stress`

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