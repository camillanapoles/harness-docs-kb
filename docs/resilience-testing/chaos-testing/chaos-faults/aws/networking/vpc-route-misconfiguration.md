---
title: "vpc-route-misconfiguration"
path: /resilience-testing/chaos-testing/chaos-faults/aws/networking/vpc-route-misconfiguration.md
depth: 5
in_degree: 4
out_degree: 11
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Misconfigured route changes:** Detect blast radius of a future change to a VPC route table before it is rolled out.
- **Connectivity loss to TGW / NATGW / peer:** When the route to a critical CIDR disappears, do workloads fail fast with a clear error?
- **Monitoring fidelity:** Do CloudWatch alarms on NAT bytes, TGW packet drops, or application-level errors fire within the SLA?
- **Retry storms:** Do retries amplify failure when egress is broken?
- **Recovery:** When the route is reinstalled, do existing connections recover automatically?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **Target VPC and routes:** `VPC_ID` exists in `REGION`, and at least one route table in the VPC currently contains every CIDR in `TARGET_ROUTE_CIDRS`.
- **Scope control:** Use `TARGET_ROUTE_TABLE_IDS` or `TARGET_ROUTE_TABLE_TAG` to limit which route tables are affected. Without those filters, every non-default route table that contains the CIDR is modified, scaled by `ROUTE_TABLE_AFFECTED_PERCENTAGE`.

**Wide blast radius**

Removing a route used by many subnets affects every workload in those subnets. Always scope with `TARGET_ROUTE_TABLE_IDS` or `TARGET_ROUTE_TABLE_TAG` in shared accounts.

### PermissionsDirect link to heading(permissions)

The IAM principal the fault authenticates as needs the following AWS actions.

Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the combined permissions that cover every AWS fault.

### AuthenticationDirect link to heading(authentication)

The fault authenticates with a Harness file secret in `AWS_AUTHENTICATION_SECRET`, an IAM role for the chaos service account \(IRSA\), or a role in `ASSUME_ROLE_ARN`. Go to [AWS fault authentication](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/authentication.md) to set one up.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add VPC route misconfiguration to an experiment in Chaos Studio.

**Required**

Tunable

Description

Default

`VPC_ID`

ID of the target VPC.

`REGION`

AWS region where the VPC is deployed.

`TARGET_ROUTE_CIDRS`

Comma-separated list of destination CIDRs to remove from the route tables \(for example `10.20.0.0/16,0.0.0.0/0`\). Local routes are skipped automatically.

**Scope filters**

`TARGET_ROUTE_TABLE_IDS`

Comma-separated list of route table IDs to target. Leave empty to consider every route table in the VPC.

`""`

`TARGET_ROUTE_TABLE_TAG`

Tag \(`key=value`\) to filter target route tables.

`""`

`ROUTE_TABLE_AFFECTED_PERCENTAGE`

Percentage of matching route tables to affect.

`100`

**Chaos**

`TOTAL_CHAOS_DURATION`

Duration of the fault in seconds.

`60`

`CHAOS_INTERVAL`

Delay in seconds between successive iterations when running for more than one cycle.

`SEQUENCE`

Order in which multiple route tables are processed: `parallel` or `serial`.

`parallel`

**Authentication**

`ASSUME_ROLE_ARN`

ARN of an IAM role to assume on top of the base credentials. Leave empty to use the base credentials directly.

`""`

`AWS_AUTHENTICATION_SECRET`

Identifier of the **File Secret in Harness Secret Manager** that contains the AWS credentials file. Not required when using IRSA.

`""`

The fault also supports the [common tunables](../../../../../resilience-testing/chaos-testing/chaos-faults/common-tunables.md) shared by every fault.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The fault discovers route tables in `VPC_ID` that match the scope filters and contain any CIDR in `TARGET_ROUTE_CIDRS`, captures the existing route entries, deletes them, waits for `TOTAL_CHAOS_DURATION` seconds, then recreates the original routes with their original targets.
- Workloads in subnets associated with the affected route tables can no longer reach destinations covered by the deleted CIDRs.
- Outbound calls to the affected CIDRs hang or fail \(no route to host\).
- NAT Gateway / Transit Gateway metrics for the affected destinations drop to zero; per-target health on dependent load balancers may degrade.
- Application-level error metrics rise for code paths that depend on the unreachable destinations.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **End-to-end availability:** Use an [HTTP probe](../../../../../resilience-testing/chaos-testing/probes/http-probe.md) on the user-visible endpoint and assert it stays inside the SLO.
- **NAT/TGW bytes:** Use a [Prometheus probe](../../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on `aws_natgateway_bytes_out_to_destination` or TGW packet drop metrics for the affected CIDR.
- **Application errors:** Use a Prometheus probe on your application-level error counter.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the route is removed and then restored:
1. Inspect the route table.
During the chaos window the CIDRs in `TARGET_ROUTE_CIDRS` should be missing; after recovery they should reappear with the original target.
2. Test connectivity from an instance in a subnet associated with the route table.
The request should fail \(timeout\) during the chaos window and succeed afterwards.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The chaos pod recreates every deleted route with its original target.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio also triggers the restore call.
- **Manual recovery:** If the fault exits before restore, use `aws ec2 create-route --route-table-id <rtb-id> --destination-cidr-block <cidr> --transit-gateway-id <tgw>` \(or the appropriate `--nat-gateway-id`, `--vpc-peering-connection-id`, `--gateway-id`, `--network-interface-id`, `--instance-id`\) using the original target recorded in the chaos pod logs.
- **Workload recovery:** TCP connections that were already established may break and need to be re-established by the application.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Local routes excluded:** The local CIDR \(the VPC CIDR itself\) is never removed; pass any non-local CIDR.
- **Single VPC per experiment:** Each run targets one `VPC_ID`. Chain experiments for multi-VPC scenarios.
- **No multi-region:** A single experiment targets one region \(the value of `REGION`\).
- **Route replacement edge cases:** If the route table was modified by another process during the chaos window, the restore reverts those external changes.
- **Cross-account targeting:** Use `ASSUME_ROLE_ARN` to target a VPC in a different account.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

VPC route misconfiguration fails with AccessDeniedException

The credentials supplied to the chaos pod do not have the required EC2 routing permissions. Confirm the IAM policy attached to the user, role, or IRSA service account includes `ec2:DescribeRouteTables`, `ec2:CreateRoute`, `ec2:DeleteRoute`, and `ec2:ReplaceRoute`. Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the actions each fault needs.

No matching routes were found

The fault aborts when no route table in the VPC contains any CIDR in `TARGET_ROUTE_CIDRS`. List the route tables with `aws ec2 describe-route-tables --filters Name=vpc-id,Values=<vpc-id>` and confirm the CIDR exists; adjust scope filters \(`TARGET_ROUTE_TABLE_IDS`, `TARGET_ROUTE_TABLE_TAG`, `ROUTE_TABLE_AFFECTED_PERCENTAGE`\) accordingly.

Workload still has connectivity after the route is removed

Traffic may flow over a different path: a more specific route, a different VPC, a Transit Gateway, AWS PrivateLink, or a VPN. Use the AWS reachability analyzer or `aws ec2 describe-route-tables` to see which route table actually serves the source subnet, and run the fault with the correct `TARGET_ROUTE_TABLE_IDS`.

Routes not restored after the chaos window

If the restore call failed, run `aws ec2 create-route --route-table-id <rtb-id> --destination-cidr-block <cidr> --<target-type> <target-id>` with the original target recorded in the chaos pod logs. Inspect the temporary ACL/route entries created by the fault and clean them up if necessary.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [AZ blackhole](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/networking/az-blackhole.md): Blackhole an entire Availability Zone instead of specific CIDRs.
- [Resource access restrict](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/networking/resource-access-restrict.md): Restrict network access at the security group level.
- [EC2 stop by tag](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-stop-by-tag.md): Take down EC2 instances instead of removing routes.

| [Previous Resource Access Restrict](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/networking/resource-access-restrict.md) | [Next SSM](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ssm.md) |

Last updated 12 days ago

Was this helpful?
```
{
 "Version": "2012-10-17",
 "Statement": [
  {
   "Effect": "Allow",
   "Action": [
    "ec2:DescribeVpcs",
    "ec2:DescribeRouteTables",
    "ec2:CreateRoute",
    "ec2:DeleteRoute",
    "ec2:ReplaceRoute",
    "ec2:CreateTags"
   ],
   "Resource": "*"
  }
 ]
}
```
```bash
aws ec2 describe-route-tables \

 --region <region> \

 --route-table-ids <rtb-id> \

 --query "RouteTables[0].Routes"
```
```bash
ssh ec2-user@<instance> "curl -m 5 -s -o /dev/null -w '%{http_code}' https://<destination-in-cidr>"
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

VPC route misconfiguration removes one or more CIDR routes \(listed in `TARGET_ROUTE_CIDRS`\) from the route tables associated with the target VPC \(`VPC_ID` in `REGION`\), optionally restricted to the route table IDs in `TARGET_ROUTE_TABLE_IDS` or tagged with `TARGET_ROUTE_TABLE_TAG`, for `TOTAL_CHAOS_DURATION` seconds. Local routes are always left untouched. After the chaos window the original routes are reinstalled.

Use VPC route misconfiguration to test how a workload behaves when egress to a specific CIDR \(a Transit Gateway, NAT Gateway, VPC peer, internet gateway, or internal service network\) disappears: whether the workload fails fast with a clear error, whether retries amplify load, whether monitoring detects the routing change, and whether downstream consumers degrade gracefully under a partial network partition.

Property

Value

**Fault ID**

`vpc-route-misconfiguration`

**Target**

VPC route tables

**Failure type**

Network

**Chaos infrastructure**

Kubernetes

**Supported environments**

All except AWS Outposts, AWS Wavelength, and Local Zones

**Reversible**

Yes. The fault recreates the deleted routes when it ends.