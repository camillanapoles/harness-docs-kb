---
title: "alb-az-down"
path: /resilience-testing/chaos-testing/chaos-faults/aws/load-balancers/alb-az-down.md
depth: 5
in_degree: 4
out_degree: 12
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **AZ-level resilience:** When one AZ disappears from the ALB, do clients fail over via DNS, and do remaining AZs absorb the traffic without breaching latency SLOs?
- **Capacity planning:** Is the workload provisioned for `N-1` AZ availability, or does the remaining capacity hit CPU/memory caps?
- **DNS TTL behaviour:** Do clients with stale DNS cache continue to attempt the removed AZ until the TTL expires, and does the application handle the resulting failures?
- **Cross-zone load balancing:** When cross-zone is enabled, do targets in the remaining AZs serve traffic from clients that previously hit the removed zone? When disabled, does AZ-affinity break?
- **Recovery and reattach:** When the AZ returns, do targets re-register cleanly and resume serving?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **Target ALB:** `LOAD_BALANCER_ARN` exists in `REGION` and is configured for at least two AZs. The set `ZONES` must be a subset of the ALB's current AZ list \(leaving at least one AZ attached\).
- **Target group health in other AZs:** Targets in the remaining AZs are healthy and provisioned to absorb the additional traffic.

### PermissionsDirect link to heading(permissions)

The IAM principal the fault authenticates as needs the following AWS actions.
- `elasticloadbalancing:DescribeLoadBalancers` reads the ALB's current subnet/AZ mapping before the fault.
- `elasticloadbalancing:SetSubnets` removes and restores subnets to detach/attach an AZ on an ALB.
- `ec2:DescribeSubnets` and `ec2:DescribeAvailabilityZones` resolve `ZONES` to the matching subnet IDs.

Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the combined permissions that cover every AWS fault.

### AuthenticationDirect link to heading(authentication)

The fault authenticates with a Harness file secret in `AWS_AUTHENTICATION_SECRET`, an IAM role for the chaos service account \(IRSA\), or a role in `ASSUME_ROLE_ARN`. Go to [AWS fault authentication](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/authentication.md) to set one up.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add ALB AZ down to an experiment in Chaos Studio.

**Required**

Tunable

Description

Default

`LOAD_BALANCER_ARN`

ARN of the target Application Load Balancer.

`REGION`

AWS region that hosts the ALB \(for example `us-east-1`\).

`ZONES`

Comma-separated list of availability zone names to detach \(for example `us-east-1a,us-east-1b`\). The list must leave at least one AZ attached to the ALB.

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
- The IP addresses of the detached AZs are removed from the ALB's DNS A records. New DNS resolutions return only the surviving AZ IPs.
- Existing clients with stale DNS cache continue to connect to the removed AZ IPs until the TTL expires; those connections fail or time out.
- Targets in the detached AZs are removed from the load balancer's target group registration. Cross-zone routing \(when enabled\) routes traffic to targets in the remaining AZs.
- Latency and throughput on the surviving AZs rise as they absorb the redirected traffic.
- CloudWatch metrics for the ALB \(`HealthyHostCount`, `ActiveConnectionCount`\) reflect the AZ removal.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **DNS resolution:** Use a [command probe](../../../../../resilience-testing/chaos-testing/probes/command-probe.md) that runs `dig +short <alb-dns-name>` and asserts that the number of A records drops by the number of detached AZs.
- **Application availability:** Use an [HTTP probe](../../../../../resilience-testing/chaos-testing/probes/http-probe.md) and assert success rate stays above SLO.
- **Healthy host count:** Use a [Prometheus probe](../../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on `aws_applicationelb_healthy_host_count` to confirm the surviving AZs continue to serve.
- **CPU saturation on surviving AZs:** Use a Prometheus probe on `aws_ecs_cpu_utilization` \(for ECS\) or `aws_ec2_cpuutilization` to detect saturation.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the AZ is detached and then reattached:
1. Inspect the ALB's current AZ list.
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
- **Workload recovery:** Targets re-register quickly; client DNS caches may take up to the configured TTL to resolve the restored IPs.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **At least one AZ must remain attached:** The fault refuses to detach every AZ \(the ALB requires at least one subnet\).
- **DNS TTL is honoured by clients:** Even after the fault ends, clients with a stale DNS cache continue to attempt to reach the removed AZ until the TTL expires. Most modern resolvers respect the ALB TTL \(60s by default\).
- **Connection draining:** Existing connections to targets in the removed AZ are not actively terminated by `SetSubnets`; they continue until the client closes them, hits a connection idle timeout, or the target deregistration delay elapses.
- **No effect on cross-zone-disabled target health:** When cross-zone load balancing is disabled and the AZ is removed, all targets in that AZ are also removed; the target group's healthy host count reflects this.
- **Cross-region targeting:** A single experiment targets one region \(the value of `REGION`\).
* * *

## TroubleshootingDirect link to heading(troubleshooting)

ALB AZ down fails with AccessDeniedException

The credentials supplied to the chaos pod do not have the required ELB or EC2 permissions. Confirm the IAM policy attached to the user, role, or IRSA service account includes `elasticloadbalancing:DescribeLoadBalancers`, `elasticloadbalancing:SetSubnets`, `ec2:DescribeSubnets`, and `ec2:DescribeAvailabilityZones`. Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the actions each fault needs.

ALB AZ down fails because the resulting subnet list is too small

ALB requires at least one subnet \(and at least two for some configurations\). If the values in `ZONES` would leave the ALB with too few subnets, the API call fails. Remove a smaller set of zones, or use multiple smaller experiments instead of detaching all but one zone at once.

Clients keep hitting the detached AZ for several minutes after the fault starts

Clients respect the DNS TTL of the ALB A records \(default 60 seconds\). Some applications cache DNS for longer than the TTL because of their HTTP client or JVM behaviour. Verify the cache duration in the client, and consider adjusting the application's DNS TTL handling for tests. ALB does not actively close existing connections when an AZ is removed.

Subnets not restored after the chaos window

If the `SetSubnets` restore call failed \(for example because a permission was revoked mid-experiment\), the ALB is left with the reduced subnet list. Run `aws elbv2 set-subnets --load-balancer-arn <arn> --subnets <original-subnet-ids>` with the original subnet IDs \(recorded in the chaos pod logs\) to restore.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [CLB AZ down](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/load-balancers/clb-az-down.md): Detach AZs from a Classic Load Balancer.
- [NLB AZ down](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/load-balancers/nlb-az-down.md): Detach AZs from a Network Load Balancer.
- [AZ blackhole](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/networking/az-blackhole.md): Blackhole all VPC traffic to an AZ instead of just LB rotation.

| [Previous Load Balancers](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/load-balancers.md) | [Next CLB AZ Down](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/load-balancers/clb-az-down.md) |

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
    "ec2:DescribeAvailabilityZones"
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
```html
dig +short <alb-dns-name>
```
```bash
aws elbv2 describe-target-health \

 --target-group-arn <target-group-arn>
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

ALB AZ down detaches one or more availability zones \(`ZONES`\) from an Application Load Balancer \(`LOAD_BALANCER_ARN`\) for a configurable duration, then reattaches them. While a zone is detached, the load balancer stops accepting traffic from clients in that zone \(the corresponding ALB IP addresses are removed from DNS\), and targets in that zone are removed from rotation.

Use ALB AZ down to test how a multi-AZ workload behaves when a single AZ disappears from the load balancer's surface: whether DNS-based client failover works within the TTL budget, whether the remaining zones absorb the traffic without saturation, and whether autoscaling responds correctly to the concentrated load.

Property

Value

**Fault ID**

`alb-az-down`

**Target**

Application Load Balancers

**Failure type**

Network

**Chaos infrastructure**

Kubernetes

**Supported environments**

All

**Reversible**

Yes. The fault reattaches the original subnets when it ends.