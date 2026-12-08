---
title: "nlb-az-down"
path: /resilience-testing/chaos-testing/chaos-faults/aws/load-balancers/nlb-az-down.md
depth: 5
in_degree: 4
out_degree: 11
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **AZ-level resilience:** When one AZ disappears from the NLB, do clients fail over via DNS, and do remaining AZs absorb the traffic without breaching latency SLOs?
- **TCP connection behaviour:** Do long-lived TCP connections that terminate in the removed AZ get reset gracefully and re-establish on the surviving AZs?
- **Capacity planning:** Is the workload provisioned for `N-1` AZ availability, or does the remaining capacity saturate?
- **DNS TTL behaviour:** Do clients with stale DNS cache continue to attempt the removed AZ until the TTL expires?
- **Cross-zone behaviour:** When NLB cross-zone load balancing is disabled \(the default for NLB\), AZ removal cuts the targets in that AZ off completely; verify that clients shift to the surviving AZs cleanly.
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **Target NLB:** `LOAD_BALANCER_ARN` exists in `REGION` and is configured for at least two AZs. The set `ZONES` must be a subset of the NLB's current AZ list \(leaving at least one AZ attached\).
- **Target group health in other AZs:** Targets in the remaining AZs are healthy and provisioned to absorb the additional traffic.

### PermissionsDirect link to heading(permissions)

The IAM principal the fault authenticates as needs the following AWS actions.
- `elasticloadbalancing:DescribeLoadBalancers` reads the NLB's current subnet/AZ mapping before the fault.
- `elasticloadbalancing:SetSubnets` removes and restores subnets to detach/attach an AZ on an NLB.
- `ec2:DescribeSubnets` and `ec2:DescribeAvailabilityZones` resolve `ZONES` to the matching subnet IDs.

Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the combined permissions that cover every AWS fault.

### AuthenticationDirect link to heading(authentication)

The fault authenticates with a Harness file secret in `AWS_AUTHENTICATION_SECRET`, an IAM role for the chaos service account \(IRSA\), or a role in `ASSUME_ROLE_ARN`. Go to [AWS fault authentication](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/authentication.md) to set one up.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add NLB AZ down to an experiment in Chaos Studio.

**Required**

Tunable

Description

Default

`LOAD_BALANCER_ARN`

ARN of the target Network Load Balancer.

`REGION`

AWS region that hosts the NLB \(for example `us-east-1`\).

`ZONES`

Comma-separated list of availability zone names to detach \(for example `us-east-1a,us-east-1b`\). The list must leave at least one AZ attached to the NLB.

**Chaos**

`TOTAL_CHAOS_DURATION`

Duration of the fault in seconds. The AZs stay detached for this period.

`60`

`CHAOS_INTERVAL`

Delay in seconds between successive iterations when running for more than one cycle.

`30`

`SEQUENCE`

Order in which multiple zones are detached: `parallel` detaches them all at once; `serial` detaches them one at a time.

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

The fault reads the current subnet/AZ mapping of `LOAD_BALANCER_ARN`, calls `SetSubnets` with the AZs in `ZONES` removed, waits for `TOTAL_CHAOS_DURATION` seconds, then calls `SetSubnets` again with the original subnet list to restore the AZ attachments.
- The zonal endpoint \(IP or EIP\) of each detached AZ is removed from the NLB's DNS A records.
- Existing TCP connections that terminate in the removed AZ are reset, since the NLB stops routing through that AZ.
- New connections from clients with fresh DNS resolutions land on the surviving AZ endpoints; clients with stale DNS continue to attempt the removed AZ until the TTL expires.
- Targets in the detached AZs are removed from the load balancer's target group registration.
- Latency and throughput on the surviving AZs rise as they absorb the redirected traffic.
- CloudWatch metrics \(`HealthyHostCount`, `ActiveFlowCount_TCP`\) reflect the AZ removal.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **DNS resolution:** Use a [command probe](../../../../../resilience-testing/chaos-testing/probes/command-probe.md) that runs `dig +short <nlb-dns-name>` and asserts that the number of A records drops by the number of detached AZs.
- **TCP connection success:** Use a command probe that runs `nc -vz <nlb-dns> <port>` against the NLB and asserts new connections succeed.
- **Healthy host count:** Use a [Prometheus probe](../../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on `aws_networkelb_healthy_host_count`.
- **Application availability:** Use the application's own probe \(HTTP, TCP, custom\) to assert end-to-end success rate stays above SLO.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the AZ is detached and then reattached:
1. Inspect the NLB's current AZ list.
During the fault the listed zones should not include `ZONES`. After recovery the original list should be back.
2. Check DNS resolution.
Number of A records should drop during the chaos window.
3. Inspect target group health.
Targets in the detached AZs should report `unused` \(no LB attachment\) during the fault and `healthy` after recovery.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The chaos pod calls `SetSubnets` with the original subnet list.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio also triggers the restore call.
- **Manual recovery:** If the fault exits before the restore call, run `aws elbv2 set-subnets --load-balancer-arn <arn> --subnets <original-subnet-ids>` with the original subnet list \(recorded in the chaos pod logs\).
- **Workload recovery:** Targets re-register quickly; client DNS caches may take up to the configured TTL to resolve the restored IPs. Long-lived clients that were reset during the fault need to reconnect.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **At least one AZ must remain attached:** The fault refuses to detach every AZ \(the NLB requires at least one subnet\).
- **DNS TTL is honoured by clients:** Even after the fault ends, clients with a stale DNS cache continue to attempt to reach the removed AZ until the TTL expires.
- **NLB cross-zone load balancing default is off:** Unlike ALB, NLB defaults to cross-zone disabled. Targets in a detached AZ are completely cut off; surviving-zone traffic does not flow to them.
- **EIP retention:** When the AZ is reattached, the same EIPs \(if any were assigned\) are reused; verify the subnet IDs you supplied match the original ones.
- **Cross-region targeting:** A single experiment targets one region \(the value of `REGION`\).
* * *

## TroubleshootingDirect link to heading(troubleshooting)

NLB AZ down fails with AccessDeniedException

The credentials supplied to the chaos pod do not have the required ELB or EC2 permissions. Confirm the IAM policy attached to the user, role, or IRSA service account includes `elasticloadbalancing:DescribeLoadBalancers`, `elasticloadbalancing:SetSubnets`, `ec2:DescribeSubnets`, and `ec2:DescribeAvailabilityZones`. Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the actions each fault needs.

NLB AZ down fails because of subnet/EIP mismatch on reattach

If the NLB uses Elastic IPs, the `SetSubnets` call must include each subnet's original EIP allocation to preserve it. Use the `SubnetMapping` form of `SetSubnets` and pass the original `AllocationId` for each subnet. The chaos pod records the original mapping in the experiment logs.

Long-lived TCP connections do not reconnect after the AZ is detached

When an AZ is removed from an NLB, in-flight TCP connections terminated in that AZ are reset. Some clients do not reconnect automatically on RST; verify your client library handles broken connections \(for example by tuning the connection pool's eviction policy\). Most clients reconnect on the next request and resolve a surviving AZ IP.

Subnets not restored after the chaos window

If the `SetSubnets` restore call failed \(for example because a permission was revoked mid-experiment\), the NLB is left with the reduced subnet list. Run `aws elbv2 set-subnets --load-balancer-arn <arn> --subnets <original-subnet-ids>` with the original subnet IDs \(recorded in the chaos pod logs\). If the NLB uses EIPs, use the `SubnetMapping` form with the original `AllocationId` values.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [ALB AZ down](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/load-balancers/alb-az-down.md): Detach AZs from an Application Load Balancer.
- [CLB AZ down](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/load-balancers/clb-az-down.md): Detach AZs from a Classic Load Balancer.
- [AZ blackhole](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/networking/az-blackhole.md): Blackhole all VPC traffic to an AZ instead of just LB rotation.

| [Previous CLB AZ Down](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/load-balancers/clb-az-down.md) | [Next DynamoDB](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/dynamodb.md) |

Last updated 12 days ago

Was this helpful?
```
{
 "Version": "2012-10-17",
 "Statement": [
  {
   "Effect": "Allow",
   "Action": [
    "elasticloadbalancing:DescribeLoadBalancers",
    "elasticloadbalancing:SetSubnets",
    "ec2:DescribeSubnets",
    "ec2:DescribeAvailabilityZones",
    "ec2:CreateNetworkAcl",
    "ec2:CreateNetworkAclEntry",
    "ec2:DeleteNetworkAcl",
    "ec2:DescribeNetworkAcls",
    "ec2:ReplaceNetworkAclAssociation"
   ],
   "Resource": "*"
  }
 ]
}
```
```bash
aws elbv2 describe-load-balancers \

 --region <region> \

 --load-balancer-arns <arn> \

 --query "LoadBalancers[].AvailabilityZones[].ZoneName"
```
```
dig +short <nlb-dns-name>
```
```bash
aws elbv2 describe-target-health \

 --target-group-arn <target-group-arn>
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

NLB AZ down detaches one or more availability zones \(`ZONES`\) from a Network Load Balancer \(`LOAD_BALANCER_ARN`\) for a configurable duration, then reattaches them. While a zone is detached, the load balancer stops serving traffic on the corresponding zonal endpoint \(the AZ's IP/EIP is removed from DNS\), and targets in that zone are removed from rotation.

Use NLB AZ down to test how a multi-AZ NLB workload \(typically high-throughput TCP/UDP services\) behaves when an AZ disappears from the load balancer surface: whether DNS-based client failover works within the TTL budget, whether the remaining zones absorb the traffic without saturation, and whether long-lived TCP connections to the removed AZ recover.

Property

Value

**Fault ID**

`nlb-az-down`

**Target**

Network Load Balancers

**Failure type**

Network

**Chaos infrastructure**

Kubernetes

**Supported environments**

All except NLB with only one AZ configured, Application Load Balancer \(ALB\), and Classic Load Balancer \(CLB\)

**Reversible**

Yes. The fault reattaches the original subnets when it ends.