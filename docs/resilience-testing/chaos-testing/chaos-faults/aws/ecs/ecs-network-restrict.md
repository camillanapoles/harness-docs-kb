---
title: "ecs-network-restrict"
path: /resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-network-restrict.md
depth: 5
in_degree: 4
out_degree: 12
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Dependency unavailability:** When egress to a database, cache, or third-party API is blocked, does the application fail fast with a clear error, or does it hang and burn threads?
- **Inbound peer restriction:** When inbound traffic from a specific peer \(a known canary or a sibling service\) is blocked, do retries and circuit breakers behave correctly?
- **Security-group misconfiguration:** Does monitoring detect a "service unreachable" condition fast enough, and does the runbook to find and fix the offending rule still work?
- **Cross-AZ traffic restriction:** When the rule blocks an entire CIDR \(for example a peer subnet\), do AZ-local replicas continue to serve, and does traffic reroute appropriately?
- **Removed default rule:** When an essential rule \(for example outbound 443\) is temporarily removed, does the workload's behaviour confirm the rule is required \(so it is documented\), or does the workload still work \(indicating the rule is unnecessary\)?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **Target ECS services:** Every service named in `SERVICE_NAMES` exists in `CLUSTER_NAME` within `REGION` and uses `awsvpc` networking \(so it has its own ENI and security group\). The fault is meaningful only when the service has at least one security group attached.
- **No essential cross-account rule:** The IP, port, and direction you choose to chaos must not be required by the chaos infrastructure to reach the service \(otherwise verification is impossible\).

### PermissionsDirect link to heading(permissions)

The IAM principal the fault authenticates as needs the following AWS actions.
- `ecs:*` actions are used to resolve services and tasks to the underlying ENI and security group.
- `ec2:DescribeSecurityGroups` and `ec2:DescribeNetworkInterfaces` are used to inspect the current rule set.
- `ec2:AuthorizeSecurityGroup*` and `ec2:RevokeSecurityGroup*` drive the fault \(the pair used depends on `RULE_TYPE` and `RULE_MODE`\).

Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the combined permissions that cover every AWS fault.

### AuthenticationDirect link to heading(authentication)

The fault authenticates with a Harness file secret in `AWS_AUTHENTICATION_SECRET`, an IAM role for the chaos service account \(IRSA\), or a role in `ASSUME_ROLE_ARN`. Go to [AWS fault authentication](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/authentication.md) to set one up.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add ECS network restrict to an experiment in Chaos Studio.

**Required**

Tunable

Description

Default

`CLUSTER_NAME`

Name of the target ECS cluster.

`SERVICE_NAMES`

Comma-separated list of ECS service names to apply the rule change to.

`REGION`

AWS region that hosts the ECS cluster \(for example `us-east-1`\).

**Rule parameters**

`IP_ADDRESS`

Target IP address or CIDR for the rule \(for example `203.0.113.10/32` or `10.0.0.0/16`\).

`""`

`PROTOCOL`

Network protocol the rule applies to \(`tcp`, `udp`, or `icmp`\).

`tcp`

`FROM_PORT`

Lower bound of the port range.

`80`

`TO_PORT`

Upper bound of the port range.

`RULE_TYPE`

Direction the rule applies to: `inbound` \(ingress\) or `outbound` \(egress\).

`outbound`

`RULE_MODE`

Whether to add or remove the rule for the duration of the fault: `add` introduces the rule, `remove` removes an existing matching rule.

`remove`

**Chaos**

`TOTAL_CHAOS_DURATION`

Duration of the fault in seconds. The rule change is held for this period before being reversed.

`30`

`CHAOS_INTERVAL`

Delay in seconds between successive iterations when running for more than one cycle.

`SEQUENCE`

Order in which multiple services are mutated: `parallel` applies the rule to all security groups at once; `serial` applies one at a time.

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

The fault resolves the security groups attached to every service in `SERVICE_NAMES`, calls `AuthorizeSecurityGroup*` \(when `RULE_MODE=add`\) or `RevokeSecurityGroup*` \(when `RULE_MODE=remove`\) with the supplied IP, protocol, and port range, waits for `TOTAL_CHAOS_DURATION` seconds, then reverses the call so the original rule set is restored.
- The security group's rule set changes immediately; new traffic that matches the changed rule is allowed or blocked from that moment onward.
- Existing connections are not torn down by the security-group change \(security groups are stateful and existing flows are tracked\). Only new flows after the change are affected.
- Application logs show connection-refused, connection-reset, or timeout errors for new connections in the affected direction and port range.
- CloudWatch VPC flow logs \(if enabled\) record `REJECT` actions for the dropped flows.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Application reachability:** Use a [command probe](../../../../../resilience-testing/chaos-testing/probes/command-probe.md) that runs `curl` or `nc` from a peer in `IP_ADDRESS` to the service's port and asserts the call fails during the fault.
- **Application errors:** Use a [Prometheus probe](../../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on application-layer error counters \(HTTP 5xx, gRPC `UNAVAILABLE`, custom retry counters\) to confirm the workload reacted appropriately.
- **VPC flow logs:** Use a command probe that queries CloudWatch Logs Insights against the VPC flow log group for `REJECT` records on the chosen IP and port.
- **Security group rule presence:** Use a command probe that runs `aws ec2 describe-security-groups` and asserts the rule is present \(`add`\) or absent \(`remove`\) during the chaos window.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the rule is applied and then reversed:
1. Inspect the security group rule set.
The output should change as expected during the chaos window and return to baseline afterwards.
2. Probe reachability from a peer.
Run this from a peer that matches `IP_ADDRESS`; expect the connection to fail when `RULE_MODE=remove` \(or to succeed in a controlled way when `RULE_MODE=add` and the original rule denied the traffic\).
3. Inspect application logs. ECS task logs in CloudWatch should show connection failures only during the chaos window and recover when the rule is reversed.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The chaos pod calls the inverse `AuthorizeSecurityGroup*` or `RevokeSecurityGroup*` to return the security group to its pre-fault state.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio triggers the same reversal.
- **Manual recovery:** If the fault exits before reversal \(for example a permission error mid-experiment\), inspect the security group and reverse the change manually. The original rule's protocol, port range, and IP/CIDR are echoed in the chaos pod logs.
- **Stateful connections:** Already-established TCP connections survive the rule change because security groups are stateful; only the application's reaction to lost service is affected.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **No effect on already-open connections:** Security groups are stateful; the rule change affects only new flows. To break existing connections, combine with a network-loss fault.
- `bridge`**/**`host`**networking is unsupported:** The fault requires `awsvpc` so that each task has its own ENI and security group.
- **NACLs are not modified:** The fault changes security groups only. Network ACLs \(which are stateless and operate at the subnet level\) are unaffected.
- **Rule must be reversible:** When `RULE_MODE=remove`, the rule must exist at the start of the experiment. When `RULE_MODE=add`, the rule must not already exist \(otherwise the API call fails\).
- **Cross-region targeting:** A single experiment targets one region \(the value of `REGION`\).
* * *

## TroubleshootingDirect link to heading(troubleshooting)

ECS network restrict fails with InvalidParameterValue duplicate rule

When `RULE_MODE=add` and the chosen IP/protocol/port range already matches an existing rule, the `AuthorizeSecurityGroup*` call returns a duplicate-rule error and the fault fails. Either choose a different IP/port combination that is not already authorized, or use `RULE_MODE=remove` against the existing rule. You can inspect the current rules with `aws ec2 describe-security-groups`.

ECS network restrict reports rule does not exist

When `RULE_MODE=remove` and no existing rule matches the exact IP, protocol, and port range, the `RevokeSecurityGroup*` call fails. The fault matches on exact tuple, so `tcp 80-80 from 10.0.0.0/16` and `tcp 80-80 from 10.0.0.0/24` are different rules. Inspect the current rule set with `aws ec2 describe-security-groups` and supply matching values.

Application keeps serving traffic during the chaos window

The most common causes are: existing connections were already open and security groups are stateful \(no impact on existing flows\); the application has long-lived keep-alive connections that span the chaos window; the traffic is reaching the service via a different security group \(multiple SGs can be attached to the ENI\); or the destination IP does not match `IP_ADDRESS` exactly. Combine with a connection-drain fault or choose a stricter rule scope.

Security group rule is not restored after the chaos window

The fault reverses the rule change automatically. If the security group is in an unexpected state, the most common cause is a permission failure on the reverse call \(revoke when the chaos call added, or authorize when the chaos call removed\). Inspect the chaos pod logs for the failed call and apply the inverse change manually. The chaos pod logs include the exact `ip-permissions` payload.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [EC2 network latency](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-network-latency.md): Inject latency rather than restrict a rule.
- [EC2 network loss](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-network-loss.md): Drop packets to specific destinations.
- [Resource access restrict](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/networking/resource-access-restrict.md): Restrict IAM access to a resource rather than network access.

| [Previous ECS Invalid Container Image](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-invalid-container-image.md) | [Next ECS Task Scale](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-task-scale.md) |

Last updated 12 days ago

Was this helpful?
```
{
 "Version": "2012-10-17",
 "Statement": [
  {
   "Effect": "Allow",
   "Action": [
    "ecs:DescribeServices",
    "ecs:DescribeTasks",
    "ecs:ListTasks"
   ],
   "Resource": "*"
  },
  {
   "Effect": "Allow",
   "Action": [
    "ec2:DescribeSecurityGroups",
    "ec2:DescribeNetworkInterfaces",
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

 --query "SecurityGroups[].IpPermissions"
```
```bash
nc -vz -w 5 <service-endpoint> <port>
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

ECS network restrict modifies the security group of one or more ECS services to add or remove a network rule for a configurable duration. The rule is scoped to an `IP_ADDRESS` \(or CIDR\), `PROTOCOL`, and `FROM_PORT`/`TO_PORT` range, and applied either as `inbound` or `outbound`. When the fault ends, the rule is reversed so the security group returns to its pre-fault state.

Use ECS network restrict to test how an ECS workload behaves when network access is partially restricted: when egress to a critical dependency is blocked, when inbound traffic from a specific peer is denied, or when a security-group misconfiguration takes a service partly off the network. It is also useful to validate observability and runbooks around "service unreachable" alarms.

Property

Value

**Fault ID**

`ecs-network-restrict`

**Target**

ECS services

**Failure type**

Network

**Chaos infrastructure**

Kubernetes

**Supported environments**

All except Services without `awsvpc` \(`bridge`/`host`/`none`\)

**Reversible**

Yes. The fault reverses its security group change when it ends.