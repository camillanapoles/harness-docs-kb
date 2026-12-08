---
title: "rds-instance-delete"
path: /resilience-testing/chaos-testing/chaos-faults/aws/rds/rds-instance-delete.md
depth: 5
in_degree: 2
out_degree: 11
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **DR rehearsal:** Validate the runbook for restoring a deleted DB instance from snapshot: can your team complete it within the documented RTO?
- **Replica promotion:** When the primary disappears, does the read replica promote cleanly?
- **Application error handling:** When the database is gone, does the application surface a clean error, fall back to a degraded read path, or crash?
- **Detection coverage:** Does monitoring detect the deletion within the expected window, and does the alert text point at the right runbook?
- **Disaster-recovery automation:** Does any automated recovery \(Lambda triggered by `DBInstanceDeleted` events\) work as designed?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **Target identified:** Either `RDS_INSTANCE_IDENTIFIER` \(single instance\) or `CLUSTER_NAME` \(every instance in the cluster\) is set.
- **DB instance is in available state:** The instance is `available` when the fault starts.
- **Deletion is allowed:** The DB instance does not have `deletion-protection-enabled` \(the fault cannot delete a protected instance\).
- **Recovery plan in place:** You have a tested snapshot-restore procedure or replica promotion procedure for the target instance.

### PermissionsDirect link to heading(permissions)
- `rds:DeleteDBInstance` drives the fault.
- `rds:DescribeDBInstances` confirms the target before the delete and tracks state transitions.
- `rds:DescribeDBClusters` resolves `CLUSTER_NAME` to a list of member instances.

Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the combined permissions that cover every AWS fault.

### AuthenticationDirect link to heading(authentication)

The fault authenticates with a Harness file secret in `AWS_AUTHENTICATION_SECRET`, an IAM role for the chaos service account \(IRSA\), or a role in `ASSUME_ROLE_ARN`. Go to [AWS fault authentication](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/authentication.md) to set one up.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

**Required**

Tunable

Description

Default

`REGION`

AWS region that hosts the target RDS instance or cluster \(for example `us-east-1`\).

`RDS_INSTANCE_IDENTIFIER` *or* `CLUSTER_NAME`

One of these must be set. `RDS_INSTANCE_IDENTIFIER` targets a specific DB instance; `CLUSTER_NAME` targets every instance in an Aurora cluster.

`""`

**Chaos**

`INSTANCE_AFFECTED_PERC`

Percentage of cluster member instances to delete \(only with `CLUSTER_NAME`\). `0` targets one instance.

`0`

`TOTAL_CHAOS_DURATION`

Duration of the fault in seconds. The chaos pod waits this long for the deletion to complete.

`30`

`CHAOS_INTERVAL`

Time interval between successive delete iterations \(in seconds\).

`DEFAULT_HEALTH_CHECK`

When `true`, the fault performs default health checks after the delete.

`false`

`SEQUENCE`

Order in which multiple instances are deleted: `parallel` or `serial`.

`parallel`

**Authentication**

`ASSUME_ROLE_ARN`

ARN of an IAM role to assume on top of the base credentials.

`""`

`AWS_AUTHENTICATION_SECRET`

Identifier of the **File Secret in Harness Secret Manager** that contains the AWS credentials file. Not required when using IRSA.

`""`

**No automatic restore**

The fault does not restore the deleted instance. Recovery is your team's responsibility \(restore from snapshot, promote replica, run DR runbook\). Verify your recovery procedure works end to end before running the fault.

The fault also supports the [common tunables](../../../../../resilience-testing/chaos-testing/chaos-faults/common-tunables.md) shared by every fault.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The fault calls `DeleteDBInstance` against `RDS_INSTANCE_IDENTIFIER` \(or every instance in `CLUSTER_NAME` filtered to `INSTANCE_AFFECTED_PERC`\), then polls `DescribeDBInstances` until the target reports `deleted` \(or disappears\) or `TOTAL_CHAOS_DURATION` is reached.
- The target DB instance transitions through `deleting` to gone within minutes.
- All active connections to the instance are dropped; the endpoint stops resolving.
- Applications see "connection refused", "host not found", or engine-specific errors on their next query.
- Read replicas of the deleted instance are promoted to standalone or also deleted, depending on cluster topology and AWS defaults.
- A final snapshot is taken if your DB instance is configured to do so \(default behaviour for non-cluster RDS deletes\).

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **DB instance state:** Use a [command probe](../../../../../resilience-testing/chaos-testing/probes/command-probe.md) running `aws rds describe-db-instances --db-instance-identifier <id>` and assert on `deleting` then deletion of the record entirely.
- **Application error rate:** Use an [HTTP probe](../../../../../resilience-testing/chaos-testing/probes/http-probe.md) against an endpoint that uses the database to detect downtime.
- **CloudWatch alerts:** Use a [Prometheus probe](../../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on your CloudWatch DB alarms to confirm they fire within the expected window.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running:
1. Watch the DB instance state.
The status should be `deleting`, then the describe call should return `DBInstanceNotFound`.
2. Confirm final snapshot was created \(if your instance is configured to do so\).
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

Recovery is not automatic. Choose one of:
- **Restore from final snapshot:** `aws rds restore-db-instance-from-db-snapshot --db-instance-identifier <new-id> --db-snapshot-identifier <snapshot-id>`. The restored instance has a new endpoint; update application config \(or DNS CNAME\) to point at it.
- **Restore from latest automated backup:** `aws rds restore-db-instance-to-point-in-time` using the most recent restorable time.
- **Promote a read replica:** `aws rds promote-read-replica --db-instance-identifier <replica-id>` if a replica was running.
- **Aurora cluster recovery:** For Aurora clusters, the cluster survives instance deletion as long as at least one member remains; replace deleted instances with `create-db-instance` referencing the cluster.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Deletion is irreversible:** Once `DeleteDBInstance` succeeds, the instance is gone. The fault provides no rollback.
- **Deletion protection blocks the fault:** Instances with `deletion-protection-enabled` reject the delete call. Disable it before the fault \(and re-enable after\).
- **Snapshot timing:** Final snapshot creation extends the deletion window; very large instances may take 30\+ minutes to fully delete.
- **No payload control:** The fault deletes the instance; it does not corrupt data, simulate disk failure, or simulate partial outages. Use `rds-instance-reboot` for less destructive failures.
- **Endpoint reuse:** A new restored instance has a different endpoint unless you use Aurora's cluster endpoint or a CNAME you control.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

RDS instance delete fails with InvalidDBInstanceState

The DB instance is not in the `available` state \(it may be `modifying`, `rebooting`, or already `deleting`\). Confirm with `aws rds describe-db-instances --db-instance-identifier <db-instance-id> --query "DBInstances[0].DBInstanceStatus"` and wait for the instance to reach `available` before re-running.

RDS instance delete fails with InvalidParameterCombination about deletion protection

The target instance has `deletion-protection-enabled` set to `true`. AWS does not allow `DeleteDBInstance` on protected instances. Disable deletion protection before the experiment with `aws rds modify-db-instance --db-instance-identifier <db-instance-id> --no-deletion-protection --apply-immediately`, run the fault, then re-enable protection after recovery.

RDS instance delete succeeded but I cannot find a final snapshot to restore from

The instance was deleted with `skip-final-snapshot`, or no snapshot was configured. Check your DB instance's deletion behavior with `aws rds describe-db-instances` before the experiment. For future runs, ensure final snapshots are enabled. If automated backups exist within the retention window, restore via point-in-time recovery instead.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [RDS instance reboot](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/rds/rds-instance-reboot.md): Reboot the instance instead of deleting it.
- [EC2 stop by ID](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-stop-by-id.md): Stop a self-managed database EC2 instance instead of an RDS instance.

| [Previous RDS](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/rds.md) | [Next RDS Instance Reboot](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/rds/rds-instance-reboot.md) |

Last updated 12 days ago

Was this helpful?
```
{
 "Version": "2012-10-17",
 "Statement": [
  {
   "Effect": "Allow",
   "Action": [
    "rds:DeleteDBInstance",
    "rds:DescribeDBInstances",
    "rds:DescribeDBClusters"
   ],
   "Resource": "*"
  }
 ]
}
```
```bash
aws rds describe-db-instances \

 --region <region> \

 --db-instance-identifier <id> \

 --query "DBInstances[0].[DBInstanceStatus]"
```
```bash
aws rds describe-db-snapshots \

 --snapshot-type manual
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

RDS instance delete deletes a target RDS DB instance. The fault calls AWS RDS APIs directly; no agent on the instance is required.

Use RDS instance delete to test how applications behave when a database disappears permanently: do they surface a clean error, do they fall back to a cached read path, does the runbook for "primary deleted" actually work end to end, does the disaster-recovery procedure restore service in the expected time?

**Destructive fault**

The fault permanently deletes the target DB instance. Data on the instance is removed \(subject to your snapshot configuration on the DB instance\). Restoration must come from a snapshot or your DR procedure. Run the fault only in non-production or in production drills where the recovery procedure is well rehearsed and audited.

Property

Value

**Fault ID**

`rds-instance-delete`

**Target**

RDS DB instances

**Failure type**

State

**Chaos infrastructure**

Kubernetes

**Supported environments**

All except DB instances with deletion protection enabled and Custom engines / on-cluster databases

**Reversible**

No. The fault deletes the DB instance and does not recreate it; restore it from a snapshot or add a new instance to the cluster.