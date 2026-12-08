---
title: "generic-experiment-template"
path: /resilience-testing/chaos-testing/chaos-faults/aws/fis/generic-experiment-template.md
depth: 5
in_degree: 2
out_degree: 11
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Wrap an existing FIS template:** Drive an existing FIS experiment template from Chaos Studio so you can attach probes, hypothesis criteria, and reports.
- **Mix-and-match faults:** Combine an AWS-native FIS action \(for example `aws:ec2:reboot-instances`\) with Harness-native Kubernetes faults in a single chaos experiment.
- **Centralized reporting:** Surface FIS results alongside every other Harness chaos run in the Harness dashboards.
- **Reusable templates:** Maintain FIS templates as configuration and trigger them from Harness without rebuilding them.
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **FIS experiment template:** `EXPERIMENT_TEMPLATE_ID` exists in `REGION` and points to a working template with its own actions, targets, and execution role.
- **FIS execution role:** The FIS template references an IAM role that AWS FIS can assume to perform the actions inside the template.
- **AWS Fault Injection Service available:** FIS is supported in `REGION` and your account is opted in to use the actions referenced by the template.

### PermissionsDirect link to heading(permissions)

The IAM principal the fault authenticates as needs the following AWS actions. The FIS execution role referenced by the template needs additional permissions specific to the actions in the template.

Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the combined permissions that cover every AWS fault.

### AuthenticationDirect link to heading(authentication)

The fault authenticates with a Harness file secret in `AWS_AUTHENTICATION_SECRET`, an IAM role for the chaos service account \(IRSA\), or a role in `ASSUME_ROLE_ARN`. Go to [AWS fault authentication](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/authentication.md) to set one up.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add the generic FIS experiment template to an experiment in Chaos Studio.

**Required**

Tunable

Description

Default

`EXPERIMENT_TEMPLATE_ID`

ID of the FIS experiment template to start.

`REGION`

AWS region where the FIS template exists and the experiment runs.

**Chaos**

`TOTAL_CHAOS_DURATION`

Duration of the fault in seconds \(passed to the FIS experiment where applicable\).

`30`

`CHAOS_INTERVAL`

Delay in seconds between successive iterations when running for more than one cycle.

`TASK_REPLICA_AFFECTED_PERC`

Percentage of task replicas to affect \(only used when the underlying FIS template references replica-based targets\).

`100`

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

The fault starts the FIS experiment template identified by `EXPERIMENT_TEMPLATE_ID` in `REGION`, waits for the experiment to complete \(subject to `TOTAL_CHAOS_DURATION` and any stop conditions defined inside the template\), then reports the FIS experiment outcome back to Chaos Studio.
- The FIS experiment moves to `running`; the actions defined inside the template execute according to FIS scheduling.
- Targets selected by the template \(EC2 instances, EBS volumes, RDS clusters, ECS tasks, network paths, and so on\) experience the action described by the template.
- CloudWatch metrics for the targeted AWS service reflect the action; FIS provides per-action status in the experiment record.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) appropriate to the action inside the FIS template:
- **End-to-end availability:** Use an [HTTP probe](../../../../../resilience-testing/chaos-testing/probes/http-probe.md) on the user-visible endpoint.
- **Service-specific metrics:** Use a [Prometheus probe](../../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on metrics specific to the affected service \(for example RDS connection count, ECS service desired count, EBS read/write throughput\).
- **CloudWatch alarms:** If the FIS template defines stop-condition alarms, monitor the same alarms from Harness so you can correlate the early-termination cause.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, monitor FIS directly:
1. Inspect the FIS experiment.
Status moves `pending` → `initiating` → `running` → `completed` \(or `stopped`\). The `actions` field reports per-action state and error messages.
2. Verify the action took effect. The exact verification depends on the template; for example, for a reboot-instances template, confirm the EC2 instance state transitions through `stopping` and back to `running`.
3. Confirm cleanup. FIS automatically reverses reversible actions \(pause-IO, blackhole, throttle\) at the end of the action duration; non-reversible actions \(terminate-instance, delete-resource\) remain.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its own change when it ends, but not everything it disrupted. Observe the following cases:
- **End of duration:** FIS marks the experiment complete; reversible actions are undone automatically by the FIS service.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio also stops the FIS experiment.
- **Manual recovery:** If the FIS experiment is stuck, run `aws fis stop-experiment --id <id> --region <region>` to terminate it.
- **Workload recovery:** Depends on the action inside the template. For non-reversible actions, follow your standard recovery playbook \(replace terminated instances, recreate deleted resources\).
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Template must pre-exist:** The fault starts an existing FIS template; it does not create or modify templates. Use AWS console / IaC to maintain the templates.
- **Region scoping:** A single experiment targets one `REGION`; the template itself can only target resources reachable inside that region's FIS scope.
- **Action availability:** Different FIS actions are available in different regions; the fault inherits whatever FIS supports.
- **Stop conditions:** Stop conditions defined inside the FIS template still apply; a CloudWatch alarm tied to the template can terminate the experiment early.
- **Cross-account targeting:** Use `ASSUME_ROLE_ARN` to run an FIS template in a different account.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

Generic FIS experiment template fails with AccessDeniedException

The credentials supplied to the chaos pod do not have the required FIS permissions. Confirm the IAM policy attached to the user, role, or IRSA service account includes `fis:GetExperimentTemplate`, `fis:StartExperiment`, `fis:GetExperiment`, `fis:StopExperiment`, and `iam:PassRole`. The FIS template's own execution role needs the service-specific permissions for the actions inside the template. Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the actions each fault needs.

EXPERIMENT\_TEMPLATE\_ID not found

Confirm the template exists in `REGION` and is visible to the principal used by the chaos pod. Run `aws fis list-experiment-templates --region <region>` to enumerate templates, and copy the ID exactly into `EXPERIMENT_TEMPLATE_ID`.

FIS experiment ends quickly with the wrong outcome

Inspect the FIS experiment in the AWS console for stop-condition triggers or per-action errors. A CloudWatch alarm referenced as a stop condition in the template may have been in `ALARM` state at start, which causes FIS to abort immediately. Either clear the alarm or remove it from the template's stop conditions.

The FIS template's role cannot be assumed by FIS

The execution role referenced by the FIS template must trust the FIS service principal \(`fis.amazonaws.com`\). Update the role's trust policy to include a statement that allows `sts:AssumeRole` from `fis.amazonaws.com`.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [DynamoDB replication pause](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/dynamodb/dynamodb-replication-pause.md): Pause global-table replication via FIS.
- [AWS chaos faults](../../../../../resilience-testing/chaos-testing/chaos-faults/aws.md): Browse the full catalog of AWS faults.

| [Previous FIS](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/fis.md) | [Next Azure](../../../../../resilience-testing/chaos-testing/chaos-faults/azure.md) |

Last updated 12 days ago

Was this helpful?
```
{
 "Version": "2012-10-17",
 "Statement": [
  {
   "Effect": "Allow",
   "Action": [
    "fis:GetExperimentTemplate",
    "fis:ListExperimentTemplates",
    "fis:StartExperiment",
    "fis:StopExperiment",
    "fis:GetExperiment",
    "fis:ListExperiments",
    "fis:TagResource",
    "iam:PassRole"
   ],
   "Resource": "*"
  }
 ]
}
```
```bash
aws fis list-experiments --region <region>
aws fis get-experiment --region <region> --id <experiment-id>
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Generic FIS experiment template starts a pre-existing AWS Fault Injection Service \(FIS\) experiment template \(identified by `EXPERIMENT_TEMPLATE_ID` in `REGION`\) for `TOTAL_CHAOS_DURATION` seconds. Use the fault to fold a native AWS-managed FIS scenario \(EC2 reboot, EBS pause IO, RDS reboot, ECS task stop, network blackhole, and many more\) into a Harness chaos experiment so you can apply Harness probes, attach SLOs, and report on the result alongside non-AWS faults.

Use the fault when AWS already provides the exact action or scenario you need through FIS, and you want a single Harness experiment that orchestrates both AWS-native faults and Harness-native faults end to end.

Property

Value

**Fault ID**

`generic-experiment-template`

**Target**

Resources in an AWS FIS experiment template

**Failure type**

State

**Chaos infrastructure**

Kubernetes

**Supported environments**

All

**Reversible**

Partial. Whether the change is reverted depends on the FIS actions in the template.