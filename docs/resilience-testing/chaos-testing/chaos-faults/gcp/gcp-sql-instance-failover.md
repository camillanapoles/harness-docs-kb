---
title: "gcp-sql-instance-failover"
path: /resilience-testing/chaos-testing/chaos-faults/gcp/gcp-sql-instance-failover.md
depth: 4
in_degree: 3
out_degree: 9
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Reconnect handling:** When the primary fails over, do application connection pools reconnect cleanly inside the SLA?
- **Transaction safety:** Do in-flight transactions surface clean rollback errors rather than data corruption?
- **Read/write split correctness:** If the application uses a proxy or read replicas, does it pause writes and resume cleanly when the new primary is healthy?
- **Failover budget:** Does the actual failover time \(typically 30-90s for Cloud SQL HA\) fit your application's SLO?
- **Monitoring fidelity:** Do alerts on Cloud SQL `replica/replica_lag`, `database/up`, and application connection errors fire within the alerting SLA?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **HA Cloud SQL instance:** `SQL_INSTANCE_NAME` is a Cloud SQL instance configured for high availability \(a standby exists in another zone\). Non-HA instances are not eligible for failover.
- **Instance is**`RUNNABLE`**:** A failover cannot start on an instance that is `MAINTENANCE`, `STOPPED`, or `FAILED`.
- **GCP credentials available:** A service account key in a Harness file secret, or Workload Identity on GKE. Go to [GCP fault authentication](../../../../resilience-testing/chaos-testing/chaos-faults/gcp/authentication.md) to set one up.
- **IAM permissions granted:** The service account includes the permissions listed below.

### PermissionsDirect link to heading(permissions)

The Google service account used by the chaos pod needs the following IAM permissions on the target project.

Granting the predefined role `roles/cloudsql.admin` covers these.

Go to [GCP fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/gcp/permissions.md) for the combined permissions that cover every GCP fault.

### AuthenticationDirect link to heading(authentication)

The fault authenticates with a service account key file secret in `GCP_AUTHENTICATION_SECRET` or with Workload Identity on GKE. Go to [GCP fault authentication](../../../../resilience-testing/chaos-testing/chaos-faults/gcp/authentication.md) to set one up.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add GCP SQL instance failover to an experiment in Chaos Studio.

**Required**

Tunable

Description

Default

`SQL_INSTANCE_NAME`

Name of the Cloud SQL instance to failover.

`GCP_PROJECT_ID`

ID of the GCP project that contains the Cloud SQL instance.

**Authentication**

`GCP_AUTHENTICATION_SECRET`

Identifier of the **File Secret in Harness Secret Manager** that contains the GCP service account JSON key. Not required when using Workload Identity.

`""`

The fault also supports the [common tunables](../../../../resilience-testing/chaos-testing/chaos-faults/common-tunables.md) shared by every fault.

**Failover is a single API call**

The fault does not take a `TOTAL_CHAOS_DURATION`. The fault triggers the failover and reports completion when the Cloud SQL operation finishes. The actual outage duration depends on Cloud SQL's failover time \(typically 30-90s\).
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The fault calls the Cloud SQL `instances.failover` API on `SQL_INSTANCE_NAME` in `GCP_PROJECT_ID`, waits for the failover operation to reach the `DONE` state, and exits.
- The primary Cloud SQL node enters a brief unavailable window \(typically 30-90 seconds for HA failover\).
- Application connections to the old primary are reset; new connections to the instance hostname route to the new primary once DNS/proxy updates.
- Transactions in flight at the time of failover are rolled back.
- Cloud SQL metrics show a brief drop in `database/up` and `database/network/connections` on the failing primary.
- After the failover completes, the standby becomes the new primary; the old primary becomes the new standby.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Database availability:** Use a [Prometheus probe](../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on `cloudsql_database_up` and assert the gap is inside the SLA.
- **Application connection errors:** Use a Prometheus probe on the application's connection-error counter.
- **End-to-end availability:** Use an [HTTP probe](../../../../resilience-testing/chaos-testing/probes/http-probe.md) on a user-visible endpoint backed by the database.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the fault takes effect and then clears:
1. Inspect the failover operation.
The most recent operation should be `FAILOVER` with status `DONE`.
2. Inspect Cloud SQL instance state.
The instance should be `RUNNABLE` with `REGIONAL` availability after the failover.
3. Inspect Cloud Monitoring. Use the Cloud Console to confirm `cloudsql.googleapis.com/database/up` briefly dropped during the failover window.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

**The fault is not reverted**

The standby stays primary after the failover. To return the primary to its original zone, run another failover.

Observe the following cases after the fault ends:
- **End of duration:** Cloud SQL marks the failover operation `DONE` once the new primary is serving.
- **Automatic:** Cloud SQL completes the failover automatically; no manual cleanup is required.
- **Application recovery:** Reconnect time depends on the application's connection-pool retry/backoff policy.
- **Re-balance:** Cloud SQL alternates which zone is primary on each failover, so a second failover returns the original primary to the primary role.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **HA only:** Non-HA Cloud SQL instances are not supported.
- **One instance per run:** Each fault run targets one `SQL_INSTANCE_NAME`.
- **No duration tunable:** The fault is event-based; the outage duration is driven by Cloud SQL, not by `TOTAL_CHAOS_DURATION`.
- **Concurrent failovers blocked:** Cloud SQL queues subsequent failover requests; spacing them by at least 5 minutes is recommended.
- **Cross-region replicas:** Cross-region read replicas continue to operate independently and replicate from the new primary.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

GCP SQL instance failover fails with FAILED\_PRECONDITION

The Cloud SQL instance must be configured for high availability \(`availabilityType=REGIONAL`\) and in state `RUNNABLE`. Verify with `gcloud sql instances describe <SQL_INSTANCE_NAME> --format='value(state,settings.availabilityType)'`.

GCP SQL instance failover fails with PermissionDenied

The service account used by the chaos pod is missing `cloudsql.instances.failover`. Grant `roles/cloudsql.admin` on the target project. Go to [GCP fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/gcp/permissions.md) for the permissions each fault needs.

Application connections did not recover after the failover

Most connection pools need a sane reconnect/backoff policy. Verify the pool: `tcpKeepalive`, `validateOnReturn`, and `maxLifetime` should all be set. For JDBC/Postgres, ensure `tcpKeepAlive=true` and the driver's reconnect logic is enabled.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [GCP VM instance stop](../../../../resilience-testing/chaos-testing/chaos-faults/gcp/gcp-vm-instance-stop.md): Stop the VM hosting the application instead of the database.
- [GCP VM disk loss](../../../../resilience-testing/chaos-testing/chaos-faults/gcp/gcp-vm-disk-loss.md): Detach disks instead of failing over a managed database.

| [Previous GCP Fault Permissions](../../../../resilience-testing/chaos-testing/chaos-faults/gcp/permissions.md) | [Next GCP VM Disk Loss](../../../../resilience-testing/chaos-testing/chaos-faults/gcp/gcp-vm-disk-loss.md) |

Last updated 12 days ago

Was this helpful?
```
{
 "permissions": [
  "cloudsql.instances.get",
  "cloudsql.instances.failover",
  "cloudsql.instances.list"
 ]
}
```
```bash
gcloud sql operations list \

 --instance=<SQL_INSTANCE_NAME> \

 --filter="operationType=FAILOVER" \

 --limit=5
```
```bash
gcloud sql instances describe <SQL_INSTANCE_NAME> \

 --format="value(state,settings.availabilityType)"
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

GCP SQL instance failover triggers a failover on a managed Cloud SQL instance \(`SQL_INSTANCE_NAME` in project `GCP_PROJECT_ID`\). The fault calls the Cloud SQL `failover` API, which promotes the high-availability standby node to primary; the original primary becomes the new standby once the failover completes.

Use GCP SQL instance failover to test how an application behaves when a Cloud SQL primary becomes unavailable and traffic shifts to the standby: whether application connection handling reconnects cleanly, whether transactions in flight surface clean errors, whether read/write split logic copes with the brief outage, and whether monitoring detects the failover within the alerting SLA.

Property

Value

**Fault ID**

`gcp-sql-instance-failover`

**Target**

Cloud SQL instances with high availability

**Failure type**

State

**Chaos infrastructure**

Kubernetes

**Supported environments**

All except Cloud SQL instances without high availability

**Reversible**

No. The standby stays primary after the failover. To return the primary to its original zone, run another failover.