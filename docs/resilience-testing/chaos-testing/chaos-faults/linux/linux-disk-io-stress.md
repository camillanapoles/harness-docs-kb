---
title: "linux-disk-io-stress"
path: /resilience-testing/chaos-testing/chaos-faults/linux/linux-disk-io-stress.md
depth: 4
in_degree: 4
out_degree: 11
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **I/O headroom:** When `WORKERS` workers saturate `FILE_SYSTEM_UTILISATION` of the volume, does the application stay inside its latency SLA?
- **Database resilience:** Does the database surface clean degradation under I/O contention, or does it crash or hang?
- **Noisy neighbour:** Do other processes on the same disk degrade when the chaos workers consume their share of I/O bandwidth?
- **Monitoring fidelity:** Do alerts on `node_disk_io_time_seconds_total` and disk saturation fire within the alerting SLA?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Linux chaos infrastructure installed:** The `linux-chaos-infrastructure` systemd service is `active` on the target VM and the infrastructure is in `CONNECTED` state. Go to [Linux chaos infrastructure](../../../../resilience-testing/chaos-testing/infrastructure/linux.md) to install it.
- **Target volume exists:** `VOLUME_MOUNT_PATH` is mounted and writable by the Linux chaos infrastructure service. Leave empty to stress the default volume.
- **stress-ng available:** The fault uses [`stress-ng`](https://github.com/ColinIanKing/stress-ng), which is installed by the Linux chaos infrastructure installer.

### PermissionsDirect link to heading(permissions)

The fault is classified as a **Basic** Linux fault. The fault runs with the privileges of the Linux chaos infrastructure systemd service \(root user and root user group\) on the target VM. No cloud credentials are needed.

Go to [Linux fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/linux/permissions.md) for the combined permissions that cover every Linux fault.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add Linux disk I/O stress to an experiment in Chaos Studio.

**Chaos**

Tunable

Description

Default

`DURATION`

Total duration of the fault. Accepts `[hours]h[minutes]m[seconds]s` format \(for example, `30s`, `1m25s`, `1h3m2s`\).

`30s`

`FILE_SYSTEM_UTILISATION`

Filesystem utilization to apply per worker. Accepts absolute values \(for example, `256m`, `1g`\) or a percentage of the volume \(for example, `10%`\).

`10%`

`VOLUME_MOUNT_PATH`

Volume mount path on which to apply the I/O stress. Leave empty to use the default volume.

`""`

`WORKERS`

Number of disk I/O workers to start.

`1`

The fault also supports the [common tunables](../../../../resilience-testing/chaos-testing/chaos-faults/common-tunables.md) shared by every fault.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The fault spawns `WORKERS` `stress-ng` I/O workers that exercise `FILE_SYSTEM_UTILISATION` of `VOLUME_MOUNT_PATH` for `DURATION`, then stops the workers.
- Disk I/O on the target volume rises sharply; `iostat` reports elevated `%util`, await, and IOPS.
- Application reads and writes on the same volume slow down in proportion to their I/O share.
- Other processes co-located on the volume experience degraded I/O latency.
- After the duration ends, the workers exit and I/O returns to baseline.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Disk utilization:** Use a [Prometheus probe](../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on `rate(node_disk_io_time_seconds_total[1m])` and assert it rose during the chaos window.
- **Application latency:** Use an [HTTP probe](../../../../resilience-testing/chaos-testing/probes/http-probe.md) on a user-visible endpoint that exercises a read or write path.
- **Database throughput:** Use a [command probe](../../../../resilience-testing/chaos-testing/probes/command-probe.md) to assert the database under test maintains acceptable QPS.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm I/O was saturated and then released:
1. Observe live disk I/O.
You should see elevated `%util` and high I/O bandwidth from the `stress-ng` workers during the chaos window.
2. List the chaos workers.
The workers exit when the chaos duration ends.
3. Inspect Linux chaos infrastructure logs.
Look for the fault start, the worker count, the target volume, and the fault end markers.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The chaos workers exit when `DURATION` elapses; I/O returns to baseline.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio signals the chaos workers to exit.
- **Manual recovery:** If a worker survives an abort, kill it with `sudo pkill -f stress-ng` on the target VM.
- **Workload recovery:** Applications resume normal I/O throughput as soon as the workers exit.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Single VM scope:** Each fault run targets one VM \(the VM hosting the selected Linux chaos infrastructure\).
- **Bandwidth-only stress:** The fault saturates I/O bandwidth; it does not exhaust filesystem capacity \(use [Linux disk fill](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-disk-fill.md) for that\).
- **Volume dependent:** Effectiveness depends on the volume's baseline IOPS and bandwidth. On large NVMe disks the workers may need to be increased to produce a measurable effect.
- **Worker scaling:** Spawning many workers may saturate CPU before disk bandwidth on small instances.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

Linux disk I/O stress shows no measurable I/O rise

On fast volumes \(NVMe, SSD\), a single worker may not saturate the disk. Increase `WORKERS` or `FILE_SYSTEM_UTILISATION` and verify with `iostat -xz 1` that `%util` rises. Also confirm the `linux-chaos-infrastructure` systemd service is `active` and `CONNECTED`.

Linux disk I/O stress fails because VOLUME\_MOUNT\_PATH is not writable

The path must be writable by the `linux-chaos-infrastructure` service \(which runs as root\). Verify with `sudo test -w <VOLUME_MOUNT_PATH>`. Leave the field empty to fall back to the default volume. Go to [Linux fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/linux/permissions.md) to check which faults need root.

CPU saturates before disk during Linux disk I/O stress

On small VMs, many `stress-ng` I/O workers may saturate CPU first. Reduce `WORKERS` or run on a larger VM. Use `top` or `mpstat` to confirm whether CPU is the bottleneck.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [Linux disk fill](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-disk-fill.md): Fill the disk instead of stressing I/O bandwidth.
- [Linux memory stress](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-memory-stress.md): Apply memory pressure instead of I/O.
- [Linux FS fill](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-fs-fill.md): Fill a filesystem path with a smaller tunable surface.

| [Previous Linux Disk Fill](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-disk-fill.md) | [Next Linux DNS Error](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-dns-error.md) |

Last updated 12 days ago

Was this helpful?
```bash
iostat -xz 1 5
iotop -bn1 | head -20
```
```bash
ps -ef | grep -E "stress-ng" | grep -v grep
```
```bash
sudo journalctl -u linux-chaos-infrastructure -n 100 --no-pager
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Linux disk I/O stress runs `WORKERS` I/O workers that consume `FILE_SYSTEM_UTILISATION` of the filesystem at `VOLUME_MOUNT_PATH` on the target Linux machine for `DURATION`, then stops the workers and frees the I/O bandwidth. The fault runs through the Linux chaos infrastructure systemd service installed on the target VM.

Use Linux disk I/O stress to test how a workload behaves when disk I/O slows down: whether application latency stays inside the SLA when reads and writes are slower, whether the database under test maintains throughput, whether noisy-neighbour effects appear on co-located processes, and whether monitoring detects the saturation within the alerting SLA.

Property

Value

**Fault ID**

`linux-disk-io-stress`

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