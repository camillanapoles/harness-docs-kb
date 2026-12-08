---
title: "linux-disk-fill"
path: /resilience-testing/chaos-testing/chaos-faults/linux/linux-disk-fill.md
depth: 4
in_degree: 4
out_degree: 11
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Write paths under ENOSPC:** When `FILL_PATH` runs out of space, do application writes fail cleanly or wedge?
- **Log rotation:** Does logrotate \(or equivalent\) kick in and free space before the volume fills?
- **Monitoring fidelity:** Do disk-space alerts \(`node_filesystem_avail_bytes`, `df -h`\) fire within the alerting SLA?
- **Recovery:** After the fill file is removed, do the application and monitoring return to baseline without a restart?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Linux chaos infrastructure installed:** The `linux-chaos-infrastructure` systemd service is `active` on the target VM and the infrastructure is in `CONNECTED` state. Go to [Linux chaos infrastructure](../../../../resilience-testing/chaos-testing/infrastructure/linux.md) to install it.
- **Writable target path:** `FILL_PATH` exists, is writable by the Linux chaos infrastructure service, and resides on a filesystem with enough headroom for `FILL_STORAGE`.
- `dd`**available:** The fault uses `dd` from coreutils to write the fill file.

### PermissionsDirect link to heading(permissions)

The fault is classified as a **Basic** Linux fault. The fault runs with the privileges of the Linux chaos infrastructure systemd service \(root user and root user group\) on the target VM. No cloud credentials are needed.

Go to [Linux fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/linux/permissions.md) for the combined permissions that cover every Linux fault.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add Linux disk fill to an experiment in Chaos Studio.

**Required**

Tunable

Description

Default

`FILL_PATH`

Absolute path where the fill file is created. Must exist and be writable by the Linux chaos infrastructure service.

**Chaos**

`DURATION`

Total duration of the fault. Accepts `[hours]h[minutes]m[seconds]s` format \(for example, `30s`, `1m25s`, `1h3m2s`\).

`30s`

`FILL_STORAGE`

Amount of storage to fill. Accepts absolute values \(for example, `256m`, `1g`\) or a percentage of the volume \(for example, `50%`\).

`50%`

`DATA_BLOCK_SIZE`

Block size used by `dd` when writing the fill file. Larger blocks fill faster; smaller blocks complete on volumes with small free space.

`256k`

The fault also supports the [common tunables](../../../../resilience-testing/chaos-testing/chaos-faults/common-tunables.md) shared by every fault.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The fault writes a fill file under `FILL_PATH` using `dd` until it occupies `FILL_STORAGE`, holds for `DURATION`, then deletes the file and frees the space.
- Free space on the volume hosting `FILL_PATH` drops by approximately `FILL_STORAGE` for the duration of the fault.
- New writes by other processes on the same volume may fail with `ENOSPC` \("No space left on device"\) if the volume reaches 100%.
- Disk-space monitoring \(`node_filesystem_avail_bytes`, `df -h`\) reports the reduced free space.
- After the duration ends, the fill file is removed and free space returns to baseline.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Disk space:** Use a [Prometheus probe](../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on `node_filesystem_avail_bytes{mountpoint="<mount>"}` and assert it dropped during the chaos window.
- **Write errors:** Use a [command probe](../../../../resilience-testing/chaos-testing/probes/command-probe.md) to scan application logs for `ENOSPC` or "No space left on device" entries.
- **End-to-end availability:** Use an [HTTP probe](../../../../resilience-testing/chaos-testing/probes/http-probe.md) on a user-visible endpoint that exercises a write path.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the volume filled and was reclaimed:
1. Observe free space on the target volume.
Free space should drop by approximately `FILL_STORAGE` during the chaos window and return to baseline afterwards.
2. Inspect Linux chaos infrastructure logs.
Look for the fault start, the fill file path, the dd progress, and the fault end markers.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The fault deletes the fill file when `DURATION` elapses; free space returns to baseline.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio also triggers the cleanup.
- **Manual recovery:** If the fill file survives an abort, remove it with `sudo rm <FILL_PATH>/<fill-file>` \(the Linux chaos infrastructure logs record the exact filename\).
- **Workload recovery:** Applications that experienced `ENOSPC` may need to be restarted if they cached the failure state.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Filesystem-level only:** The fault fills space at the filesystem level. The fault does not exhaust inodes; for inode exhaustion use a custom fault.
- **One path per run:** A single experiment fills exactly one path on the target VM. Use multiple experiments to fill multiple volumes.
- **Disk-cache effects:** Filling a volume close to 100% can degrade other I/O on the same disk due to fragmentation and cache pressure.
- **No mid-flight resize:** `FILL_STORAGE` cannot be adjusted during the chaos window; abort and re-run the experiment to change it.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

Linux disk fill fails with no such file or directory

`FILL_PATH` must exist on the target VM and be writable by the `linux-chaos-infrastructure` service \(which runs as root\). Verify with `sudo test -w <FILL_PATH>` and create the directory if missing with `sudo mkdir -p <FILL_PATH>`.

Linux disk fill does not fill the volume to the configured FILL\_STORAGE

If the volume has less free space than `FILL_STORAGE`, the fault fills to whatever is available. Reduce `FILL_STORAGE` or run `df -h` to confirm headroom before the experiment.

Disk space stays low after Linux disk fill ends

If the fill file was not removed \(for example, the experiment aborted ungracefully\), delete it manually with `sudo rm <FILL_PATH>/<fill-file>`. The exact filename is recorded in the `sudo journalctl -u linux-chaos-infrastructure` logs.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [Linux FS fill](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-fs-fill.md): Fill a filesystem path with a smaller tunable surface.
- [Linux disk I/O stress](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-disk-io-stress.md): Stress disk I/O bandwidth instead of capacity.
- [Linux memory stress](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-memory-stress.md): Consume memory instead of disk space.

| [Previous Linux CPU Stress](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-cpu-stress.md) | [Next Linux Disk I/O Stress](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-disk-io-stress.md) |

Last updated 12 days ago

Was this helpful?
```bash
df -h <mount-of-FILL_PATH>
ls -lh <FILL_PATH>
```
```bash
sudo journalctl -u linux-chaos-infrastructure -n 100 --no-pager
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Linux disk fill writes a file under `FILL_PATH` until it occupies `FILL_STORAGE` of space \(or `FILL_STORAGE` percent of the volume\) on the target Linux machine for `DURATION`, then removes the file and frees the space. The fault runs through the Linux chaos infrastructure systemd service installed on the target VM.

Use Linux disk fill to test how a workload behaves when its writable storage fills up: whether the application surfaces a clean `ENOSPC` error or wedges, whether log rotation kicks in, whether monitoring detects low disk space within the alerting SLA, and whether the system recovers automatically once space is reclaimed.

Property

Value

**Fault ID**

`linux-disk-fill`

**Target**

Linux hosts

**Failure type**

Resource

**Chaos infrastructure**

Linux

**Supported environments**

All

**Reversible**

Yes. The fault deletes its fill file when it ends.