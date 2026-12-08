---
title: "azure-disk-loss"
path: /resilience-testing/chaos-testing/chaos-faults/azure/azure-disk-loss.md
depth: 4
in_degree: 4
out_degree: 11
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Storage loss handling:** When the data disk disappears, does the application surface a clean error or wedge on IO?
- **Filesystem recovery:** Does the filesystem remount cleanly when the disk is reattached?
- **Stateful workload resilience:** Do databases \(Postgres, MySQL, Cassandra\) recover from a brief storage outage?
- **Monitoring fidelity:** Do alerts on `Microsoft.Compute/disks/Availability` and application errors fire within the alerting SLA?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **Disks are data disks:** Every entry in `VIRTUAL_DISK_NAMES` is a managed data disk currently attached to a VM in `RESOURCE_GROUP`. OS disks are rejected.
- **Azure credentials available:** A service principal in a Harness file secret, workload identity, or a managed identity. Go to [Azure fault authentication](../../../../resilience-testing/chaos-testing/chaos-faults/azure/authentication.md) to set one up.
- **RBAC granted:** The principal includes the role listed below.

### PermissionsDirect link to heading(permissions)

The Azure principal used by the chaos pod needs the following role on the target resource group or subscription.

**Recommended built-in role:** `Virtual Machine Contributor`

**Custom role \(minimum actions\):**

Go to [Azure fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/azure/permissions.md) for the combined permissions that cover every Azure fault.

### AuthenticationDirect link to heading(authentication)

The fault authenticates with a service principal file secret in `AZURE_AUTHENTICATION_SECRET`, workload identity, or a managed identity. Go to [Azure fault authentication](../../../../resilience-testing/chaos-testing/chaos-faults/azure/authentication.md) to set one up.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add Azure disk loss to an experiment in Chaos Studio.

**Required**

Tunable

Description

Default

`VIRTUAL_DISK_NAMES`

Comma-separated list of managed data disk names.

`RESOURCE_GROUP`

Resource group that contains the disks.

**Chaos**

`TOTAL_CHAOS_DURATION`

Total duration of the fault in seconds. The disks stay detached for this period.

`30`

`CHAOS_INTERVAL`

Delay in seconds between successive iterations when running for more than one cycle.

`SCALE_SET`

Set to `enable` when the disks are attached to VMSS instances.

`""`

`SEQUENCE`

Order in which multiple disks are detached: `parallel` or `serial`.

`parallel`

**Authentication**

`AZURE_SUBSCRIPTION_ID`

Target Azure subscription ID.

`""`

`AZURE_CLIENT_ID`

Client ID of a user-assigned managed identity.

`""`

`AZURE_AUTHENTICATION_SECRET`

Identifier of the **File Secret in Harness Secret Manager** that contains the service principal JSON.

`""`

The fault also supports the [common tunables](../../../../resilience-testing/chaos-testing/chaos-faults/common-tunables.md) shared by every fault.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The fault reads the current attachment for each disk in `VIRTUAL_DISK_NAMES` \(the VM name and LUN\), updates the VM to detach the disk, waits for `TOTAL_CHAOS_DURATION`, then updates the VM again to reattach the disk on the same LUN.
- Each affected VM loses the data disk for the duration; the OS block device disappears.
- Filesystems mounted from the detached disk go into an IO error state; processes accessing them block or return `EIO` / `STATUS_DISK_OPERATION_FAILED`.
- Azure Monitor disk metrics drop to zero on the affected device.
- After the duration ends, the disk reattaches on the same LUN; depending on the workload, the filesystem may remount automatically.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Block device on the VM:** Use a [command probe](../../../../resilience-testing/chaos-testing/probes/command-probe.md) that SSHs to the VM and runs `lsblk`.
- **Application errors:** Use a [Prometheus probe](../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on the application's IO-error counter.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the fault takes effect and then clears:
1. Inspect disk attachment.
`managedBy` should be empty during the chaos window.
2. Inspect the VM's block devices.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The chaos pod reattaches each detached disk on the same LUN.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio also reattaches the disks.
- **Manual recovery:** Run `az vm disk attach --resource-group <rg> --vm-name <vm> --name <disk> --lun <lun>` for any disk that stayed detached \(LUN is recorded in the chaos pod logs\).
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Data disks only:** OS disks are not supported.
- **LUN preservation:** The fault reattaches on the same LUN as it was detached from; if a different process attached another disk to that LUN in the meantime, the call fails.
- **Same-subscription targeting:** A single experiment targets one `AZURE_SUBSCRIPTION_ID`.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

Azure disk loss fails with OS disk cannot be detached

`VIRTUAL_DISK_NAMES` contains an OS disk. The fault refuses to detach OS disks by design. Pass only data disk names; verify with `az disk show --query 'osType'` \(empty means data disk\).

Azure disk loss fails with AuthorizationFailed

The Azure principal is missing `Microsoft.Compute/virtualMachines/write` or `Microsoft.Compute/disks/write`. Assign `Virtual Machine Contributor` \(or a custom role with the required actions\) on the target resource group or subscription. Go to [Azure fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/azure/permissions.md) for the actions each fault needs.

Disk reattached but filesystem did not remount

The filesystem may not auto-remount depending on `/etc/fstab`. SSH into the VM and run `sudo mount -a` or remount the specific device. For application-level recovery, restart the dependent service.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [Azure instance IO stress](../../../../resilience-testing/chaos-testing/chaos-faults/azure/azure-instance-io-stress.md): Stress disk IO instead of detaching the disk.
- [Azure instance stop](../../../../resilience-testing/chaos-testing/chaos-faults/azure/azure-instance-stop.md): Stop the VM instead of detaching its disk.

| [Previous Azure AKS Node Down](../../../../resilience-testing/chaos-testing/chaos-faults/azure/azure-aks-node-down.md) | [Next Azure Instance CPU Hog](../../../../resilience-testing/chaos-testing/chaos-faults/azure/azure-instance-cpu-hog.md) |

Last updated 12 days ago

Was this helpful?
```
{
 "Name": "Harness Chaos Disk Loss",
 "Actions": [
  "Microsoft.Compute/virtualMachines/read",
  "Microsoft.Compute/virtualMachines/write",
  "Microsoft.Compute/disks/read",
  "Microsoft.Compute/disks/write",
  "Microsoft.Compute/virtualMachineScaleSets/virtualMachines/read",
  "Microsoft.Compute/virtualMachineScaleSets/virtualMachines/write"
 ],
 "AssignableScopes": ["/subscriptions/<SUBSCRIPTION_ID>"]
}
```
```bash
az disk show --resource-group <rg> --name <disk> \

 --query "{state:diskState,managedBy:managedBy}"
```
```bash
az vm run-command invoke --resource-group <rg> --name <vm> \

 --command-id RunShellScript --scripts "lsblk"
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Azure disk loss detaches one or more managed data disks listed in `VIRTUAL_DISK_NAMES` from their attached VMs \(in `RESOURCE_GROUP`, subscription `AZURE_SUBSCRIPTION_ID`\) for `TOTAL_CHAOS_DURATION` seconds, then reattaches them on the same LUN. OS disks are excluded by design.

Use Azure disk loss to test how a workload behaves when its storage disappears: whether the application surfaces clean IO errors, whether file systems remount cleanly when the disk returns, whether backup and DR strategies cover sudden volume loss, and whether monitoring detects the volume loss within the alerting SLA.

Property

Value

**Fault ID**

`azure-disk-loss`

**Target**

Managed data disks

**Failure type**

Storage

**Chaos infrastructure**

Kubernetes

**Supported environments**

All except OS disks

**Reversible**

Yes. The fault reattaches each disk to its original VM on the same LUN when it ends.