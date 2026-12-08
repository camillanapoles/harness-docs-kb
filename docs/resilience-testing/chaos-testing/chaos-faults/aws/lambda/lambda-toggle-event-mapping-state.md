---
title: "lambda-toggle-event-mapping-state"
path: /resilience-testing/chaos-testing/chaos-faults/aws/lambda/lambda-toggle-event-mapping-state.md
depth: 5
in_degree: 4
out_degree: 11
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Event backlog handling:** When the mapping is disabled, do events accumulate in the source \(SQS queue depth grows, Kinesis records age\) without loss?
- **Drain behaviour:** When the mapping is re-enabled, does the function drain the backlog within the expected window?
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

Configure the following tunables when you add Lambda toggle event mapping state to an experiment in Chaos Studio.

**Required**

Tunable

Description

Default

`FUNCTION_NAME`

Name of the target Lambda function.

`REGION`

AWS region where the Lambda function is deployed.

`EVENT_UUIDS`

Comma-separated list of event source mapping UUIDs to toggle. Use `aws lambda list-event-source-mappings` to enumerate them.

**Chaos**

`TOTAL_CHAOS_DURATION`

Duration of the fault in seconds.

`30`

`CHAOS_INTERVAL`

Delay in seconds between successive iterations when running for more than one cycle.

`SEQUENCE`

Order in which multiple mappings are toggled: `parallel` toggles them all at once; `serial` toggles them one at a time.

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

The fault disables each event source mapping in `EVENT_UUIDS` by setting its `Enabled` flag to `false`, waits for `TOTAL_CHAOS_DURATION` seconds, then re-enables each mapping.
- The Lambda function stops receiving new events from the toggled mappings.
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

While the experiment is running, confirm the mappings are disabled and then re-enabled:
1. Inspect event source mapping state.
`State` should report `Disabled` or `Disabling` during the chaos window and return to `Enabled` afterwards.
2. Check source backlog. For SQS:
The depth should grow during the chaos window and drain after recovery.
3. Check Lambda invocations.
Invocations from the affected source should drop to zero during the chaos window.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The chaos pod re-enables each toggled mapping.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio also triggers the re-enable call.
- **Manual recovery:** If the fault exits before re-enable, run `aws lambda update-event-source-mapping --uuid <uuid> --enabled --region <region>` for each affected UUID.
- **Workload recovery:** Backlog drains at the function's normal throughput rate; consider scaling up after a long chaos window.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Disable vs delete:** The mapping persists; only its `Enabled` flag is toggled. Use [Lambda delete event source mapping](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/lambda/lambda-delete-event-source-mapping.md) to test mapping recreation behaviour.
- **Source-side TTL:** Sources with a retention window shorter than the chaos duration \(for example Kinesis streams with a low retention\) may drop events permanently.
- **State transitions are not instant:** AWS reports `Disabling` / `Enabling` for a short period before the final state. Treat the metric pause as the source of truth for "really disabled".
- **Cross-region targeting:** A single experiment targets one region \(the value of `REGION`\).
* * *

## TroubleshootingDirect link to heading(troubleshooting)

Lambda toggle event mapping state fails with AccessDeniedException

The credentials supplied to the chaos pod do not have the required Lambda permissions. Confirm the IAM policy attached to the user, role, or IRSA service account includes `lambda:GetEventSourceMapping` and `lambda:UpdateEventSourceMapping`. Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the actions each fault needs.

EVENT\_UUIDS not found

The UUIDs in `EVENT_UUIDS` must belong to the function specified in `FUNCTION_NAME` and exist in `REGION`. Enumerate the current mappings with `aws lambda list-event-source-mappings --function-name <function-name> --region <region>` and copy the UUID values into `EVENT_UUIDS`.

Mapping reports Enabled but no invocations occur

After re-enable, AWS may report `Enabling` for a short transition. Wait a minute and re-check the `State`. If invocations still do not resume, confirm the source itself is delivering records \(queue not empty, stream has shards with records, topic has unconsumed offsets\).

Function did not drain the backlog after recovery

Lambda concurrency limits or reserved concurrency may cap drain throughput. Check the function's concurrency configuration, raise reserved concurrency temporarily, or accept a longer drain window.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [Lambda delete event source mapping](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/lambda/lambda-delete-event-source-mapping.md): Delete mappings instead of toggling them.
- [Lambda update function memory](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/lambda/lambda-update-function-memory.md): Test function behaviour under tightened memory.
- [Lambda update function timeout](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/lambda/lambda-update-function-timeout.md): Test function behaviour under tightened timeout.

| [Previous Lambda Modify Response Body](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/lambda/lambda-modify-response-body.md) | [Next Lambda Update Function Memory](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/lambda/lambda-update-function-memory.md) |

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
    "lambda:UpdateEventSourceMapping"
   ],
   "Resource": "*"
  }
 ]
}
```
```bash
aws lambda get-event-source-mapping --uuid <uuid> --region <region>
```
```bash
aws sqs get-queue-attributes --region <region> --queue-url <url> \

 --attribute-names ApproximateNumberOfMessages
```
```bash
aws cloudwatch get-metric-statistics --region <region> \

 --namespace AWS/Lambda --metric-name Invocations \

 --dimensions Name=FunctionName,Value=<name> \

 --start-time <iso> --end-time <iso> \

 --period 60 --statistics Sum
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Lambda toggle event mapping state disables one or more event source mappings \(identified by UUIDs in `EVENT_UUIDS`\) on a target Lambda function \(`FUNCTION_NAME` in `REGION`\) for `TOTAL_CHAOS_DURATION` seconds, then re-enables them. Unlike [Lambda delete event source mapping](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/lambda/lambda-delete-event-source-mapping.md), the mapping is not destroyed; its `Enabled` flag is flipped to `false` and back.

Use Lambda toggle event mapping state to test how an event-driven Lambda workload behaves when its source \(SQS queue, Kinesis stream, DynamoDB Stream, Kafka topic, MSK cluster, MQ broker\) stops delivering events: whether the source backlogs without loss, whether monitoring detects the gap, and whether the function drains the backlog cleanly once the mapping is re-enabled.

Property

Value

**Fault ID**

`lambda-toggle-event-mapping-state`

**Target**

Lambda event source mappings

**Failure type**

Configuration

**Chaos infrastructure**

Kubernetes

**Supported environments**

All

**Reversible**

Yes. The fault reenables the mappings when it ends.