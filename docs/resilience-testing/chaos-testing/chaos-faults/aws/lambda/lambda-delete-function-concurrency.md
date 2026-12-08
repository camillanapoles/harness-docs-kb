---
title: "lambda-delete-function-concurrency"
path: /resilience-testing/chaos-testing/chaos-faults/aws/lambda/lambda-delete-function-concurrency.md
depth: 5
in_degree: 5
out_degree: 12
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Throttling exposure:** When the reservation disappears, does the function start receiving `TooManyRequestsException` from competing workloads in the same account?
- **Downstream impact:** Do consumers downstream of the Lambda function degrade gracefully when throughput drops?
- **Monitoring fidelity:** Do CloudWatch alarms on `Throttles` fire within the SLA?
- **Capacity planning:** Does the rest of the account have enough unreserved concurrency to absorb this function's traffic?
- **Recovery:** When the reservation is restored, does the function return to its previous throughput?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **Target Lambda function:** `FUNCTION_NAME` exists in `REGION` and has a non-zero reserved concurrency configured.

### PermissionsDirect link to heading(permissions)

The IAM principal the fault authenticates as needs the following AWS actions.

Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the combined permissions that cover every AWS fault.

### AuthenticationDirect link to heading(authentication)

The fault authenticates with a Harness file secret in `AWS_AUTHENTICATION_SECRET`, an IAM role for the chaos service account \(IRSA\), or a role in `ASSUME_ROLE_ARN`. Go to [AWS fault authentication](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/authentication.md) to set one up.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add Lambda delete function concurrency to an experiment in Chaos Studio.

**Required**

Tunable

Description

Default

`FUNCTION_NAME`

Name of the target Lambda function.

`REGION`

AWS region where the Lambda function is deployed.

`FUNCTION_VERSION`

Version of the Lambda function to target. Use `$LATEST` for the latest version.

`$LATEST`

**Chaos**

`TOTAL_CHAOS_DURATION`

Duration of the fault in seconds.

`30`

`CHAOS_INTERVAL`

Delay in seconds between successive iterations when running for more than one cycle.

`SEQUENCE`

Order in which multiple iterations are executed: `parallel` or `serial`.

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

The fault reads the current reserved concurrency on `FUNCTION_NAME` in `REGION`, deletes it, waits for `TOTAL_CHAOS_DURATION` seconds, then restores the original reserved concurrency value.
- The function loses its reserved concurrency and shares the account-level unreserved pool with every other function in the same region.
- Under sustained load \(or when other workloads are also active\), the function may be throttled with `TooManyRequestsException`.
- CloudWatch metrics `Throttles` and `Errors` may rise; `ConcurrentExecutions` is no longer guaranteed.
- Synchronous invokers \(API Gateway, ALB\) surface throttling errors directly; asynchronous invokers retry per their policy.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Throttles:** Use a [Prometheus probe](../../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on `aws_lambda_throttles_sum`.
- **Concurrent executions:** Use a Prometheus probe on `aws_lambda_concurrent_executions_maximum`.
- **Invocation errors:** Use a Prometheus probe on `aws_lambda_errors_sum`.
- **End-to-end availability:** Use an [HTTP probe](../../../../../resilience-testing/chaos-testing/probes/http-probe.md) on the user-visible endpoint backed by the function.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the concurrency was deleted and then restored:
1. Check function concurrency.
During the fault this returns no `ReservedConcurrentExecutions`; after recovery it returns the original value.
2. Check throttles.
Throttles may rise if the function is under load and the account-level pool is contested.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The chaos pod restores the original reserved concurrency value.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio also triggers the restore call.
- **Manual recovery:** If the fault exits before restore, run `aws lambda put-function-concurrency --function-name <name> --reserved-concurrent-executions <N> --region <region>` with the original value \(recorded in the chaos pod logs\).
- **Workload recovery:** Throttling stops as soon as the reservation is restored; in-flight retries by asynchronous invokers continue per their retry policy.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Account-level pool dependency:** The visible impact depends on how loaded the account-level pool is. On a quiet account the deletion may produce no measurable effect.
- **Synchronous vs asynchronous:** Synchronous invokers see throttling immediately; asynchronous invokers retry per their policy and may not surface visible failures.
- **Provisioned concurrency unaffected:** Provisioned concurrency is a separate configuration and is not deleted by the fault.
- **Cross-region targeting:** A single experiment targets one region \(the value of `REGION`\).
* * *

## TroubleshootingDirect link to heading(troubleshooting)

Lambda delete function concurrency fails with AccessDeniedException

The credentials supplied to the chaos pod do not have the required Lambda permissions. Confirm the IAM policy attached to the user, role, or IRSA service account includes `lambda:GetFunctionConcurrency`, `lambda:PutFunctionConcurrency`, and `lambda:DeleteFunctionConcurrency`. Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the actions each fault needs.

No throttling observed during the chaos window

If the account-level unreserved concurrency pool is large enough to absorb the function's load \(or no other functions in the region are running\), the deletion has no visible effect. Run the experiment when other workloads are active, or run a load generator against the function to drive concurrency above the unreserved pool size.

Concurrency not restored after the chaos window

If the restore call failed, the function may be left without reserved concurrency. Run `aws lambda put-function-concurrency --function-name <function-name> --reserved-concurrent-executions <N> --region <region>` with the original value \(recorded in the chaos pod logs\).

The function did not have reserved concurrency to begin with

Lambda delete function concurrency assumes the function has reserved concurrency configured. If `GetFunctionConcurrency` returns no value, set a reservation with `aws lambda put-function-concurrency --function-name <function-name> --reserved-concurrent-executions <N>` before running the experiment.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [Lambda update function memory](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/lambda/lambda-update-function-memory.md): Reduce per-invocation memory headroom instead of removing the concurrency guarantee.
- [Lambda update function timeout](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/lambda/lambda-update-function-timeout.md): Tighten the function timeout.
- [Lambda inject latency](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/lambda/lambda-inject-latency.md): Add latency to extend invocation duration and pressure concurrency.

| [Previous Lambda Delete Event Source Mapping](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/lambda/lambda-delete-event-source-mapping.md) | [Next Lambda Function Layer Detach](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/lambda/lambda-function-layer-detach.md) |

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
    "lambda:GetFunctionConcurrency",
    "lambda:PutFunctionConcurrency",
    "lambda:DeleteFunctionConcurrency"
   ],
   "Resource": "*"
  }
 ]
}
```
```bash
aws lambda get-function-concurrency \

 --region <region> \

 --function-name <name>
```
```bash
aws cloudwatch get-metric-statistics --region <region> \

 --namespace AWS/Lambda --metric-name Throttles \

 --dimensions Name=FunctionName,Value=<name> \

 --start-time <iso> --end-time <iso> \

 --period 60 --statistics Sum
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Lambda delete function concurrency deletes the reserved concurrency configuration on a target Lambda function \(`FUNCTION_NAME` in `REGION`, version `FUNCTION_VERSION`\) for `TOTAL_CHAOS_DURATION` seconds, then restores it. While the reserved concurrency is removed, the function shares the account-level unreserved concurrency pool with every other function in the same region.

Use Lambda delete function concurrency to test how a critical Lambda workload behaves when its concurrency guarantee disappears: whether the function is throttled by competing workloads, whether monitoring detects the throttling, and whether downstream consumers degrade gracefully under reduced throughput.

Property

Value

**Fault ID**

`lambda-delete-function-concurrency`

**Target**

Lambda functions

**Failure type**

Configuration

**Chaos infrastructure**

Kubernetes

**Supported environments**

All

**Reversible**

Yes. The fault restores the reserved concurrency when it ends.