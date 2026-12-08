---
title: "gcp-vm-instance-stop"
path: /resilience-testing/chaos-testing/chaos-faults/gcp/gcp-vm-instance-stop.md
depth: 4
in_degree: 5
out_degree: 11
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **VM disappears:** When the target VM stops, do dependents \(load balancers, MIGs, GKE\) recover inside the SLA?
- **MIG auto-healing:** Does the managed instance group recreate the VM with the expected boot time?
- **GKE node-down handling:** If the VM is a GKE node, does the cluster drain pods and reschedule them on healthy nodes?
- **Client failover:** Do clients connected to the stopped VM fail over to surviving instances cleanly?
- **Monitoring fidelity:** Do alerts on `compute.googleapis.com/instance/uptime`, instance count, and end-to-end availability fire within the alerting SLA?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **Target VMs reachable:** Each entry in `VM_INSTANCE_NAMES` exists in the corresponding zone in `ZONES` and `GCP_PROJECT_ID`.
- **VM in**`RUNNING`**state:** The fault refuses to stop a VM that is already `TERMINATED` or `STOPPING`.
- **GCP credentials available:** A service account key in a Harness file secret, or Workload Identity on GKE. Go to [GCP fault authentication](../../../../resilience-testing/chaos-testing/chaos-faults/gcp/authentication.md) to set one up.
- **IAM permissions granted:** The service account includes the permissions listed below.

### PermissionsDirect link to heading(permissions)

The Google service account used by the chaos pod \(delivered through `GCP_AUTHENTICATION_SECRET` or Workload Identity\) needs the following IAM permissions on the target project.

Granting the predefined role `roles/compute.instanceAdmin.v1` covers these and is the simplest setup.

Go to [GCP IAM integration](../../../../resilience-testing/chaos-testing/chaos-faults/gcp/authentication.md) to use Workload Identity instead of a service account key.

Go to [GCP fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/gcp/permissions.md) for the combined permissions that cover every GCP fault.

### AuthenticationDirect link to heading(authentication)

The fault authenticates with a service account key file secret in `GCP_AUTHENTICATION_SECRET` or with Workload Identity on GKE. Go to [GCP fault authentication](../../../../resilience-testing/chaos-testing/chaos-faults/gcp/authentication.md) to set one up.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add GCP VM instance stop to an experiment in Chaos Studio.

**Required**

Tunable

Description

Default

`GCP_PROJECT_ID`

ID of the GCP project that contains the VM instances.

`VM_INSTANCE_NAMES`

Comma-separated list of VM instance names to stop \(for example `vm-1,vm-2`\).

`ZONES`

Comma-separated list of zones in the same order as `VM_INSTANCE_NAMES` \(for example `us-central1-a,us-central1-b`\).

**Chaos**

`TOTAL_CHAOS_DURATION`

Total duration of the fault in seconds. The VMs stay stopped for this period.

`60`

`CHAOS_INTERVAL`

Delay in seconds between successive iterations when running for more than one cycle.

`MANAGED_INSTANCE_GROUP`

When `enable`, the fault does not start the instances after the chaos; the MIG auto-healer recreates them.

`disable`

`SEQUENCE`

Order in which multiple instances are stopped: `parallel` stops all at once; `serial` stops them one at a time.

`parallel`

**Authentication**

`GCP_AUTHENTICATION_SECRET`

Identifier of the **File Secret in Harness Secret Manager** that contains the GCP service account JSON key. Not required when using Workload Identity.

`""`

The fault also supports the [common tunables](../../../../resilience-testing/chaos-testing/chaos-faults/common-tunables.md) shared by every fault.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The fault calls the Compute Engine API to stop each VM in `VM_INSTANCE_NAMES` \(in the matching zone from `ZONES`\), waits for `TOTAL_CHAOS_DURATION` seconds, then starts the VMs again \(unless `MANAGED_INSTANCE_GROUP=enable`\).
- The target VMs transition `RUNNING` → `STOPPING` → `TERMINATED` and stay there for `TOTAL_CHAOS_DURATION`.
- For GKE worker nodes: pods on the node go to `NotReady`/`Unknown`, then the scheduler reschedules them onto healthy nodes.
- For VMs behind a load balancer: health checks on the affected backends start to fail and traffic shifts to healthy backends.
- When `MANAGED_INSTANCE_GROUP=enable`: the MIG auto-healer launches a replacement VM with a new instance ID.
- After the duration ends \(and `MANAGED_INSTANCE_GROUP=disable`\), the VMs transition back to `RUNNING`.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Instance state:** Use a [command probe](../../../../resilience-testing/chaos-testing/probes/command-probe.md) running `gcloud compute instances describe <vm> --zone=<zone> --format='value(status)'` and assert the state changed.
- **Application availability:** Use an [HTTP probe](../../../../resilience-testing/chaos-testing/probes/http-probe.md) on the user-visible endpoint behind the load balancer.
- **MIG health:** Use a command probe running `gcloud compute instance-groups managed describe <mig>` to confirm the auto-healer recreated the VM.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the VM stopped and then restarted:
1. Inspect VM state with gcloud.
The status should be `STOPPING`/`TERMINATED` during the chaos window and `RUNNING` afterwards.
2. Inspect Cloud Monitoring metrics. Use the Cloud Console to inspect `compute.googleapis.com/instance/uptime` and confirm the gap during the chaos window.
3. Inspect Compute Engine audit logs.
The `stop` call from the chaos pod's service account should appear.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The chaos pod calls `instances.start` on every targeted VM \(unless `MANAGED_INSTANCE_GROUP=enable`\).
- **Abort the experiment early:** Stopping the experiment from Chaos Studio also calls `instances.start`.
- **Manual recovery:** If the chaos pod exited before restarting the VM, run `gcloud compute instances start <vm-name> --zone=<zone>` manually.
- **Workload recovery:** Boot time depends on the machine image and startup scripts; GKE node `Ready` transitions usually complete within 2-3 minutes.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Same-project targeting:** A single experiment targets one `GCP_PROJECT_ID`. Use multiple experiments for cross-project scope.
- **Zone alignment:** `ZONES` must match `VM_INSTANCE_NAMES` positionally; mismatches return an `Instance not found` error.
- **Spot/preemptible behavior:** GCP may not start preempted Spot VMs back automatically; combine with `MANAGED_INSTANCE_GROUP=enable` for MIG-managed VMs.
- **GKE Autopilot:** Not supported because GCP manages the underlying nodes.
- **MIG mode skips restart:** When `MANAGED_INSTANCE_GROUP=enable`, recovery is fully driven by the MIG auto-healer; the fault does not call `instances.start`.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

GCP VM instance stop fails with PermissionDenied

The service account used by the chaos pod does not have `compute.instances.stop` and `compute.instances.start`. Grant `roles/compute.instanceAdmin.v1` \(or the four permissions listed above\) on the target project and re-run. Go to [GCP fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/gcp/permissions.md) for the permissions each fault needs.

GCP VM instance stop fails with Instance not found

`VM_INSTANCE_NAMES` and `ZONES` must align positionally. Confirm with `gcloud compute instances list --filter='name=<vm-name>' --format='value(zone)'` that the zone is correct. Also confirm `GCP_PROJECT_ID` matches the project that owns the VMs.

VMs stayed STOPPED after the experiment ended

If `MANAGED_INSTANCE_GROUP=disable` and the chaos pod exited before restart, run `gcloud compute instances start <vm-name> --zone=<zone>` manually. If `MANAGED_INSTANCE_GROUP=enable`, check the MIG auto-healer \(`gcloud compute instance-groups managed describe <mig>`\) and confirm it created a replacement.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [GCP VM instance stop by label](../../../../resilience-testing/chaos-testing/chaos-faults/gcp/gcp-vm-instance-stop-by-label.md): Stop a percentage of VMs selected by label instead of named ones.
- [GCP VM disk loss](../../../../resilience-testing/chaos-testing/chaos-faults/gcp/gcp-vm-disk-loss.md): Detach disks instead of stopping VMs.
- [GCP SQL instance failover](../../../../resilience-testing/chaos-testing/chaos-faults/gcp/gcp-sql-instance-failover.md): Failover a Cloud SQL instance.

| [Previous GCP VM Disk Loss by Label](../../../../resilience-testing/chaos-testing/chaos-faults/gcp/gcp-vm-disk-loss-by-label.md) | [Next GCP VM Instance Stop by Label](../../../../resilience-testing/chaos-testing/chaos-faults/gcp/gcp-vm-instance-stop-by-label.md) |

Last updated 12 days ago

Was this helpful?
```
{
 "permissions": [
  "compute.instances.get",
  "compute.instances.start",
  "compute.instances.stop",
  "compute.instances.list"
 ]
}
```
```bash
gcloud compute instances describe <vm-name> \

 --zone=<zone> \

 --format="value(status)"
```
```bash
gcloud logging read 'resource.type=gce_instance AND protoPayload.methodName=v1.compute.instances.stop' --limit=10
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

GCP VM instance stop stops one or more Compute Engine VM instances listed in `VM_INSTANCE_NAMES` \(in `ZONES`, project `GCP_PROJECT_ID`\) for `TOTAL_CHAOS_DURATION` seconds, then starts them again. When `MANAGED_INSTANCE_GROUP=enable`, the fault does not start the stopped instances; it relies on the managed instance group \(MIG\) auto-healer to recreate them.

Use GCP VM instance stop to test how a workload behaves when a VM disappears: whether managed instance groups recreate the VM inside the alerting SLA, whether clients fail over cleanly, whether GKE node-down handling kicks in \(if the VM is a GKE node\), and whether monitoring detects the outage within the alerting SLA.

Property

Value

**Fault ID**

`gcp-vm-instance-stop`

**Target**

Compute Engine VM instances

**Failure type**

State

**Chaos infrastructure**

Kubernetes

**Supported environments**

All except GKE Autopilot nodes

**Reversible**

Yes. The fault starts the instances again when it ends, unless `MANAGED_INSTANCE_GROUP` is `enable`, in which case the managed instance group replaces them.