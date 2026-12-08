---
title: "lambda-delete-event-source-mapping"
path: /resilience-testing/chaos-testing/chaos-faults/aws/lambda/lambda-delete-event-source-mapping.md
depth: 5
in_degree: 4
out_degree: 12
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Event backlog handling:** When the mapping is deleted, do events accumulate in the source \(SQS queue depth grows, Kinesis records age\) without loss?
- **Recovery on reattach:** When the mapping is recreated, does the function drain the backlog within the expected window?
- **Monitoring fidelity:** Do CloudWatch alarms on iterator age, queue depth, or "no invocations" fire within the SLA?
- **Downstream impact:** Do consumers downstream of the Lambda function detect the gap and degrade gracefully?
- **Idempotency:** When the function eventually processes the backlog, are messages handled idempotently?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **Target Lambda function:** `FUNCTION_NAME` exists in `REGION` and is in the `Active` state.
- **Event source mappings:** Each UUID in `EVENT_UUIDS` is currently attached to the function and in the `Enabled` state.

### PermissionsDirect link to heading(permissions)

The IAM principal the fault authenticates as needs the following AWS actions.

Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the combined permissions that cover every AWS fault.

### AuthenticationDirect link to heading(authentication)

The fault authenticates with a Harness file secret in `AWS_AUTHENTICATION_SECRET`, an IAM role for the chaos service account \(IRSA\), or a role in `ASSUME_ROLE_ARN`. Go to [AWS fault authentication](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/authentication.md) to set one up.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add Lambda delete event source mapping to an experiment in Chaos Studio.

**Required**

Tunable

Description

Default

`FUNCTION_NAME`

Name of the target Lambda function.

`REGION`

AWS region where the Lambda function is deployed.

`EVENT_UUIDS`

Comma-separated list of event source mapping UUIDs to delete. Use `aws lambda list-event-source-mappings` to enumerate them.

**Chaos**

`TOTAL_CHAOS_DURATION`

Duration of the fault in seconds.

`30`

`SEQUENCE`

Order in which multiple mappings are deleted: `parallel` deletes them all at once; `serial` deletes them one at a time.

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

The fault reads the current configuration of each event source mapping in `EVENT_UUIDS`, deletes the mappings, waits for `TOTAL_CHAOS_DURATION` seconds, then recreates the mappings with their original configuration.
- The Lambda function stops receiving new events from the deleted mappings.
- Events accumulate in the source: SQS queue depth grows, Kinesis records age increases, DynamoDB Stream iterator age rises.
- CloudWatch Lambda invocation metrics drop to zero for the affected event source.
- Downstream consumers of the Lambda output see a gap or backlog.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Source queue depth:** Use a [Prometheus probe](../../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on `aws_sqs_approximate_number_of_messages_visible` \(SQS\) or equivalent.
- **Iterator age:** Use a Prometheus probe on `aws_kinesis_get_records_iterator_age_milliseconds` \(Kinesis/DynamoDB Streams\).
- **Lambda invocation rate:** Use a Prometheus probe on `aws_lambda_invocations_sum` and assert it drops during the chaos window.
- **Downstream availability:** Use an [HTTP probe](../../../../../resilience-testing/chaos-testing/probes/http-probe.md) on the user-visible endpoint.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the mapping is deleted and then recreated:
1. List event source mappings.
During the fault the deleted UUIDs should not be listed; after recovery they should be back with the original configuration.
2. Check source backlog. For SQS:
The depth should grow during the chaos window.
3. Verify recovery. After the chaos window, queue depth should drain back toward baseline; iterator age should fall.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its own change when it ends, but not everything it disrupted. Observe the following cases:
- **End of duration:** The chaos pod recreates each deleted mapping with the original configuration.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio also triggers the recreate call.
- **Manual recovery:** If the fault exits before recreate, recreate each mapping with `aws lambda create-event-source-mapping --function-name <name> --event-source-arn <arn> ...` using the original parameters \(recorded in the chaos pod logs\).
- **Workload recovery:** Backlog drains at the function's normal throughput rate; consider scaling up after a long chaos window.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **UUIDs change on recreate:** When the chaos pod recreates a mapping, AWS assigns a new UUID. Automation that pins to the original UUID needs to refresh.
- **Concurrency and batch settings preserved:** The fault captures and restores the original configuration, but custom changes made externally during the chaos window are overwritten.
- **Source-side TTL:** Sources with a retention window shorter than the chaos duration \(for example Kinesis streams with a low retention\) may drop events permanently.
- **Cross-region targeting:** A single experiment targets one region \(the value of `REGION`\).
* * *

## TroubleshootingDirect link to heading(troubleshooting)

Lambda delete event source mapping fails with AccessDeniedException

The credentials supplied to the chaos pod do not have the required Lambda permissions. Confirm the IAM policy attached to the user, role, or IRSA service account includes `lambda:GetEventSourceMapping`, `lambda:CreateEventSourceMapping`, `lambda:DeleteEventSourceMapping`, and `lambda:UpdateEventSourceMapping`. Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the actions each fault needs.

EVENT\_UUIDS not found

The UUIDs in `EVENT_UUIDS` must belong to the function specified in `FUNCTION_NAME` and exist in `REGION`. Enumerate the current mappings with `aws lambda list-event-source-mappings --function-name <function-name> --region <region>` and copy the UUID values into `EVENT_UUIDS`.

Recreated mapping has different settings

The fault captures the original mapping configuration before deletion and restores it. If a setting like batch size, maximum batching window, or filter criteria was changed externally during the chaos window, the restore overwrites it. Coordinate the experiment with any other automation that may modify event source mappings.

Function does not drain the backlog after recovery

Lambda concurrency limits or reserved concurrency may cap drain throughput. Check the function's concurrency configuration, raise reserved concurrency temporarily, or accept a longer drain window.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [Lambda toggle event mapping state](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/lambda/lambda-toggle-event-mapping-state.md): Disable mappings without deleting them.
- [Lambda update function memory](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/lambda/lambda-update-function-memory.md): Test function behaviour under tightened memory.
- [Lambda update function timeout](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/lambda/lambda-update-function-timeout.md): Test function behaviour under tightened timeout.

| [Previous Lambda Block TCP Connection](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/lambda/lambda-block-tcp-connection.md) | [Next Lambda Delete Function Concurrency](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/lambda/lambda-delete-function-concurrency.md) |

Last updated 12 days ago

Was this helpful?
```
{
 "Version": "2012-10-17",
 "Statement": [
  {
   "Effect": "Allow",
   "Action": [
    "lambda:GetFunction",
    "lambda:GetEventSourceMapping",
    "lambda:ListEventSourceMappings",
    "lambda:CreateEventSourceMapping",
    "lambda:DeleteEventSourceMapping",
    "lambda:UpdateEventSourceMapping"
   ],
   "Resource": "*"
  }
 ]
}
```
```bash
aws lambda list-event-source-mappings \

 --region <region> \

 --function-name <name>
```
```bash
aws sqs get-queue-attributes --region <region> --queue-url <url> \

 --attribute-names ApproximateNumberOfMessages
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Lambda delete event source mapping deletes one or more event source mappings \(identified by UUIDs in `EVENT_UUIDS`\) on a target Lambda function \(`FUNCTION_NAME` in `REGION`\) for `TOTAL_CHAOS_DURATION` seconds, then recreates the mappings with the original configuration.

Use Lambda delete event source mapping to test how an event-driven Lambda workload behaves when its event source \(SQS queue, Kinesis stream, DynamoDB Stream, Kafka topic, MSK cluster, MQ broker\) is disconnected: whether events back up in the source, whether dead-letter and retry policies behave correctly, and whether monitoring detects the disconnection within the SLA.

Property

Value

**Fault ID**

`lambda-delete-event-source-mapping`

**Target**

Lambda event source mappings

**Failure type**

Configuration

**Chaos infrastructure**

Kubernetes

**Supported environments**

All

**Reversible**

Partial. The fault recreates the mappings with their original configuration, but the new mappings get new UUIDs.