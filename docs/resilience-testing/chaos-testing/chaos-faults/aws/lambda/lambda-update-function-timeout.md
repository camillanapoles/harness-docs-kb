---
title: "lambda-update-function-timeout"
path: /resilience-testing/chaos-testing/chaos-faults/aws/lambda/lambda-update-function-timeout.md
depth: 5
in_degree: 7
out_degree: 11
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Timeout exposure:** When the timeout shrinks to `FUNCTION_TIMEOUT`, do tail invocations get killed or do they all still fit?
- **Caller behaviour:** Do synchronous callers \(API Gateway, ALB\) honor their own timeouts cleanly when the function is killed?
- **Retry storms:** Do asynchronous invokers retry timed-out invocations and amplify load?
- **Monitoring fidelity:** Do CloudWatch alarms on Lambda `Errors`, `Throttles`, and end-to-end p99 fire within the SLA?
- **Capacity planning:** Identify the lowest safe timeout setting for cost optimization without breaking the SLA.
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **Target Lambda function:** `FUNCTION_NAME` exists in `REGION` and is in the `Active` state.
- **Timeout value:** `FUNCTION_TIMEOUT` is within Lambda's allowed range \(1 to 900 seconds\).

### PermissionsDirect link to heading(permissions)

The IAM principal the fault authenticates as needs the following AWS actions.

Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the combined permissions that cover every AWS fault.

### AuthenticationDirect link to heading(authentication)

The fault authenticates with a Harness file secret in `AWS_AUTHENTICATION_SECRET`, an IAM role for the chaos service account \(IRSA\), or a role in `ASSUME_ROLE_ARN`. Go to [AWS fault authentication](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/authentication.md) to set one up.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add Lambda update function timeout to an experiment in Chaos Studio.

**Required**

Tunable

Description

Default

`FUNCTION_NAME`

Name of the target Lambda function.

`REGION`

AWS region where the Lambda function is deployed.

`FUNCTION_TIMEOUT`

Timeout \(in seconds\) to set on the function during the chaos window. Allowed range 1 to 900.

**Chaos**

`TOTAL_CHAOS_DURATION`

Duration of the fault in seconds.

`30`

`CHAOS_INTERVAL`

Delay in seconds between successive iterations when running for more than one cycle.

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

The fault reads the current timeout on `FUNCTION_NAME`, updates it to `FUNCTION_TIMEOUT` seconds, waits for `TOTAL_CHAOS_DURATION` seconds, then restores the original timeout value.
- New invocations of the function are killed after `FUNCTION_TIMEOUT` seconds with `Task timed out after <N>.00 seconds`.
- Tail latency invocations that previously completed in time now fail; median invocations may still succeed.
- CloudWatch `Errors` rises for timed-out invocations; `Duration` for timed-out invocations equals the new timeout.
- Synchronous callers \(API Gateway, ALB\) see timeouts at the function layer; asynchronous invokers retry per their policy.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Lambda errors:** Use a [Prometheus probe](../../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on `aws_lambda_errors_sum` and assert it rises during the chaos window.
- **Lambda duration:** Use a Prometheus probe on the duration metric for the function.
- **End-to-end availability:** Use an [HTTP probe](../../../../../resilience-testing/chaos-testing/probes/http-probe.md) on the user-visible endpoint.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the timeout was reduced and then restored:
1. Inspect function configuration.
The reported value should equal `FUNCTION_TIMEOUT` during the chaos window and return to the original value afterwards.
2. Invoke a long-running path and inspect the response.
Long invocations should return `Task timed out` during the chaos window.
3. Check CloudWatch metrics and logs.
Timed-out invocations are clearly logged.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The chaos pod restores the original timeout value.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio also triggers the restore call.
- **Manual recovery:** If the fault exits before restore, run `aws lambda update-function-configuration --function-name <name> --timeout <N> --region <region>` with the original value \(recorded in the chaos pod logs\).
- **Workload recovery:** Warm containers carrying the reduced timeout are replaced on the next cold start; asynchronous invokers continue retrying timed-out invocations per their policy.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Allowed range:** `FUNCTION_TIMEOUT` must be between 1 and 900 seconds. Values outside this range are rejected by AWS.
- **In-flight invocations:** Invocations that started before the update may complete or be killed depending on how AWS applies the new timeout to the warm pool.
- **Asynchronous retries:** Async invokers \(event source mappings, EventBridge\) retry timed-out invocations; the resulting failure pattern depends on the retry policy.
- **Cold-start interaction:** Updating the function configuration triggers cold starts during the chaos window.
- **Cross-region targeting:** A single experiment targets one region \(the value of `REGION`\).
* * *

## TroubleshootingDirect link to heading(troubleshooting)

Lambda update function timeout fails with AccessDeniedException

The credentials supplied to the chaos pod do not have the required Lambda permissions. Confirm the IAM policy attached to the user, role, or IRSA service account includes `lambda:GetFunction`, `lambda:GetFunctionConfiguration`, and `lambda:UpdateFunctionConfiguration`. Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the actions each fault needs.

FUNCTION\_TIMEOUT value rejected

Lambda allows function timeout between 1 and 900 seconds. Re-run the experiment with a value inside this range.

No timed-out invocations observed

If every invocation comfortably fits inside `FUNCTION_TIMEOUT`, the change has no measurable effect. Choose a timeout value below the typical p95/p99 duration reported by CloudWatch, or run the experiment under load that exercises tail paths.

Timeout not restored after the chaos window

If the restore call failed, the function may stay at the reduced timeout. Run `aws lambda update-function-configuration --function-name <function-name> --timeout <N> --region <region>` with the original value recorded in the chaos pod logs.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [Lambda update function memory](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/lambda/lambda-update-function-memory.md): Reduce memory instead of timeout.
- [Lambda inject latency](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/lambda/lambda-inject-latency.md): Add invocation latency without changing the configured timeout.
- [Lambda delete function concurrency](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/lambda/lambda-delete-function-concurrency.md): Remove the reserved concurrency guarantee.

| [Previous Lambda Update Function Memory](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/lambda/lambda-update-function-memory.md) | [Next Lambda Update Role Permission](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/lambda/lambda-update-role-permission.md) |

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
    "lambda:GetFunctionConfiguration",
    "lambda:UpdateFunctionConfiguration"
   ],
   "Resource": "*"
  }
 ]
}
```
```bash
aws lambda get-function-configuration \

 --region <region> \

 --function-name <name> \

 --query Timeout
```
```bash
aws lambda invoke --region <region> --function-name <name> \

 --payload <payload-that-runs-long> /tmp/out.json
cat /tmp/out.json
```
```bash
aws logs tail --region <region> /aws/lambda/<name> --since 5m \

 --filter-pattern "Task timed out"
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Lambda update function timeout changes the configured timeout of a target Lambda function \(`FUNCTION_NAME` in `REGION`\) to `FUNCTION_TIMEOUT` seconds for `TOTAL_CHAOS_DURATION` seconds, then restores the original value. Invocations that previously completed in time may be terminated by Lambda with `Task timed out after <N>.00 seconds`.

Use Lambda update function timeout to test how a Lambda workload behaves when its time budget shrinks: whether callers see clean timeouts or partial state, whether retries amplify the failure, whether monitoring detects the rise in `Errors` and `Duration` p99, and whether downstream consumers degrade gracefully under timed-out invocations.

Property

Value

**Fault ID**

`lambda-update-function-timeout`

**Target**

Lambda functions

**Failure type**

Configuration

**Chaos infrastructure**

Kubernetes

**Supported environments**

All except Lambda@Edge

**Reversible**

Yes. The fault restores the original timeout when it ends.