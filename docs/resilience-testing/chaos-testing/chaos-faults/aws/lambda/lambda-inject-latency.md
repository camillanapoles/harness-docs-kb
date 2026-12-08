---
title: "lambda-inject-latency"
path: /resilience-testing/chaos-testing/chaos-faults/aws/lambda/lambda-inject-latency.md
depth: 5
in_degree: 9
out_degree: 11
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Caller timeout behaviour:** When the function takes longer than expected, do upstream callers \(API Gateway, ALB, EventBridge, Step Functions, application code\) honor their configured timeouts?
- **Function timeout exposure:** Does the function's own timeout protect against slow downstreams, or does it amplify cost and consumer latency?
- **Retry storms:** Do callers retry latent invocations and amplify load on the function?
- **Monitoring fidelity:** Do CloudWatch alarms on `Duration`, `ConcurrentExecutions`, and downstream p99 fire within the SLA?
- **Capacity headroom:** Does extended duration push the function past its reserved concurrency and trigger throttling?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **Target Lambda function:** `FUNCTION_NAME` exists in `REGION` and is in the `Active` state.
- **Latency vs function timeout:** Confirm `LAMBDA_LATENCY` is smaller than the function's configured timeout, otherwise every invocation hits the function timeout instead of completing.

### PermissionsDirect link to heading(permissions)

The IAM principal the fault authenticates as needs the following AWS actions.

Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the combined permissions that cover every AWS fault.

### AuthenticationDirect link to heading(authentication)

The fault authenticates with a Harness file secret in `AWS_AUTHENTICATION_SECRET`, an IAM role for the chaos service account \(IRSA\), or a role in `ASSUME_ROLE_ARN`. Go to [AWS fault authentication](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/authentication.md) to set one up.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add Lambda inject latency to an experiment in Chaos Studio.

**Required**

Tunable

Description

Default

`FUNCTION_NAME`

Name of the target Lambda function.

`REGION`

AWS region where the Lambda function is deployed.

`LAMBDA_LATENCY`

Latency to inject into every invocation, in seconds. Keep this lower than the function's configured timeout.

`5`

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

The fault reads the current function configuration, injects a runtime wrapper that sleeps for `LAMBDA_LATENCY` seconds on each invocation, waits for `TOTAL_CHAOS_DURATION` seconds, then restores the original function configuration.
- Every new invocation of `FUNCTION_NAME` takes at least `LAMBDA_LATENCY` seconds longer to complete.
- CloudWatch metric `Duration` for the function rises by approximately `LAMBDA_LATENCY * 1000` ms.
- If the function is synchronously invoked \(API Gateway, ALB, application code\), callers see slower responses or timeouts.
- If `LAMBDA_LATENCY` is close to the function timeout, `Errors` and `Throttles` may rise as invocations exceed the configured timeout or push concurrency past its limit.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Lambda duration:** Use a [Prometheus probe](../../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on the duration metric for the function.
- **Lambda errors/throttles:** Use Prometheus probes on `aws_lambda_errors_sum` and `aws_lambda_throttles_sum`.
- **End-to-end latency:** Use an [HTTP probe](../../../../../resilience-testing/chaos-testing/probes/http-probe.md) on the user-visible endpoint and assert p95 / p99 stays inside the SLO.
- **Caller behaviour:** Use an HTTP probe with the caller's timeout to confirm timeouts are honored.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the function is slower and then recovers:
1. Invoke the function and measure round-trip time.
Round-trip should rise by approximately `LAMBDA_LATENCY` seconds during the chaos window and return to baseline afterwards.
2. Check CloudWatch `Duration`.
Average and maximum should rise by about `LAMBDA_LATENCY * 1000` ms during the chaos window.
3. Inspect logs.
`REPORT` lines should show longer billed durations during the chaos window.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The chaos pod restores the original function configuration.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio also triggers the restore call.
- **Manual recovery:** If the fault exits before restore, run `aws lambda update-function-configuration --function-name <name> --region <region>` with the original environment/runtime values \(recorded in the chaos pod logs\).
- **Workload recovery:** Warm containers carrying the wrapper are replaced on the next cold start; until then, sporadic latency may continue on warm invocations of the same execution environment.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Per-invocation only:** The fault adds latency on every invocation; it cannot target a percentage of invocations or specific code paths.
- **Cold start interaction:** Updating the function configuration triggers cold starts during the chaos window; the first invocations after the start may include both `LAMBDA_LATENCY` and the cold-start init time.
- **Latency vs timeout:** If `LAMBDA_LATENCY` exceeds the function timeout, every invocation fails rather than completing slowly.
- **Cross-region targeting:** A single experiment targets one region \(the value of `REGION`\).
* * *

## TroubleshootingDirect link to heading(troubleshooting)

Lambda inject latency fails with AccessDeniedException

The credentials supplied to the chaos pod do not have the required Lambda permissions. Confirm the IAM policy attached to the user, role, or IRSA service account includes `lambda:GetFunction`, `lambda:GetFunctionConfiguration`, `lambda:UpdateFunctionConfiguration`, `lambda:UpdateFunctionCode`, and `lambda:PublishVersion`. Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the actions each fault needs.

Function invocations time out instead of returning slowly

`LAMBDA_LATENCY` is greater than or close to the function's configured timeout. Reduce `LAMBDA_LATENCY` below the function timeout, or temporarily raise the function timeout before the experiment to give invocations enough headroom to complete.

No latency change observed in CloudWatch metrics

If the function is invoked rarely or asynchronously and metrics are averaged over a long period, the added latency may be diluted. Drive sustained synchronous load against the function during the chaos window and re-check the `Duration` metric on a 1-minute period.

Function configuration not restored after the chaos window

If the restore call failed, the function may still carry the wrapper. Use `aws lambda get-function-configuration --function-name <function-name> --region <region>` to inspect the current configuration and roll it back to the original values recorded in the chaos pod logs.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [Lambda inject status code](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/lambda/lambda-inject-status-code.md): Override HTTP status codes instead of adding latency.
- [Lambda modify response body](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/lambda/lambda-modify-response-body.md): Override response bodies.
- [Lambda block TCP connection](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/lambda/lambda-block-tcp-connection.md): Block outbound TCP connections from the function.

| [Previous Lambda Function Layer Detach](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/lambda/lambda-function-layer-detach.md) | [Next Lambda Inject Status Code](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/lambda/lambda-inject-status-code.md) |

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
    "lambda:UpdateFunctionConfiguration",
    "lambda:UpdateFunctionCode",
    "lambda:PublishVersion"
   ],
   "Resource": "*"
  }
 ]
}
```
```bash
time aws lambda invoke --region <region> --function-name <name> /tmp/out.json
```
```bash
aws cloudwatch get-metric-statistics --region <region> \

 --namespace AWS/Lambda --metric-name Duration \

 --dimensions Name=FunctionName,Value=<name> \

 --start-time <iso> --end-time <iso> \

 --period 60 --statistics Average,Maximum
```
```bash
aws logs tail --region <region> /aws/lambda/<name> --since 5m
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Lambda inject latency adds `LAMBDA_LATENCY` seconds of delay to every invocation of a target Lambda function \(`FUNCTION_NAME` in `REGION`\) for `TOTAL_CHAOS_DURATION` seconds. The fault injects a runtime wrapper that sleeps for the configured latency on each invocation; at the end of the window it restores the original function configuration.

Use Lambda inject latency to test how an event-driven or API-driven workload behaves when a Lambda function becomes slow: whether upstream callers honor timeouts, whether retries amplify the load, whether monitoring detects the latency increase, and whether downstream consumers degrade gracefully under stretched response times.

Property

Value

**Fault ID**

`lambda-inject-latency`

**Target**

Lambda functions

**Failure type**

HTTP and API

**Chaos infrastructure**

Kubernetes

**Supported environments**

All except Lambda@Edge

**Reversible**

Yes. The fault restores the original function configuration when it ends.