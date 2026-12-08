---
title: "clb-az-down"
path: /resilience-testing/chaos-testing/chaos-faults/aws/load-balancers/clb-az-down.md
depth: 5
in_degree: 4
out_degree: 11
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **AZ-level resilience:** When one AZ disappears from the CLB, do clients fail over via DNS, and do remaining AZs absorb the traffic without breaching latency SLOs?
- **Capacity planning:** Is the workload provisioned for `N-1` AZ availability, or do the remaining instances saturate?
- **DNS TTL behaviour:** Do clients with stale DNS cache continue to attempt the removed AZ until the TTL expires, and does the application handle the resulting failures?
- **Cross-zone load balancing:** When cross-zone is enabled, do instances in the remaining AZs serve traffic that previously hit the removed zone?
- **Recovery and rebalance:** When the AZ returns, do instances re-register cleanly and resume serving?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **Target CLB:** `LOAD_BALANCER_NAME` exists in `REGION` and is configured for at least two AZs. The set `ZONES` must be a subset of the CLB's current AZ list \(leaving at least one AZ enabled\).
- **Instance health in other AZs:** Instances in the remaining AZs are healthy and provisioned to absorb the additional traffic.

### PermissionsDirect link to heading(permissions)

The IAM principal the fault authenticates as needs the following AWS actions.
- `DescribeLoadBalancers` reads the CLB's current AZ list.
- `DisableAvailabilityZonesForLoadBalancer` / `EnableAvailabilityZonesForLoadBalancer` apply to EC2-Classic CLBs.
- `DetachLoadBalancerFromSubnets` / `AttachLoadBalancerToSubnets` apply to VPC CLBs.
- `ec2:DescribeSubnets` and `ec2:DescribeAvailabilityZones` resolve `ZONES` to the matching subnet IDs.

Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the combined permissions that cover every AWS fault.

### AuthenticationDirect link to heading(authentication)

The fault authenticates with a Harness file secret in `AWS_AUTHENTICATION_SECRET`, an IAM role for the chaos service account \(IRSA\), or a role in `ASSUME_ROLE_ARN`. Go to [AWS fault authentication](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/authentication.md) to set one up.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add CLB AZ down to an experiment in Chaos Studio.

**Required**

Tunable

Description

Default

`LOAD_BALANCER_NAME`

Name of the target Classic Load Balancer.

`REGION`

AWS region that hosts the CLB \(for example `us-east-1`\).

`ZONES`

Comma-separated list of availability zone names to disable \(for example `us-east-1a,us-east-1b`\). The list must leave at least one AZ enabled on the CLB.

**Chaos**

`TOTAL_CHAOS_DURATION`

Duration of the fault in seconds. The AZs stay disabled for this period.

`60`

`CHAOS_INTERVAL`

Delay in seconds between successive iterations when running for more than one cycle.

`30`

`SEQUENCE`

Order in which multiple zones are disabled: `parallel` disables them all at once; `serial` disables them one at a time.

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

The fault reads the current AZ/subnet mapping of `LOAD_BALANCER_NAME`, calls the disable/detach API to remove the AZs in `ZONES`, waits for `TOTAL_CHAOS_DURATION` seconds, then calls the enable/attach API to restore the original AZ list.
- The IP addresses of the disabled AZs are removed from the CLB's DNS A records. New DNS resolutions return only the surviving AZ IPs.
- Existing clients with stale DNS cache continue to connect to the removed AZ IPs until the TTL expires; those connections fail or time out.
- Back-end instances in the disabled AZs are removed from rotation. When cross-zone load balancing is enabled, the remaining AZs absorb the traffic.
- Latency and throughput on the surviving AZs rise as they absorb the redirected traffic.
- CloudWatch metrics \(`HealthyHostCount`, `RequestCount`\) reflect the AZ removal.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **DNS resolution:** Use a [command probe](../../../../../resilience-testing/chaos-testing/probes/command-probe.md) that runs `dig +short <clb-dns-name>` and asserts that the number of A records drops by the number of disabled AZs.
- **Application availability:** Use an [HTTP probe](../../../../../resilience-testing/chaos-testing/probes/http-probe.md) and assert success rate stays above SLO.
- **Healthy host count:** Use a [Prometheus probe](../../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on the CLB's `HealthyHostCount` metric to confirm the surviving AZs continue to serve.
- **CPU saturation on surviving AZs:** Use a Prometheus probe on `aws_ec2_cpuutilization` of the back-end instances in the surviving AZs.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the AZ is disabled and then re-enabled:
1. Inspect the CLB's current AZ list.
During the fault the listed zones should not include `ZONES`. After recovery the original list should be back.
2. Check DNS resolution.
Number of A records should drop during the chaos window.
3. Inspect instance health.
Instances in the disabled AZs should be removed from the listing during the fault.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The chaos pod restores the original AZ list.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio also triggers the restore call.
- **Manual recovery:** If the fault exits before the restore call, run `aws elb enable-availability-zones-for-load-balancer` \(for EC2-Classic\) or `aws elb attach-load-balancer-to-subnets` \(for VPC\) with the original AZ/subnet list \(recorded in the chaos pod logs\).
- **Workload recovery:** Instances re-register quickly; client DNS caches may take up to the configured TTL to resolve the restored IPs.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **At least one AZ must remain enabled:** The fault refuses to disable every AZ \(the CLB requires at least one AZ\).
- **DNS TTL is honoured by clients:** Even after the fault ends, clients with a stale DNS cache continue to attempt to reach the removed AZ until the TTL expires.
- **EC2-Classic CLB is deprecated:** The fault works against VPC CLBs only.
- **Connection draining:** Existing connections to instances in the removed AZ are not actively terminated; they continue until the client closes them or the connection idle timeout elapses.
- **Cross-region targeting:** A single experiment targets one region \(the value of `REGION`\).
* * *

## TroubleshootingDirect link to heading(troubleshooting)

CLB AZ down fails with AccessDeniedException

The credentials supplied to the chaos pod do not have the required ELB or EC2 permissions. Confirm the IAM policy attached to the user, role, or IRSA service account includes `elasticloadbalancing:DescribeLoadBalancers`, `elasticloadbalancing:DetachLoadBalancerFromSubnets`, `elasticloadbalancing:AttachLoadBalancerToSubnets`, `ec2:DescribeSubnets`, and `ec2:DescribeAvailabilityZones`. Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the actions each fault needs.

CLB AZ down fails because the resulting AZ list is empty

A Classic Load Balancer requires at least one AZ enabled. If the values in `ZONES` would leave the CLB with no AZ, the API call fails. Reduce `ZONES` to a subset that leaves at least one AZ enabled, or split the experiment into multiple iterations.

Clients keep hitting the disabled AZ for several minutes after the fault starts

Clients respect the DNS TTL of the CLB A records \(default 60 seconds\). Some applications cache DNS for longer than the TTL because of their HTTP client or JVM behaviour. Verify the cache duration in the client. CLB does not actively close existing connections when an AZ is disabled.

AZ not restored after the chaos window

If the enable/attach call failed \(for example because a permission was revoked mid-experiment\), the CLB is left without the original AZs. Run `aws elb attach-load-balancer-to-subnets --load-balancer-name <name> --subnets <original-subnet-ids>` \(or the EC2-Classic enable equivalent\) with the original IDs \(recorded in the chaos pod logs\).
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [ALB AZ down](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/load-balancers/alb-az-down.md): Detach AZs from an Application Load Balancer.
- [NLB AZ down](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/load-balancers/nlb-az-down.md): Detach AZs from a Network Load Balancer.
- [AZ blackhole](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/networking/az-blackhole.md): Blackhole all VPC traffic to an AZ instead of just LB rotation.

| [Previous ALB AZ Down](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/load-balancers/alb-az-down.md) | [Next NLB AZ Down](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/load-balancers/nlb-az-down.md) |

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
    "elasticloadbalancing:DisableAvailabilityZonesForLoadBalancer",
    "elasticloadbalancing:EnableAvailabilityZonesForLoadBalancer",
    "elasticloadbalancing:DetachLoadBalancerFromSubnets",
    "elasticloadbalancing:AttachLoadBalancerToSubnets",
    "ec2:DescribeSubnets",
    "ec2:DescribeAvailabilityZones"
   ],
   "Resource": "*"
  }
 ]
}
```
```bash
aws elb describe-load-balancers \

 --region <region> \

 --load-balancer-names <name> \

 --query "LoadBalancerDescriptions[].AvailabilityZones"
```
```
dig +short <clb-dns-name>
```
```bash
aws elb describe-instance-health \

 --load-balancer-name <name>
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

CLB AZ down disables one or more availability zones \(`ZONES`\) on a Classic Load Balancer \(`LOAD_BALANCER_NAME`\) for a configurable duration, then re-enables them. While a zone is disabled, the load balancer stops routing traffic to back-end instances in that zone, and the corresponding IP addresses are removed from the load balancer's DNS A records.

Use CLB AZ down to test how a multi-AZ workload behaves when a single AZ disappears from a Classic Load Balancer: whether DNS-based client failover works within the TTL budget, whether the remaining zones absorb the traffic without saturation, and whether autoscaling responds correctly to the concentrated load.

Property

Value

**Fault ID**

`clb-az-down`

**Target**

Classic Load Balancers

**Failure type**

Network

**Chaos infrastructure**

Kubernetes

**Supported environments**

All except CLB in EC2-Classic, Application Load Balancer \(ALB\), and Network Load Balancer \(NLB\)

**Reversible**

Yes. The fault reenables the availability zones when it ends.