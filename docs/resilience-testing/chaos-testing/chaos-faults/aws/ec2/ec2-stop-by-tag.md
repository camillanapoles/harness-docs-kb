---
title: "ec2-stop-by-tag"
path: /resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-stop-by-tag.md
depth: 5
in_degree: 8
out_degree: 12
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Replica failover for a tagged tier:** When a percentage of instances tagged for a specific service are stopped, do remaining replicas absorb the traffic without dropping requests?
- **Load balancer health checks:** Does the target group detach stopped instances quickly and reattach them cleanly when they return?
- **Auto-scaling group response:** Do ASGs provision replacements within the expected window?
- **Managed node group resilience \(EKS\):** When tagged worker nodes are stopped, are pods rescheduled across the cluster and does capacity recover?
- **Blast-radius validation:** Confirm that targeting by tag plus `INSTANCE_AFFECTED_PERCENTAGE` keeps the impact within the planned blast radius.
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **Target instances exist and are reachable:** At least one instance in `REGION` carries the tag in `EC2_INSTANCE_TAG` and is in the `running` state at the start of the experiment.
- **ASG awareness \(only when targeting nodes in a managed node group\):** If targets are EKS managed node group instances, set `MANAGED_NODEGROUP=enable` so the fault waits for replacement nodes instead of attempting to start the originals.

### PermissionsDirect link to heading(permissions)

The IAM principal the fault authenticates as needs the following AWS actions.
- `ec2:StopInstances` and `ec2:StartInstances` drive the fault.
- `ec2:DescribeInstances` is used to resolve `EC2_INSTANCE_TAG` to a list of instance IDs and to confirm state transitions.
- `ec2:DescribeInstanceStatus` confirms each instance reaches `stopped` and `running` states.
- `autoscaling:DescribeAutoScalingInstances` is only required when `MANAGED_NODEGROUP=enable`.

Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the combined permissions that cover every AWS fault.

### AuthenticationDirect link to heading(authentication)

The fault authenticates with a Harness file secret in `AWS_AUTHENTICATION_SECRET`, an IAM role for the chaos service account \(IRSA\), or a role in `ASSUME_ROLE_ARN`. Go to [AWS fault authentication](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/authentication.md) to set one up.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add EC2 stop by tag to an experiment in Chaos Studio.

**Required**

Tunable

Description

Default

`EC2_INSTANCE_TAG`

Tag selector in `key:value` format \(for example `app:frontend`\).

`REGION`

AWS region that hosts the target instances \(for example `us-east-1`\).

`INSTANCE_AFFECTED_PERCENTAGE`

Percentage of matching instances to stop. `0` targets exactly one instance.

`0`

**Chaos**

`TOTAL_CHAOS_DURATION`

Duration of the fault in seconds.

`60`

`CHAOS_INTERVAL`

Delay in seconds between successive stop iterations.

`SEQUENCE`

Order in which selected instances are stopped: `parallel` stops them at once; `serial` stops them one at a time.

`parallel`

`MANAGED_NODEGROUP`

Set to `enable` when targets are EKS managed node group instances; the fault then waits for replacement nodes from the ASG.

`disable`

**Authentication**

`ASSUME_ROLE_ARN`

ARN of an IAM role to assume on top of the base credentials.

`""`

`AWS_AUTHENTICATION_SECRET`

Identifier of the **File Secret in Harness Secret Manager** that contains the AWS credentials file. Not required when using IRSA.

`""`

The fault also supports the [common tunables](../../../../../resilience-testing/chaos-testing/chaos-faults/common-tunables.md) shared by every fault.

**Drain managed node group instances before the fault**

If targets are part of a managed node group, drain and cordon them before running the fault so that workload pods are not scheduled onto instances about to disappear.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The fault resolves the tag in `EC2_INSTANCE_TAG` to a list of instance IDs in `REGION`, calls `StopInstances` on the chosen percentage \(`INSTANCE_AFFECTED_PERCENTAGE`\), waits for `TOTAL_CHAOS_DURATION` seconds, then calls `StartInstances` to bring them back \(unless `MANAGED_NODEGROUP=enable`\).
- Each selected instance transitions from `running` to `stopping` to `stopped` within seconds of the stop call.
- Instances behind a load balancer are marked unhealthy and removed from rotation according to target-group health-check settings.
- Workloads on stopped instances become unreachable; replicas elsewhere should absorb the traffic if the workload is horizontally scaled.
- For EKS worker nodes, pods enter `Terminating` then `Pending`; the scheduler places them on other nodes if capacity allows.
- When `MANAGED_NODEGROUP=enable`, the ASG launches replacement nodes and the fault waits for them to join the cluster before reporting success.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Application availability:** Use an [HTTP probe](../../../../../resilience-testing/chaos-testing/probes/http-probe.md) to detect downtime and measure recovery time.
- **Target group health:** Use a [Prometheus probe](../../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on `aws_applicationelb_healthy_host_count` to confirm the load balancer detected the outage.
- **EC2 instance state:** Use a [command probe](../../../../../resilience-testing/chaos-testing/probes/command-probe.md) running `aws ec2 describe-instances --filters "Name=tag:<key>,Values=<value>"` to assert the expected state.
- **CloudWatch metrics:** Use a Prometheus probe on `aws_ec2_status_check_failed` to confirm instances went down and came back.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the tagged instances are stopped and then restored:
1. List instances by tag.
The expected fraction of instances should report `stopping` or `stopped` during the fault, then `running` after recovery.
2. Check load balancer target health \(if applicable\).
3. For EKS managed node groups, confirm replacements joined.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The chaos pod issues `StartInstances` for affected instances \(unless `MANAGED_NODEGROUP=enable`\) and polls until each reaches `running`.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio triggers the same start call.
- **Manual recovery:** If the fault exits with an error before issuing the start call, start affected instances manually with `aws ec2 start-instances --instance-ids <ids>`.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Tag must resolve to at least one instance:** If `EC2_INSTANCE_TAG` matches nothing in `REGION`, the fault fails fast with no impact.
- **Spot instance start failures:** Start calls may fail with `InsufficientInstanceCapacity`; recover via your autoscaling configuration.
- **Stop protection:** Instances with `disableApiStop` enabled will reject the stop call.
- **Instance store data loss:** EC2 instance-store volumes are destroyed when an instance stops.
- **Cross-region targeting:** One experiment targets one region.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

EC2 stop by tag fails with UnauthorizedOperation

The credentials supplied to the chaos pod do not have the required EC2 permissions in the target region. Confirm the IAM policy attached to the user, role, or IRSA service account includes `ec2:StopInstances`, `ec2:StartInstances`, `ec2:DescribeInstances`, and `ec2:DescribeInstanceStatus`, and that the policy condition \(if any\) allows the target region. When using `ASSUME_ROLE_ARN`, also confirm the source identity is trusted to assume the role. Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the actions each fault needs.

EC2 stop by tag selects zero instances

The most common causes are: `EC2_INSTANCE_TAG` is misformatted \(correct form is `key:value`\); the tag key or value has a typo; the tag exists in a different region than `REGION`; or all matching instances were already stopped before the experiment started. Verify with `aws ec2 describe-instances --filters "Name=tag:<key>,Values=<value>"`.

EC2 stop by tag hangs waiting for instances to start

The most common causes are: targets are spot instances and AWS could not reclaim capacity \(`InsufficientInstanceCapacity`\); targets have stop protection \(`disableApiStop`\) and the prior stop call failed silently; or `MANAGED_NODEGROUP` was not set to `enable` for ASG-managed instances. Inspect chaos pod logs and EC2 console events, then either start instances manually or rerun with `MANAGED_NODEGROUP=enable`.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [EC2 stop by ID](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-stop-by-id.md): Stop EC2 instances selected by instance ID instead of by tag.
- [EC2 process kill](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-process-kill.md): Kill a specific process inside an EC2 instance without stopping the host.
- [SSM chaos by tag](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ssm/ssm-chaos-by-tag.md): Inject CPU, memory, or IO stress inside tagged EC2 instances via AWS Systems Manager.

| [Previous EC2 Stop by ID](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-stop-by-id.md) | [Next Windows EC2 Blackhole Chaos](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/windows-ec2-blackhole-chaos.md) |

Last updated 12 days ago

Was this helpful?
```
{
 "Version": "2012-10-17",
 "Statement": [
  {
   "Effect": "Allow",
   "Action": [
    "ec2:StartInstances",
    "ec2:StopInstances",
    "ec2:DescribeInstances",
    "ec2:DescribeInstanceStatus"
   ],
   "Resource": "*"
  },
  {
   "Effect": "Allow",
   "Action": [
    "autoscaling:DescribeAutoScalingInstances"
   ],
   "Resource": "*"
  }
 ]
}
```
```bash
aws ec2 describe-instances \

 --region <region> \

 --filters "Name=tag:<key>,Values=<value>" \

 --query "Reservations[].Instances[].[InstanceId,State.Name]"
```
```bash
aws elbv2 describe-target-health \

 --target-group-arn <target-group-arn>
```
```bash
kubectl get nodes -o wide
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

EC2 stop by tag resolves EC2 instances by tag, stops a configurable percentage of them for a configurable duration, and then starts them again. The fault is useful when you want to act on a logical group of instances \(an environment, a service, a role\) without pinning to specific instance IDs.

Use EC2 stop by tag to test how a workload behaves when a tagged subset of its capacity disappears: replicas served by other instances absorb the load, an auto-scaling group provisions replacements, or a tier behind a load balancer is taken out of rotation.

Property

Value

**Fault ID**

`ec2-stop-by-tag`

**Target**

EC2 instances

**Failure type**

State

**Chaos infrastructure**

Kubernetes

**Supported environments**

All

**Reversible**

Yes. The fault starts the instances again when it ends.