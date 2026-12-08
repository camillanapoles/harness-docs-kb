---
title: "dynamodb-replication-pause"
path: /resilience-testing/chaos-testing/chaos-faults/aws/dynamodb/dynamodb-replication-pause.md
depth: 5
in_degree: 3
out_degree: 12
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Replication lag tolerance:** Does your application's eventual-consistency model gracefully tolerate a temporary increase in replication lag?
- **Monitoring fidelity:** Do CloudWatch alarms on `ReplicationLatency` \(or your own application lag metric\) fire within the SLA?
- **Cross-region read safety:** Do replica-region reads still serve consistent data for application-level read patterns, or do clients need to fall back to the primary region?
- **Failover decisioning:** Does any cross-region failover automation correctly avoid false positives during a temporary replication pause?
- **Recovery:** When replication resumes, does the table catch up within the expected window without operator intervention?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **Global tables:** Every entry in `TABLE_NAMES` is a DynamoDB global table with at least two replicas across regions.
- **AWS Fault Injection Service available:** FIS is supported in `REGION` and your account is opted in to use the `aws:dynamodb:global-table-pause-replication` action.
- **FIS execution role:** A pre-existing IAM role at `FIS_ROLE_ARN` that FIS can assume, with permission to call the DynamoDB pause/resume replication actions on the target tables.
- **FIS account:** `FIS_ACCOUNT_ID` is the AWS account ID where the FIS experiment runs.
- **Optional stop conditions:** Define CloudWatch alarms in `STOP_CONDITION_CLOUDWATCH_ALARMS` to terminate the FIS experiment early when application-level guardrails breach.

### PermissionsDirect link to heading(permissions)

The fault uses two IAM identities:
1. The chaos pod's principal \(the credentials mounted from the Harness Secret Manager file secret, the IRSA role on the chaos service account, or the role assumed via `ASSUME_ROLE_ARN`\) needs the permissions below to drive the FIS experiment.
2. The FIS execution role at `FIS_ROLE_ARN` needs DynamoDB permissions for the pause/resume action; AWS publishes the exact permission set for the `aws:dynamodb:global-table-pause-replication` action.

Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the combined permissions that cover every AWS fault.

### AuthenticationDirect link to heading(authentication)

The fault authenticates with a Harness file secret in `AWS_AUTHENTICATION_SECRET`, an IAM role for the chaos service account \(IRSA\), or a role in `ASSUME_ROLE_ARN`. Go to [AWS fault authentication](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/authentication.md) to set one up.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add DynamoDB replication pause to an experiment in Chaos Studio.

**Required**

Tunable

Description

Default

`TABLE_NAMES`

Comma-separated list of DynamoDB global table names whose replication should be paused.

`REGION`

AWS region where the FIS experiment runs.

`FIS_ROLE_ARN`

ARN of the pre-existing IAM role that AWS FIS assumes to perform the replication pause action.

`FIS_ACCOUNT_ID`

AWS account ID under which the FIS experiment runs.

**Chaos**

`TOTAL_CHAOS_DURATION`

Duration of the fault in seconds \(passed to the FIS experiment as the action duration\).

`30`

`CHAOS_INTERVAL`

Delay in seconds between successive iterations when running for more than one cycle.

`COUNT`

Number of tables to affect when more than one is listed. Use `0` to affect every table.

`0`

`STOP_CONDITION_CLOUDWATCH_ALARMS`

Comma-separated list of CloudWatch alarm ARNs that terminate the FIS experiment early when any alarm enters `ALARM` state.

`""`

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

The fault creates an AWS FIS experiment template that targets `TABLE_NAMES` with the `aws:dynamodb:global-table-pause-replication` action for `TOTAL_CHAOS_DURATION` seconds \(with optional `STOP_CONDITION_CLOUDWATCH_ALARMS`\), starts the experiment, waits for it to complete, then deletes the experiment template.
- Writes accepted by the primary region of each affected global table stop being propagated to replica regions for the duration of the experiment.
- CloudWatch metric `ReplicationLatency` for each affected replica rises sharply.
- Reads from replica regions return data that lags the primary region by an amount that grows over the chaos window.
- Application-level lag metrics \(last-update timestamp, version vector skew\) drift while the experiment runs.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Replication latency:** Use a [Prometheus probe](../../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on `aws_dynamodb_replication_latency` per replica region.
- **Application lag metrics:** Use a Prometheus probe on your own consistency-lag counter.
- **End-to-end correctness:** Use an [HTTP probe](../../../../../resilience-testing/chaos-testing/probes/http-probe.md) or [command probe](../../../../../resilience-testing/chaos-testing/probes/command-probe.md) that performs a write in one region and reads from another to assert lag stays inside the SLO.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the pause is active and then released:
1. Track the FIS experiment.
The FIS experiment should be `running` during the chaos window and `completed` afterwards.
2. Check replication latency.
Maximum should rise during the chaos window and return to baseline afterwards.
3. Verify replica catches up. Perform a write in the primary region, then read from each replica region. Within a few minutes after the experiment ends, the replica should return the latest write.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** FIS stops the action and DynamoDB resumes replication; the chaos pod deletes the FIS experiment template it created.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio also stops the FIS experiment.
- **Manual recovery:** If the FIS experiment is stuck, run `aws fis stop-experiment --id <id> --region <region>` to terminate it; AWS will resume replication automatically when the action stops.
- **Workload recovery:** Replica regions catch up at the natural replication rate; no operator action is required.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Action duration:** AWS FIS defines a minimum and maximum duration for the action; values outside that range are rejected.
- **Per-region:** A single experiment runs in one `REGION`; chain experiments to test multi-primary topologies.
- **FIS availability:** The fault depends on FIS being available in `REGION` and on the `aws:dynamodb:global-table-pause-replication` action being supported in that region.
- **Stop conditions:** When `STOP_CONDITION_CLOUDWATCH_ALARMS` is provided, an alarm transitioning to `ALARM` terminates the action; replication resumes early.
- **Cross-account targeting:** Use `ASSUME_ROLE_ARN` to run the FIS experiment in a different account.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

DynamoDB replication pause fails with AccessDeniedException

The credentials supplied to the chaos pod do not have the required FIS or DynamoDB permissions. Confirm the IAM policy attached to the user, role, or IRSA service account includes `fis:CreateExperimentTemplate`, `fis:StartExperiment`, `fis:GetExperiment`, `fis:StopExperiment`, `fis:DeleteExperimentTemplate`, `iam:PassRole`, `dynamodb:DescribeGlobalTable`, and `cloudwatch:DescribeAlarms`. Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the actions each fault needs.

FIS rejects the experiment template

Common causes are: `TABLE_NAMES` contains a table that is not a global table; `FIS_ROLE_ARN` lacks the permissions FIS needs to perform the action; `FIS_ACCOUNT_ID` does not match the account where the chaos pod credentials live; the region does not support the `aws:dynamodb:global-table-pause-replication` action. Cross-check each input against the AWS FIS documentation for this action.

FIS\_ROLE\_ARN cannot be assumed by FIS

The role's trust policy must allow the FIS service principal \(`fis.amazonaws.com`\) to assume it. Update the trust policy to include a statement that allows `sts:AssumeRole` from `fis.amazonaws.com`, and ensure the chaos pod's principal has `iam:PassRole` permission for `FIS_ROLE_ARN`.

Replication did not pause despite the experiment showing as running

Confirm that the tables in `TABLE_NAMES` are actually global tables with active replicas; non-global tables silently produce no effect. Inspect the FIS experiment in the AWS console for action-level errors and check the experiment's CloudWatch Logs.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [Generic FIS experiment template](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/fis/generic-experiment-template.md): Run any pre-built FIS experiment by template ID.
- [Lambda inject latency](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/lambda/lambda-inject-latency.md): Add latency to a Lambda function instead of pausing replication.

| [Previous DynamoDB](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/dynamodb.md) | [Next Networking](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/networking.md) |

Last updated 12 days ago

Was this helpful?
```
{
 "Version": "2012-10-17",
 "Statement": [
  {
   "Effect": "Allow",
   "Action": [
    "fis:CreateExperimentTemplate",
    "fis:DeleteExperimentTemplate",
    "fis:GetExperimentTemplate",
    "fis:UpdateExperimentTemplate",
    "fis:ListExperimentTemplates",
    "fis:StartExperiment",
    "fis:StopExperiment",
    "fis:GetExperiment",
    "fis:ListExperiments",
    "fis:TagResource",
    "iam:PassRole",
    "dynamodb:DescribeTable",
    "dynamodb:ListTables",
    "dynamodb:DescribeGlobalTable",
    "dynamodb:ListGlobalTables",
    "cloudwatch:DescribeAlarms"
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
```bash
aws cloudwatch get-metric-statistics --region <replica-region> \

 --namespace AWS/DynamoDB --metric-name ReplicationLatency \

 --dimensions Name=TableName,Value=<table> Name=ReceivingRegion,Value=<replica> \

 --start-time <iso> --end-time <iso> \

 --period 60 --statistics Maximum
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

DynamoDB replication pause pauses cross-region replication for the DynamoDB global tables listed in `TABLE_NAMES` for `TOTAL_CHAOS_DURATION` seconds by launching an [AWS Fault Injection Service \(FIS\)](https://docs.aws.amazon.com/fis/) experiment using the `aws:dynamodb:global-table-pause-replication` action. While replication is paused, writes accepted by the primary region are not propagated to the replica regions; once the FIS experiment ends, replication resumes and the table catches up.

Use DynamoDB replication pause to test how a multi-region workload built on DynamoDB global tables behaves when replication is briefly paused: whether the application tolerates eventual-consistency lag spikes, whether failover decisions are robust, and whether monitoring detects the replication gap within the SLA.

Property

Value

**Fault ID**

`dynamodb-replication-pause`

**Target**

DynamoDB global tables

**Failure type**

State

**Chaos infrastructure**

Kubernetes

**Supported environments**

All

**Reversible**

Yes. Replication resumes when the FIS experiment ends.