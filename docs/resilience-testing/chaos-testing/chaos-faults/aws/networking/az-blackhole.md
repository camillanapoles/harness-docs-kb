---
title: "az-blackhole"
path: /resilience-testing/chaos-testing/chaos-faults/aws/networking/az-blackhole.md
depth: 5
in_degree: 7
out_degree: 12
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Multi-AZ failover:** When an AZ goes dark, do Application Load Balancers / Network Load Balancers shift traffic to remaining zones cleanly?
- **Stateful service tolerance:** Do RDS Multi-AZ, ElastiCache, OpenSearch, MSK survive a single-AZ blackhole without data loss?
- **Auto Scaling behaviour:** Do Auto Scaling groups detect unhealthy instances in the blackholed zone and launch replacements in healthy zones?
- **Monitoring fidelity:** Do CloudWatch alarms on per-AZ health, target group health, and end-to-end p99 fire within the SLA?
- **Disaster recovery rehearsal:** Validate that DR runbooks and AZ-failover automation work end to end.
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **Target VPC and subnets:** The subnets selected by `VPC_IDS`, `SUBNET_IDS`, or `SUBNET_TAG` exist in `REGION` and span the AZs listed in `AVAILABILITY_ZONES`.
- **Workload deployed across multiple AZs:** To observe a meaningful response, the workload under test should span more than one AZ.
- **Scope control:** Use `VPC_IDS` / `SUBNET_IDS` / `SUBNET_TAG` to limit the blast radius. Without any of those filters, every subnet in the affected AZ is blackholed \(every workload in the account that lives in those subnets is affected\).

**Wide blast radius**

AZ blackhole is one of the highest-impact AWS faults. Run it first in a non-production account or staging VPC, and always scope it with `VPC_IDS`, `SUBNET_IDS`, or `SUBNET_TAG` before running it in production.

### PermissionsDirect link to heading(permissions)

The IAM principal the fault authenticates as needs the following AWS actions.

Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the combined permissions that cover every AWS fault.

### AuthenticationDirect link to heading(authentication)

The fault authenticates with a Harness file secret in `AWS_AUTHENTICATION_SECRET`, an IAM role for the chaos service account \(IRSA\), or a role in `ASSUME_ROLE_ARN`. Go to [AWS fault authentication](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/authentication.md) to set one up.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add AZ blackhole to an experiment in Chaos Studio.

**Required**

Tunable

Description

Default

`AVAILABILITY_ZONES`

Comma-separated list of AZs to blackhole \(for example `us-east-1a,us-east-1b`\).

`REGION`

AWS region containing the AZs.

**Scope filters \(one or more strongly recommended\)**

`VPC_IDS`

Comma-separated list of VPC IDs to limit the scope.

`""`

`SUBNET_IDS`

Comma-separated list of subnet IDs to limit the scope.

`""`

`SUBNET_TAG`

Tag \(`key=value`\) to filter target subnets.

`""`

**Chaos**

`TOTAL_CHAOS_DURATION`

Duration of the fault in seconds.

`60`

`CHAOS_INTERVAL`

Delay in seconds between successive iterations when running for more than one cycle.

`SEQUENCE`

Order in which multiple targets are processed: `parallel` or `serial`.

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

The fault discovers the subnets in `AVAILABILITY_ZONES` that match `VPC_IDS` / `SUBNET_IDS` / `SUBNET_TAG`, captures the current network ACL association for each subnet, swaps them to a deny-all ACL, waits for `TOTAL_CHAOS_DURATION` seconds, then restores the original ACL associations.
- Resources in the targeted subnets can no longer send or receive traffic across the affected boundaries.
- Load balancers mark targets in the affected zone unhealthy and stop routing to them.
- Cross-AZ database replication \(RDS Multi-AZ, ElastiCache, OpenSearch\) may fail over to a healthy zone.
- Per-AZ CloudWatch metrics for ELB, EC2, RDS show degradation in the affected zone while healthy zones absorb traffic.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Per-AZ target health:** Use a [Prometheus probe](../../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on per-AZ ALB target health metrics.
- **End-to-end availability:** Use an [HTTP probe](../../../../../resilience-testing/chaos-testing/probes/http-probe.md) on the user-visible endpoint and assert it stays inside the SLO during failover.
- **Database failover:** Use a [command probe](../../../../../resilience-testing/chaos-testing/probes/command-probe.md) that runs a simple read/write against your DB primary.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the blackhole is active and then restored:
1. Inspect the network ACL association.
During the chaos window, the subnet is associated with a deny-all ACL created by the fault; after recovery it returns to the original ACL.
2. Test connectivity from inside the zone.
The request should fail \(timeout or refused\) during the chaos window and succeed afterwards.
3. Check ELB target health.
Targets in the blackholed zone should be `unhealthy` during the chaos window.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The chaos pod restores the original network ACL associations and deletes the temporary deny-all ACLs it created.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio also triggers the restore call.
- **Manual recovery:** If the fault exits before restore, use `aws ec2 replace-network-acl-association --association-id <id> --network-acl-id <original-id>` on each affected subnet \(recorded in the chaos pod logs\), then delete the temporary deny-all ACLs.
- **Workload recovery:** Load balancers and DNS health checks typically reflect recovery within seconds; in-flight connection failures continue until clients retry.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **NACL-based:** The fault uses network ACLs at the subnet boundary; it does not affect intra-subnet \(host-to-host\) traffic if hosts share a subnet. To block intra-subnet traffic, use a security-group-based fault like [resource access restrict](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/networking/resource-access-restrict.md).
- **NACL quota:** Each VPC has a soft quota of 200 network ACLs. Large blast radii may need a quota increase.
- **Account-wide if unscoped:** Without `VPC_IDS` / `SUBNET_IDS` / `SUBNET_TAG`, every subnet in the affected AZ in the account is blackholed. Always scope before running in shared accounts.
- **No multi-region:** A single experiment targets one region \(the value of `REGION`\).
* * *

## TroubleshootingDirect link to heading(troubleshooting)

AZ blackhole fails with AccessDeniedException

The credentials supplied to the chaos pod do not have the required EC2 networking permissions. Confirm the IAM policy attached to the user, role, or IRSA service account includes `ec2:DescribeSubnets`, `ec2:DescribeNetworkAcls`, `ec2:CreateNetworkAcl`, `ec2:CreateNetworkAclEntry`, `ec2:DeleteNetworkAcl`, `ec2:DeleteNetworkAclEntry`, and `ec2:ReplaceNetworkAclAssociation`. Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the actions each fault needs.

No subnets selected by VPC\_IDS / SUBNET\_IDS / SUBNET\_TAG

The fault aborts when its scope filters resolve to zero subnets. List subnets with `aws ec2 describe-subnets --filters Name=vpc-id,Values=<vpc-id> Name=availability-zone,Values=<availability-zone>` and confirm at least one subnet matches the scope filters.

Workload remains reachable in the blackholed zone

If hosts in the affected zone communicate over a different VPC, AWS PrivateLink, Transit Gateway attachment, or Direct Connect that bypasses the affected subnet boundary, those paths are not blocked by the NACL. Confirm where the traffic flows by inspecting the routes, and re-run the fault with the appropriate scope filters.

ACLs not restored after the chaos window

If the restore call failed, subnets may remain associated with the temporary deny-all ACL. Run `aws ec2 describe-network-acls --filters Name=association.subnet-id,Values=<subnet-id>` to inspect; use `aws ec2 replace-network-acl-association --association-id <association-id> --network-acl-id <original-acl-id>` to restore the original association recorded in the chaos pod logs, then delete the temporary ACLs.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [Resource access restrict](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/networking/resource-access-restrict.md): Block traffic at the security group level instead of NACL.
- [VPC route misconfiguration](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/networking/vpc-route-misconfiguration.md): Simulate a routing misconfiguration in the VPC.
- [EC2 stop by tag](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-stop-by-tag.md): Take down a subset of EC2 instances instead of an entire zone.

| [Previous Networking](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/networking.md) | [Next Resource Access Restrict](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/networking/resource-access-restrict.md) |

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
    "ec2:DescribeSubnets",
    "ec2:DescribeAvailabilityZones",
    "ec2:DescribeNetworkAcls",
    "ec2:CreateNetworkAcl",
    "ec2:CreateNetworkAclEntry",
    "ec2:DeleteNetworkAcl",
    "ec2:DeleteNetworkAclEntry",
    "ec2:ReplaceNetworkAclAssociation",
    "ec2:CreateTags"
   ],
   "Resource": "*"
  }
 ]
}
```
```bash
aws ec2 describe-network-acls \

 --filters Name=association.subnet-id,Values=<subnet-id>
```
```bash
ssh ec2-user@<instance-in-az> "curl -s -o /dev/null -w '%{http_code}' https://www.example.com"
```
```bash
aws elbv2 describe-target-health \

 --target-group-arn <arn> \

 --region <region>
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

AZ blackhole simulates an Availability Zone outage by isolating network traffic in the AZs listed in `AVAILABILITY_ZONES` \(optionally restricted to specific VPCs in `VPC_IDS`, subnets in `SUBNET_IDS`, or subnets matching `SUBNET_TAG`\) within `REGION` for `TOTAL_CHAOS_DURATION` seconds, then restores network access. The fault modifies network ACLs on the target subnets so that traffic in and out of the zone is blocked.

Use AZ blackhole to test how a multi-AZ workload handles a zone-level outage: whether load balancers shift traffic to healthy zones, whether stateful workloads \(EBS, RDS, OpenSearch, ElastiCache\) survive a single-AZ failure, whether monitoring detects the outage within the SLA, and whether downstream consumers degrade gracefully under partial regional failure.

Property

Value

**Fault ID**

`az-blackhole`

**Target**

Subnets in an availability zone

**Failure type**

Network

**Chaos infrastructure**

Kubernetes

**Supported environments**

All except AWS Outposts, AWS Wavelength, and Local Zones

**Reversible**

Yes. The fault restores the original network ACL associations when it ends.