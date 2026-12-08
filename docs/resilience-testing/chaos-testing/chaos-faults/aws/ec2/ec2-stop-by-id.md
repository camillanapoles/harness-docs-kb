---
title: "ec2-stop-by-id"
path: /resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-stop-by-id.md
depth: 5
in_degree: 8
out_degree: 11
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Replica failover:** When a specific instance hosting a workload is stopped, do remaining replicas absorb the traffic without dropping requests?
- **Load balancer health checks:** Does the target group or classic load balancer detach the stopped instance quickly, and does it reattach cleanly when the instance returns?
- **Auto-scaling group response:** For instances inside an ASG, does a replacement instance launch within the expected window, and does the application register correctly on the new host?
- **Managed node group resilience \(EKS\):** When a worker node is stopped, are pods evicted to other nodes, and does the cluster recover its desired capacity?
- **Stateful workload recovery:** For databases, queues, or services with local state, does the service recover cleanly when the host returns, or does it require manual intervention?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **Target instances exist and are reachable:** Every ID in `EC2_INSTANCE_ID` exists in `REGION` and is in the `running` state at the start of the experiment.
- **ASG awareness \(only when targeting nodes in a managed node group\):** If the target is a node in an EKS managed node group, set `MANAGED_NODEGROUP=enable` so the fault waits for a replacement node instead of attempting to start the original instance.

### PermissionsDirect link to heading(permissions)

The IAM principal the fault authenticates as needs the following AWS actions.
- `ec2:StopInstances` and `ec2:StartInstances` are required to drive the fault.
- `ec2:DescribeInstances` and `ec2:DescribeInstanceStatus` are used to confirm the instance reaches `stopped` and `running` states.
- `autoscaling:DescribeAutoScalingInstances` is only required when `MANAGED_NODEGROUP=enable`; it lets the fault detect that the ASG has launched a replacement instead of waiting forever to start the original.

Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the combined permissions that cover every AWS fault.

### AuthenticationDirect link to heading(authentication)

The fault authenticates with a Harness file secret in `AWS_AUTHENTICATION_SECRET`, an IAM role for the chaos service account \(IRSA\), or a role in `ASSUME_ROLE_ARN`. Go to [AWS fault authentication](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/authentication.md) to set one up.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add EC2 stop by ID to an experiment in Chaos Studio.

**Required**

Tunable

Description

Default

`EC2_INSTANCE_ID`

Comma-separated list of EC2 instance IDs to stop \(for example `i-0abc123,i-0def456`\).

`REGION`

AWS region that hosts the target instances \(for example `us-east-1`\).

**Chaos**

`TOTAL_CHAOS_DURATION`

Duration of the fault in seconds.

`60`

`CHAOS_INTERVAL`

Delay in seconds between successive stop iterations when running for longer than one cycle.

`SEQUENCE`

Order in which multiple instances are stopped: `parallel` stops all listed instances at once; `serial` stops them one at a time.

`parallel`

`MANAGED_NODEGROUP`

Set to `enable` when the target instance is part of an EKS managed node group; the fault then waits for a replacement node instead of starting the original instance.

`disable`

**Authentication**

`ASSUME_ROLE_ARN`

ARN of an IAM role to assume on top of the base credentials. Leave empty to use the base credentials directly.

`""`

`AWS_AUTHENTICATION_SECRET`

Identifier of the **File Secret in Harness Secret Manager** that contains the AWS credentials file. Not required when using IRSA.

`""`

`AWS_SHARED_CREDENTIALS_FILE`

Path inside the chaos pod where the AWS credentials file from `AWS_AUTHENTICATION_SECRET` is mounted.

`/tmp/cloud_config.yml`

The fault also supports the [common tunables](../../../../../resilience-testing/chaos-testing/chaos-faults/common-tunables.md) shared by every fault.

**Drain managed node group instances before the fault**

If the target EC2 instance is part of a managed node group, drain the node and cordon it before running the fault so that workload pods are not scheduled onto an instance that is about to disappear. Go to the Kubernetes [drain documentation](https://kubernetes.io/docs/tasks/administer-cluster/safely-drain-node/) to review the procedure.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The fault calls `StopInstances` on every instance ID in `EC2_INSTANCE_ID` within `REGION`, waits for `TOTAL_CHAOS_DURATION` seconds, then calls `StartInstances` to bring each instance back to the `running` state \(unless `MANAGED_NODEGROUP=enable`, in which case it waits for a replacement node from the ASG\).
- Each listed instance transitions from `running` to `stopping` to `stopped` within seconds of the stop call.
- Instances behind a load balancer or in a target group are marked unhealthy and removed from rotation according to the target group's health-check configuration.
- Applications running on the stopped instances become unreachable; replicas on other instances should absorb the traffic if the workload is horizontally scaled.
- For EKS worker nodes, pods on the stopped node enter the `Terminating` then `Pending` state; the scheduler places them on other nodes if capacity is available.
- When `MANAGED_NODEGROUP=enable`, the ASG launches a replacement node and the fault waits for the new node to join the cluster before reporting success.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Application availability:** Use an [HTTP probe](../../../../../resilience-testing/chaos-testing/probes/http-probe.md) against the public endpoint of the workload to detect downtime and measure recovery time.
- **Target group health:** Use a [Prometheus probe](../../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on `aws_applicationelb_healthy_host_count` or `aws_elb_healthy_host_count` to confirm the load balancer detected the outage.
- **EC2 instance state:** Use a [command probe](../../../../../resilience-testing/chaos-testing/probes/command-probe.md) that runs `aws ec2 describe-instances --instance-ids <id>` to assert the expected state at each phase.
- **CloudWatch metrics:** Use a Prometheus probe \(with the CloudWatch exporter\) on `aws_ec2_status_check_failed` to confirm the instance went down and came back.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the instances are stopped and then restored:
1. Inspect instance state from the AWS CLI.
During the fault the state should be `stopping` or `stopped`. After `TOTAL_CHAOS_DURATION` \(and the start call\) it should return to `running`.
2. Check load balancer target health \(if applicable\).
The targets corresponding to the stopped instances should be `unhealthy` during the fault and `healthy` after recovery.
3. For EKS managed node groups, confirm a replacement joined.
When `MANAGED_NODEGROUP=enable`, a new node with a different name should be visible in the `Ready` state by the end of the experiment.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The chaos pod calls `StartInstances` for every instance ID \(unless `MANAGED_NODEGROUP=enable`\) and polls until each reaches `running`.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio triggers the same start call. If the experiment is aborted before the stop call has completed, no recovery is needed.
- **Manual recovery:** If the fault exits with an error before issuing the start call \(for example because of an IAM permission failure\), start the affected instances manually with `aws ec2 start-instances --instance-ids <ids>`.
- **Workload recovery:** For workloads that pin state to a specific host \(databases, brokers, sticky sessions\), recovery may continue after the EC2 instance returns. Monitor application logs and reconciliation metrics to confirm the workload has caught up.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Spot instance start failures:** When the target is a spot instance, the start call may fail with `InsufficientInstanceCapacity` if AWS cannot reclaim the capacity. The fault reports the failure; recover the workload by relaunching from your autoscaling configuration.
- **Stop protection:** Instances with `disableApiStop` enabled will reject the `StopInstances` call and the fault will fail fast. Disable stop protection or choose a different instance.
- **Instance store data loss:** EC2 instance-store volumes are destroyed when the instance stops. If the workload writes important state to instance store, expect data loss across the fault.
- **Cross-region targeting:** A single experiment targets one region \(the value of `REGION`\). To exercise multiple regions, run multiple experiments in sequence or in parallel.
- **Reboot vs stop:** The fault stops the instance, which detaches it from the host and clears CPU/memory state. Use a reboot-style fault if you only need to recycle the OS.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

EC2 stop by ID fails with UnauthorizedOperation

The credentials supplied to the chaos pod do not have the required EC2 permissions in the target region. Confirm the IAM policy attached to the user, role, or IRSA service account includes `ec2:StopInstances`, `ec2:StartInstances`, `ec2:DescribeInstances`, and `ec2:DescribeInstanceStatus`, and that the policy condition \(if any\) allows the target region. When using `ASSUME_ROLE_ARN`, also confirm the source identity is trusted to assume the role. Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the actions each fault needs.

EC2 stop by ID hangs waiting for instance to start

The most common causes are: the instance is a spot instance and AWS could not reclaim capacity \(`InsufficientInstanceCapacity`\); the instance has stop protection \(`disableApiStop`\) so the prior stop call failed silently and the chaos pod is now waiting on an unrelated state; or `MANAGED_NODEGROUP` was not set to `enable` for an ASG-managed instance. Inspect the chaos pod logs with `kubectl logs <chaos-pod> -n <chaos-namespace>` and the EC2 console events to identify the underlying AWS error, then either start the instance manually or rerun with `MANAGED_NODEGROUP=enable`.

EC2 stop by ID fails with InvalidInstanceID.NotFound

The instance ID does not exist in the supplied `REGION`. Verify that the ID is correct, that `REGION` matches the instance's region exactly \(for example `us-east-1` vs `us-east-2`\), and that the AWS account used by the credentials is the account that owns the instance.

EC2 stop by ID runs but the workload does not recover

The fault completed successfully but the application is still degraded. Check whether the load balancer health check has rebound to the recovered instance; whether the workload requires a manual reconciliation step after a host returns; or whether a dependent service \(database, cache, message broker\) needs to be restarted. Application-layer recovery is independent of the EC2 instance state.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [EC2 stop by tag](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-stop-by-tag.md): Stop EC2 instances selected by tag instead of by ID.
- [EC2 process kill](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-process-kill.md): Kill a specific process inside an EC2 instance without stopping the host.
- [SSM chaos by ID](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ssm/ssm-chaos-by-id.md): Inject CPU, memory, or IO stress inside an EC2 instance via AWS Systems Manager.

| [Previous EC2 Process Kill](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-process-kill.md) | [Next EC2 Stop by Tag](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-stop-by-tag.md) |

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

 --instance-ids <instance-id-1> <instance-id-2> \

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

EC2 stop by ID stops one or more EC2 instances identified by their instance IDs for a configurable duration and then starts them again. Only the listed instances are affected; other instances in the same account or region keep running normally. When the fault ends, the chaos pod issues a start call and waits for each instance to return to the `running` state.

Use EC2 stop by ID to test how a workload behaves when one or more EC2 instances disappear: replicas served by other instances absorb the load, an auto-scaling group provisions a replacement, an instance behind a load balancer is taken out of rotation, or a stateful service has to recover from a host going away.

Property

Value

**Fault ID**

`ec2-stop-by-id`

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