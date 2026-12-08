---
title: "gcp-vm-instance-stop-by-label"
path: /resilience-testing/chaos-testing/chaos-faults/gcp/gcp-vm-instance-stop-by-label.md
depth: 4
in_degree: 2
out_degree: 10
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Tagged subset failure:** When `INSTANCE_AFFECTED_PERCENTAGE` of VMs labeled `INSTANCE_LABEL` stop, do dependents recover inside the SLA?
- **Multi-AZ resilience:** Spread the label across multiple `ZONES` and verify the workload survives losing one zone's worth of instances.
- **MIG auto-healing:** Does the managed instance group recreate the affected VMs with the expected boot time?
- **Cluster-level resilience \(GKE\):** If the labeled instances are GKE nodes, does the cluster drain pods and reschedule them on healthy nodes inside the SLA?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **Label exists on at least one VM:** `INSTANCE_LABEL` \(formatted `key:value`\) matches at least one VM in `ZONES`/`GCP_PROJECT_ID`.
- **VMs in**`RUNNING`**state:** The fault skips VMs that are already `TERMINATED` or `STOPPING`.
- **GCP credentials available:** A service account key in a Harness file secret, or Workload Identity on GKE. Go to [GCP fault authentication](../../../../resilience-testing/chaos-testing/chaos-faults/gcp/authentication.md) to set one up.
- **IAM permissions granted:** The service account includes the permissions listed below.

### PermissionsDirect link to heading(permissions)

The Google service account used by the chaos pod needs the following IAM permissions on the target project.

Granting `roles/compute.instanceAdmin.v1` is the simplest setup.

Go to [GCP fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/gcp/permissions.md) for the combined permissions that cover every GCP fault.

### AuthenticationDirect link to heading(authentication)

The fault authenticates with a service account key file secret in `GCP_AUTHENTICATION_SECRET` or with Workload Identity on GKE. Go to [GCP fault authentication](../../../../resilience-testing/chaos-testing/chaos-faults/gcp/authentication.md) to set one up.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add GCP VM instance stop by label to an experiment in Chaos Studio.

**Required**

Tunable

Description

Default

`GCP_PROJECT_ID`

ID of the GCP project that contains the VM instances.

`ZONES`

Comma-separated list of zones to scan for the label.

`INSTANCE_LABEL`

Label that selects the target VMs \(format `key:value`, for example `env:staging`\).

**Chaos**

`TOTAL_CHAOS_DURATION`

Total duration of the fault in seconds. The VMs stay stopped for this period.

`30`

`CHAOS_INTERVAL`

Delay in seconds between successive iterations when running for more than one cycle.

`MANAGED_INSTANCE_GROUP`

When `enable`, the fault does not start the instances after the chaos; the MIG auto-healer recreates them.

`disable`

`INSTANCE_AFFECTED_PERCENTAGE`

Percentage of label-matching VMs to stop \(0-100\). `0` defaults to all matches.

`0`

`SEQUENCE`

Order in which selected instances are stopped: `parallel` or `serial`.

`parallel`

**Authentication**

`GCP_AUTHENTICATION_SECRET`

Identifier of the **File Secret in Harness Secret Manager** that contains the GCP service account JSON key. Not required when using Workload Identity.

`""`

The fault also supports the [common tunables](../../../../resilience-testing/chaos-testing/chaos-faults/common-tunables.md) shared by every fault.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The fault lists Compute Engine VMs across `ZONES` \(in `GCP_PROJECT_ID`\) that match `INSTANCE_LABEL`, picks `INSTANCE_AFFECTED_PERCENTAGE` of them, calls `instances.stop` on each, waits for `TOTAL_CHAOS_DURATION`, then calls `instances.start` \(unless `MANAGED_INSTANCE_GROUP=enable`\).
- A subset of label-matching VMs transition `RUNNING` → `STOPPING` → `TERMINATED` for the duration.
- For GKE worker nodes: pods on the affected nodes go to `NotReady`/`Unknown`, then the scheduler reschedules them.
- For VMs behind load balancers: health checks fail on the affected backends; traffic shifts to healthy ones.
- When `MANAGED_INSTANCE_GROUP=enable`, the MIG auto-healer launches replacement VMs with new instance IDs.
- After the duration ends \(and `MANAGED_INSTANCE_GROUP=disable`\), the affected VMs transition back to `RUNNING`.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Instance count by label:** Use a [command probe](../../../../resilience-testing/chaos-testing/probes/command-probe.md) running `gcloud compute instances list --filter='labels.<key>=<value> AND status=RUNNING' --format='value(name)' | wc -l` and assert the count dropped.
- **Application availability:** Use an [HTTP probe](../../../../resilience-testing/chaos-testing/probes/http-probe.md) on the user-visible endpoint.
- **MIG health:** Use a command probe running `gcloud compute instance-groups managed describe <mig>` to confirm the auto-healer recreated the VMs.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the fault takes effect and then clears:
1. List affected VMs.
You should see `TERMINATED` rows during the chaos window and `RUNNING` rows afterwards.
2. Inspect Cloud Monitoring. Use the Cloud Console to confirm `compute.googleapis.com/instance/uptime` dropped on the affected instances.
3. Inspect audit logs.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The chaos pod calls `instances.start` on every targeted VM \(unless `MANAGED_INSTANCE_GROUP=enable`\).
- **Abort the experiment early:** Stopping the experiment from Chaos Studio also calls `instances.start`.
- **Manual recovery:** Run `gcloud compute instances start <vm-name> --zone=<zone>` for each VM that stayed stopped.
- **Workload recovery:** Boot time depends on the machine image and startup scripts; GKE node `Ready` transitions usually complete within 2-3 minutes.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Same-project targeting:** A single experiment targets one `GCP_PROJECT_ID`.
- **Label scoped to listed zones:** VMs in zones not listed in `ZONES` are not considered even if the label matches.
- **Percentage rounding:** `INSTANCE_AFFECTED_PERCENTAGE` rounds down; at least one VM is always selected if the label matches anything.
- **Spot/preemptible behavior:** GCP may not start preempted Spot VMs back automatically.
- **MIG mode skips restart:** When `MANAGED_INSTANCE_GROUP=enable`, recovery is fully driven by the MIG auto-healer.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

GCP VM instance stop by label fails with no matching instances

Confirm `INSTANCE_LABEL` is formatted `key:value` and the zones in `ZONES` contain VMs with that label. List them with `gcloud compute instances list --filter='labels.<key>=<value>' --format='table(name,zone)'`.

GCP VM instance stop by label fails with PermissionDenied

The service account used by the chaos pod is missing `compute.instances.list`, `compute.instances.stop`, or `compute.instances.start`. Grant `roles/compute.instanceAdmin.v1` on the target project. Go to [GCP fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/gcp/permissions.md) for the permissions each fault needs.

VMs stayed STOPPED after the experiment ended

If `MANAGED_INSTANCE_GROUP=disable`, run `gcloud compute instances start <vm-name> --zone=<zone>` for each VM still in `TERMINATED` state. If `MANAGED_INSTANCE_GROUP=enable`, check the MIG auto-healer status.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [GCP VM instance stop](../../../../resilience-testing/chaos-testing/chaos-faults/gcp/gcp-vm-instance-stop.md): Stop named VMs instead of label-selected ones.
- [GCP VM disk loss by label](../../../../resilience-testing/chaos-testing/chaos-faults/gcp/gcp-vm-disk-loss-by-label.md): Detach disks selected by label.

| [Previous GCP VM Instance Stop](../../../../resilience-testing/chaos-testing/chaos-faults/gcp/gcp-vm-instance-stop.md) | [Next VMware](../../../../resilience-testing/chaos-testing/chaos-faults/vmware.md) |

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
gcloud compute instances list \

 --filter="labels.<key>=<value>" \

 --format="table(name,zone,status)"
```
```bash
gcloud logging read 'resource.type=gce_instance AND protoPayload.methodName=v1.compute.instances.stop' --limit=20
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

GCP VM instance stop by label resolves a set of Compute Engine VM instances matching `INSTANCE_LABEL` in the zones listed in `ZONES` \(project `GCP_PROJECT_ID`\), selects `INSTANCE_AFFECTED_PERCENTAGE` of them, stops them for `TOTAL_CHAOS_DURATION` seconds, then starts them again. When `MANAGED_INSTANCE_GROUP=enable`, the fault does not start the stopped instances; it relies on the managed instance group \(MIG\) auto-healer to recreate them.

Use GCP VM instance stop by label to test how a workload behaves when a labeled subset of VMs disappears: whether managed instance groups recreate them, whether load balancers fail traffic over, whether GKE drains and reschedules pods, and whether monitoring detects the outage within the alerting SLA.

Property

Value

**Fault ID**

`gcp-vm-instance-stop-by-label`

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