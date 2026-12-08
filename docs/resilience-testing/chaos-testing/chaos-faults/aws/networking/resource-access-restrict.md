---
title: "resource-access-restrict"
path: /resilience-testing/chaos-testing/chaos-faults/aws/networking/resource-access-restrict.md
depth: 5
in_degree: 4
out_degree: 10
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Outbound dependency outage:** When `RULE_TYPE=outbound`, can workloads still reach internal services through other paths, or do they fail clean?
- **Inbound traffic block:** When `RULE_TYPE=inbound`, do load balancers detect unhealthy targets and shift traffic?
- **Multi-AZ resilience:** Do redundant resources in other AZs absorb the additional load while the affected security group is restricted?
- **Monitoring fidelity:** Do CloudWatch alarms on connection errors, target health, or application-level errors fire within the SLA?
- **Recovery:** When the rules are reinstalled, do new connections succeed without manual intervention?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **Target security groups:** Every ID in `SECURITY_GROUP_IDS` exists in `REGION`.
- **Resources attached:** The targeted security groups are attached to at least one resource \(EC2, RDS, ELB target, Lambda ENI, ECS task, EKS node\) so that the rule changes have visible effect.

**Wide blast radius**

A single security group can be attached to many resources. Resource access restrict affects every resource that uses the security group, not just one EC2 instance or one ENI. Always confirm the attached resources with `aws ec2 describe-network-interfaces --filters Name=group-id,Values=<sg>` before running in production.

### PermissionsDirect link to heading(permissions)

The IAM principal the fault authenticates as needs the following AWS actions.

Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the combined permissions that cover every AWS fault.

### AuthenticationDirect link to heading(authentication)

The fault authenticates with a Harness file secret in `AWS_AUTHENTICATION_SECRET`, an IAM role for the chaos service account \(IRSA\), or a role in `ASSUME_ROLE_ARN`. Go to [AWS fault authentication](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/authentication.md) to set one up.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add Resource access restrict to an experiment in Chaos Studio.

**Required**

Tunable

Description

Default

`SECURITY_GROUP_IDS`

Comma-separated list of security group IDs to modify.

`REGION`

AWS region where the security groups exist.

**Chaos**

`RULE_TYPE`

Direction of rules to restrict: `inbound` \(revoke ingress rules\) or `outbound` \(revoke egress rules\).

`outbound`

`TOTAL_CHAOS_DURATION`

Duration of the fault in seconds.

`30`

`CHAOS_INTERVAL`

Delay in seconds between successive iterations when running for more than one cycle.

`SEQUENCE`

Order in which multiple security groups are processed: `parallel` or `serial`.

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

The fault captures the current ingress or egress rules \(per `RULE_TYPE`\) for each security group in `SECURITY_GROUP_IDS`, revokes them, waits for `TOTAL_CHAOS_DURATION` seconds, then reauthorizes the original rules.
- New network connections in the restricted direction fail \(the resource no longer has permission to send or receive on the affected ports\).
- Existing connections that were established before the rule removal may continue \(security group rules are evaluated on connection establishment for TCP\).
- Load balancer health checks against affected targets may start failing.
- Application-level error metrics rise for code paths that depend on the restricted connectivity.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **End-to-end availability:** Use an [HTTP probe](../../../../../resilience-testing/chaos-testing/probes/http-probe.md) on the user-visible endpoint.
- **Target health:** Use a [Prometheus probe](../../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on per-target health metrics.
- **Application errors:** Use a Prometheus probe on your application-level error counter.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the rules are revoked and then reauthorized:
1. Inspect security group rules.
During the chaos window, the direction selected by `RULE_TYPE` should be empty; after recovery, the original rules should reappear.
2. Test connectivity from an attached resource.
The request should fail \(timeout or refused\) during the chaos window and succeed afterwards.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The chaos pod reauthorizes every revoked rule.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio also triggers the reauthorize call.
- **Manual recovery:** If the fault exits before restore, run `aws ec2 authorize-security-group-ingress --group-id <sg> --ip-permissions ...` \(or `authorize-security-group-egress`\) with the original rule set recorded in the chaos pod logs.
- **Workload recovery:** TCP connections that were established before the rule removal continue; new connections succeed as soon as the rules are reauthorized.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Established TCP connections:** Existing connections may not be terminated when a rule is revoked; the impact lands on new connections.
- **Cross-account targeting:** Use `ASSUME_ROLE_ARN` to target a security group in a different account.
- **Both directions:** A single experiment targets one direction \(per `RULE_TYPE`\). Chain experiments for both directions.
- **Rule encoding edge cases:** Highly complex rules \(large IP set lists, prefix-list-based rules\) are captured and restored verbatim; manual rule changes during the chaos window are overwritten on restore.
- **No multi-region:** A single experiment targets one region \(the value of `REGION`\).
* * *

## TroubleshootingDirect link to heading(troubleshooting)

Resource access restrict fails with AccessDeniedException

The credentials supplied to the chaos pod do not have the required EC2 security group permissions. Confirm the IAM policy attached to the user, role, or IRSA service account includes `ec2:DescribeSecurityGroups`, `ec2:AuthorizeSecurityGroupIngress`, `ec2:AuthorizeSecurityGroupEgress`, `ec2:RevokeSecurityGroupIngress`, and `ec2:RevokeSecurityGroupEgress`. Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the actions each fault needs.

No rules removed even though the security group had rules

Confirm that `RULE_TYPE` matches the direction that actually has rules. The default \(`outbound`\) only removes egress rules; if your security group only has ingress rules, set `RULE_TYPE` to `inbound`. Use `aws ec2 describe-security-groups --group-ids <sg-id>` to inspect both directions before running the experiment.

Workload still has connectivity after the rules are revoked

The resource may have multiple security groups; another security group attached to the same ENI can still permit the connection. List the ENIs and security groups with `aws ec2 describe-network-interfaces --filters Name=group-id,Values=<sg-id>` and include every relevant security group in `SECURITY_GROUP_IDS`.

Rules not reauthorized after the chaos window

If the reauthorize call failed, the security group may stay with empty rules. Recreate the original rules with `aws ec2 authorize-security-group-ingress --group-id <sg-id> --ip-permissions ...` \(or `authorize-security-group-egress`\) using the original rule set recorded in the chaos pod logs.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [AZ blackhole](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/networking/az-blackhole.md): Blackhole an entire Availability Zone at the subnet boundary.
- [VPC route misconfiguration](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/networking/vpc-route-misconfiguration.md): Remove specific routes from a VPC route table.
- [EC2 network latency](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-network-latency.md): Add latency between an EC2 instance and a destination instead of removing access.

| [Previous AZ Blackhole](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/networking/az-blackhole.md) | [Next VPC Route Misconfiguration](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/networking/vpc-route-misconfiguration.md) |

Last updated 12 days ago

Was this helpful?
```
{
 "Version": "2012-10-17",
 "Statement": [
  {
   "Effect": "Allow",
   "Action": [
    "ec2:DescribeSecurityGroups",
    "ec2:DescribeSecurityGroupRules",
    "ec2:AuthorizeSecurityGroupIngress",
    "ec2:AuthorizeSecurityGroupEgress",
    "ec2:RevokeSecurityGroupIngress",
    "ec2:RevokeSecurityGroupEgress"
   ],
   "Resource": "*"
  }
 ]
}
```
```bash
aws ec2 describe-security-groups \

 --region <region> \

 --group-ids <sg-id> \

 --query "SecurityGroups[0].{Ingress:IpPermissions,Egress:IpPermissionsEgress}"
```
```bash
ssh ec2-user@<instance> "curl -m 5 -s -o /dev/null -w '%{http_code}' https://<destination>"
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Resource access restrict removes the ingress or egress rules \(selected by `RULE_TYPE`\) from the security groups listed in `SECURITY_GROUP_IDS` within `REGION` for `TOTAL_CHAOS_DURATION` seconds, then reinstalls the original rules. While the rules are removed, every resource that uses one of the targeted security groups loses the corresponding inbound or outbound network access.

Use Resource access restrict to test how a workload behaves when network access to \(or from\) an AWS resource disappears: whether the workload fails fast with a clear error, whether monitoring detects the connectivity loss, whether retries amplify the load, and whether downstream consumers degrade gracefully under partial network failure.

Property

Value

**Fault ID**

`resource-access-restrict`

**Target**

Security groups

**Failure type**

Network

**Chaos infrastructure**

Kubernetes

**Supported environments**

All except AWS Outposts, AWS Wavelength, and Local Zones

**Reversible**

Yes. The fault reauthorizes the original rules when it ends.