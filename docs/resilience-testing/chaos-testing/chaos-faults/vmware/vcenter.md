---
title: "vcenter"
path: /resilience-testing/chaos-testing/chaos-faults/vmware/vcenter.md
depth: 4
in_degree: 2
out_degree: 5
images_b64: 0
---
## FaultsDirect link to heading(faults)

Fault

What it does

Failure type

Reversible

[VMware VM power off \(by MOID\)](../../../../resilience-testing/chaos-testing/chaos-faults/vmware/vcenter/vmware-vm-poweroff.md)

Powers off VMs selected by managed object ID

State

Yes

[VMware VM power off \(by name\)](../../../../resilience-testing/chaos-testing/chaos-faults/vmware/vcenter/vmware-vm-poweroff-by-name.md)

Powers off VMs selected by name
* * *

## TroubleshootingDirect link to heading(troubleshooting)

A VM stays powered off after a vCenter fault

The experiment was stopped before the fault powered the VM on, or the power-on task failed in vCenter. Check **Recent Tasks** in vCenter for the error, then power the VM on from vCenter.

A fault in this group fails with a NoPermission error

The vCenter user's role is missing Virtual machine > Interaction > Power off or Power on on the target VM. Go to [VMware fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/vmware/permissions.md) for the privileges.
* * *

## Next stepsDirect link to heading(next-steps)
- Go to [VMware fault authentication](../../../../resilience-testing/chaos-testing/chaos-faults/vmware/authentication.md) to store the vCenter credentials.
- Go to [VMware](../../../../resilience-testing/chaos-testing/chaos-faults/vmware.md) to browse other VMware faults.

| [Previous VMware Fault Permissions](../../../../resilience-testing/chaos-testing/chaos-faults/vmware/permissions.md) | [Next VMware VM Power Off \(by MOID\)](../../../../resilience-testing/chaos-testing/chaos-faults/vmware/vcenter/vmware-vm-poweroff.md) |

Last updated 12 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

vCenter faults power off VMs through the vSphere API and power them on again after the chaos duration. They act on the VM, not the guest, so they work for Linux and Windows VMs and need no VMware Tools. Use them to test how a service handles losing a host.