---
title: "rds-instance-reboot"
path: /resilience-testing/chaos-testing/chaos-faults/aws/rds/rds-instance-reboot.md
depth: 5
in_degree: 3
out_degree: 11
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Connection-pool resilience:** When the DB instance reboots, does the application's connection pool reconnect cleanly, or does it serve stale connections that hang on first use?
- **Multi-AZ failover \(with**`FAILOVER=true`**\):** Does the standby promote within the expected window, and does the application's connection string resolve to the new endpoint?
- **Read-replica behaviour:** Do read replicas keep serving reads through the reboot, or do they fall behind on replication?
- **Write-path timeout:** When writes are blocked during reboot, does the application queue them, retry them, or fail them cleanly?
- **Observability:** Does monitoring fire one cohesive alert for the database reboot, or does it cascade into a noise storm?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **Target identified:** Either `RDS_INSTANCE_IDENTIFIER` \(single instance\) or `CLUSTER_NAME` \(every instance in the cluster\) is set.
- **DB instance is available:** The instance is in `available` state when the fault starts.

### PermissionsDirect link to heading(permissions)
- `rds:RebootDBInstance` drives the fault.
- `rds:DescribeDBInstances` confirms the target reaches `available` again after the reboot.
- `rds:DescribeDBClusters` resolves `CLUSTER_NAME` to a list of member instances when targeting an Aurora cluster.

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

`FAILOVER`

When `true` and the target is Multi-AZ, the reboot forces a failover to the standby. Ignored on single-AZ instances.

`false`

`INSTANCE_AFFECTED_PERC`

Percentage of cluster member instances to reboot \(only with `CLUSTER_NAME`\).

`100`

`TOTAL_CHAOS_DURATION`

Duration of the fault in seconds. The chaos pod waits this long for the instance\(s\) to reach `available` again.

`30`

`CHAOS_INTERVAL`

Time interval between successive reboot iterations \(in seconds\).

`DEFAULT_HEALTH_CHECK`

When `true`, the fault performs default health checks against the instance\(s\) after the reboot.

`SEQUENCE`

Order in which multiple instances are rebooted: `parallel` or `serial`.

`parallel`

**Authentication**

`ASSUME_ROLE_ARN`

ARN of an IAM role to assume on top of the base credentials.

`""`

`AWS_AUTHENTICATION_SECRET`

Identifier of the **File Secret in Harness Secret Manager** that contains the AWS credentials file. Not required when using IRSA.

`""`

**Use failover deliberately**

`FAILOVER=true` exercises the Multi-AZ failover path including DNS cutover. `FAILOVER=false` reboots in place and is faster but exercises a different recovery path. Run both to validate full coverage.

The fault also supports the [common tunables](../../../../../resilience-testing/chaos-testing/chaos-faults/common-tunables.md) shared by every fault.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The fault calls `RebootDBInstance` against `RDS_INSTANCE_IDENTIFIER` \(or every instance in `CLUSTER_NAME` filtered to `INSTANCE_AFFECTED_PERC`\) with `ForceFailover` set to the value of `FAILOVER`, then polls `DescribeDBInstances` until the target reaches `available` again or `TOTAL_CHAOS_DURATION` is reached.
- The target instance transitions through `rebooting` → `available` \(for in-place reboot\) or `rebooting` → `failing-over` → `available` \(for Multi-AZ failover\).
- Active database connections are dropped; applications see "connection reset" or "lost connection" errors.
- For Multi-AZ failover with `FAILOVER=true`, the cluster endpoint DNS is updated to point at the new primary; cached connections need to be refreshed.
- Writes are unavailable during the reboot window \(typically 30 seconds to a few minutes depending on engine and instance size\).
- Reads continue working on read replicas \(if any\), but replicas may briefly fall behind on replication.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **DB instance status:** Use a [command probe](../../../../../resilience-testing/chaos-testing/probes/command-probe.md) running `aws rds describe-db-instances --db-instance-identifier <id>` to track `DBInstanceStatus`.
- **CloudWatch DB metrics:** Use a [Prometheus probe](../../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on `aws_rds_database_connections_average` to confirm connections drop to zero and recover.
- **Application error rate:** Use an [HTTP probe](../../../../../resilience-testing/chaos-testing/probes/http-probe.md) against an endpoint that uses the database to detect downtime and measure recovery time.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running:
1. Check DB instance status.
Status should be `rebooting` \(or `failing-over` with FAILOVER\), then `available`.
2. For Multi-AZ failover, confirm AZ switched.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The chaos pod stops polling once the instance is back to `available`.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio stops polling; AWS still completes any in-flight reboot.
- **Manual recovery:** If the instance is stuck in `rebooting` beyond the normal window, contact AWS Support; you cannot cancel a reboot once it has been issued.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Reboot cannot be cancelled:** Once `RebootDBInstance` is accepted, AWS proceeds. The fault cannot abort it mid-reboot.
- **Multi-AZ failover is only available on Multi-AZ deployments:** `FAILOVER=true` is silently ignored on single-AZ instances.
- **DNS TTL after failover:** The RDS endpoint's DNS TTL determines how quickly clients see the new primary. Long TTLs delay failover.
- **Write availability:** Writes are unavailable for the duration of the reboot; the fault does not provide a write-availability surrogate.
- **Cluster targeting limitations:** When using `CLUSTER_NAME`, `INSTANCE_AFFECTED_PERC` controls how many writer/reader instances reboot, but a cluster only has one writer; targeting the writer always disrupts writes.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

RDS instance reboot fails with InvalidDBInstanceState

The DB instance is not in the `available` state when the fault starts \(it may be `modifying`, `rebooting`, or `creating`\). Confirm with `aws rds describe-db-instances --db-instance-identifier <db-instance-id> --query "DBInstances[0].DBInstanceStatus"` and wait for the instance to reach `available` before re-running.

RDS instance reboot completed but the application did not recover

The most common causes are: the application's connection pool is holding dead connections that need explicit eviction; the application's DNS cache is still pointing at the old endpoint after a Multi-AZ failover; or the application uses long-lived prepared statements that were invalidated by the reboot. Restart the application or trigger a pool reset; verify the application is resolving the current RDS endpoint.

RDS instance reboot with FAILOVER=true did not trigger a failover

The target is not a Multi-AZ deployment; AWS silently ignores `ForceFailover` for single-AZ instances. Confirm with `aws rds describe-db-instances --db-instance-identifier <db-instance-id> --query "DBInstances[0].MultiAZ"`. If the value is `false`, convert the instance to Multi-AZ before re-running with `FAILOVER=true`.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [RDS instance delete](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/rds/rds-instance-delete.md): Delete the DB instance entirely instead of rebooting it.
- [EC2 stop by ID](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-stop-by-id.md): Stop a self-managed database EC2 instance instead of an RDS instance.

| [Previous RDS Instance Delete](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/rds/rds-instance-delete.md) | [Next EBS](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ebs.md) |

Last updated 12 days ago

Was this helpful?
```
{
 "Version": "2012-10-17",
 "Statement": [
  {
   "Effect": "Allow",
   "Action": [
    "rds:RebootDBInstance",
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

 --query "DBInstances[0].[DBInstanceStatus,Endpoint.Address]"
```
--query "DBInstances[0].[AvailabilityZone,SecondaryAvailabilityZone]"
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

RDS instance reboot reboots a target RDS DB instance for a configurable duration. The reboot can be ordinary \(in-place restart\) or failover-triggering \(Multi-AZ promotion of the standby\). The fault calls AWS RDS APIs directly; no agent on the instance is required.

Use RDS instance reboot to test how applications behave when their database restarts: do connection pools reconnect cleanly, do reads succeed on a replica, do writes resume after promotion, does the connection-string DNS resolve to the new endpoint, does monitoring fire the right alert?

Property

Value

**Fault ID**

`rds-instance-reboot`

**Target**

RDS DB instances

**Failure type**

State

**Chaos infrastructure**

Kubernetes

**Supported environments**

All except Custom engines / on-cluster databases

**Reversible**

Yes. The instance returns to the available state after the reboot.