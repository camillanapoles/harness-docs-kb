---
title: "permissions"
path: /resilience-testing/chaos-testing/chaos-faults/vmware/permissions.md
depth: 4
in_degree: 16
out_degree: 4
images_b64: 0
---
## Before you beginDirect link to heading(before-you-begin)
- **vCenter access:** You can create roles and assign permissions in vCenter, for example as an administrator.
- **Credentials:** You know the vCenter user and, for Linux VM faults, the guest user that the faults sign in as. Go to [VMware fault authentication](../../../../resilience-testing/chaos-testing/chaos-faults/vmware/authentication.md) to store them.
* * *

## Network pathsDirect link to heading(network-paths)

From

To

Port

Used by

Kubernetes chaos infrastructure

Harness

443, outbound

Every fault

vCenter

ESXi hosts that run the target VMs

Linux VM faults, which reach the guest through Guest Operations

Application health endpoints

As needed

[Resilience probes](../../../../resilience-testing/chaos-testing/probes.md) that validate the experiment
* * *

## Chaos roleDirect link to heading(chaos-role)

Create a role with these privileges in vCenter under **Administration** > **Access Control** > **Roles**, and assign it to the chaos user on the VMs, folders, or clusters you target.

Privilege group

Privileges

**Datastore**

Browse datastore

**Global**

Cancel task

**Scheduled task**

Create tasks, Modify task, Remove task, Run task

**vApp**

Power off, Power on

**Virtual machine > Change configuration**

Acquire disk lease, Add existing disk, Add new disk, Add or remove device, Advanced configuration, Change CPU count, Change memory, Change settings, Change resource, Modify device settings, Remove disk, Rename, Reset guest information, Upgrade virtual machine compatibility

**Virtual machine > Guest operations**

Guest operation alias modification, Guest operation alias query, Guest operation modifications, Guest operation program execution, Guest operation queries

**Virtual machine > Interaction**

Answer question, Configure CD media, Configure floppy media, Connect devices, Console interaction, Guest operating system management by VIX API, Install VMware Tools, Power off, Power on, Reset, Suspend

**Virtual machine > Snapshot management**

Create snapshot, Remove snapshot, Rename snapshot, Revert to snapshot

### Least-privilege roleDirect link to heading(least-privilege-role)

The chaos role covers every VMware fault. If you run only some faults, grant only what they use:
- **vCenter faults:** Virtual machine > Interaction > Power off and Power on.
- **Linux VM faults:** Virtual machine > Guest operations > Guest operation program execution, Guest operation modifications, and Guest operation queries.
* * *

## Guest OS rightsDirect link to heading(guest-os-rights)

Linux VM faults run their commands as the guest user in `VM_USER_NAME`. That user needs the rights below. For commands that need root, give the user `sudo` with `NOPASSWD` for those commands, or use the root account.

Faults

What the guest user must be able to do

CPU hog and memory hog

Run `stress-ng`, and `pkill` to stop it on abort

IO stress

Run `stress-ng` and write to its working directory

Network latency, network loss, and network rate limit

Run `tc qdisc` on `NETWORK_INTERFACE`, which needs root

DNS chaos

Run the DNS interceptor, bind its port, update `iptables`, and update `/etc/resolv.conf` if required

HTTP latency, HTTP reset peer, and HTTP response modify

Run `toxiproxy-server`, bind `PROXY_PORT`, and update `iptables`, which needs root

Process kill

Own the target processes, or kill them with `sudo`

Service stop

Run `systemctl stop` and `systemctl start` on the target units, which needs root
* * *

## TroubleshootingDirect link to heading(troubleshooting)

A VMware fault fails with NoPermission although the chaos role exists

The role is not assigned to the chaos user on the target VM, or it is assigned on a folder without **Propagate to children**. Check the VM's **Permissions** tab in vCenter for the user and role.

A Linux VM fault fails with "Operation not permitted" in the guest

The guest user cannot run the fault's command as root. Give `VM_USER_NAME` passwordless `sudo` for the command, such as `tc` or `iptables`, or run the fault as root.
* * *

## Next stepsDirect link to heading(next-steps)
- Go to [VMware fault authentication](../../../../resilience-testing/chaos-testing/chaos-faults/vmware/authentication.md) to store the credentials.
- Go to [VMware](../../../../resilience-testing/chaos-testing/chaos-faults/vmware.md) to choose a fault.

| [Previous VMware Fault Authentication](../../../../resilience-testing/chaos-testing/chaos-faults/vmware/authentication.md) | [Next vCenter](../../../../resilience-testing/chaos-testing/chaos-faults/vmware/vcenter.md) |

Last updated 12 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

VMware faults need two kinds of access. Every fault signs in to vCenter as a user whose role grants the chaos privileges. Linux VM faults also sign in to the guest OS, where the user needs the rights to run the fault's commands. Each fault page lists its own privileges under **Permissions**; this page gives one role that covers them all.