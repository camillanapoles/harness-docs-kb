---
title: "lambda-block-tcp-connection"
path: /resilience-testing/chaos-testing/chaos-faults/aws/lambda/lambda-block-tcp-connection.md
depth: 5
in_degree: 5
out_degree: 12
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Dependency outage:** When `TARGET_HOSTNAMES` becomes unreachable, does the Lambda function return a clean error or hang until the function timeout?
- **Function timeout exposure:** Does the function's configured timeout protect against TCP-blocked dependencies, or does it amplify cost and consumer latency?
- **Downstream impact:** Do API Gateway, EventBridge, or Step Functions callers degrade gracefully when the function starts failing?
- **Monitoring fidelity:** Do CloudWatch alarms on Lambda errors / duration fire within the SLA?
- **Recovery:** When the chaos ends, does the function resume normal operation without manual intervention?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **Target Lambda function:** `FUNCTION_NAME` exists in `REGION` and is in the `Active` state.

### PermissionsDirect link to heading(permissions)

The IAM principal the fault authenticates as needs the following AWS actions.

Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the combined permissions that cover every AWS fault.

### AuthenticationDirect link to heading(authentication)

The fault authenticates with a Harness file secret in `AWS_AUTHENTICATION_SECRET`, an IAM role for the chaos service account \(IRSA\), or a role in `ASSUME_ROLE_ARN`. Go to [AWS fault authentication](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/authentication.md) to set one up.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add Lambda block TCP connection to an experiment in Chaos Studio.

**Required**

Tunable

Description

Default

`FUNCTION_NAME`

Name of the target Lambda function.

`REGION`

AWS region where the Lambda function is deployed \(for example `us-east-1`\).

**Chaos**

`TARGET_HOSTNAMES`

Comma-separated list of hostnames whose TCP connections should be blocked from inside the function. Leave empty to block all outbound TCP.

`""`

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

The fault resolves `FUNCTION_NAME` in `REGION`, updates the function configuration to inject a runtime wrapper that blocks TCP connections to `TARGET_HOSTNAMES`, holds for `TOTAL_CHAOS_DURATION` seconds, then restores the original function configuration.
- New TCP connections from the Lambda function to any hostname in `TARGET_HOSTNAMES` fail with a connection error.
- The function logs surface the connection failures in CloudWatch Logs.
- Function `Errors` count rises if the workload does not catch the failure; `Duration` rises if it retries the connect.
- API Gateway or other invokers see Lambda errors \(or timeouts when retries exceed the function timeout\).

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Lambda error rate:** Use a [Prometheus probe](../../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on `aws_lambda_errors_sum` and assert it rises during the chaos window.
- **Lambda duration:** Use a Prometheus probe on the duration metric for the function.
- **Downstream consumer success:** Use an [HTTP probe](../../../../../resilience-testing/chaos-testing/probes/http-probe.md) against API Gateway \(if applicable\) to verify how callers experience the failure.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the function is affected and recovers:
1. Invoke the function and inspect the response.
The response should reflect the TCP failure \(error JSON, exception payload, or timeout\).
2. Check CloudWatch Logs.
Look for connection errors against the configured hostnames.
3. Check CloudWatch metrics.
`Errors` should rise during the chaos window and return to baseline afterwards.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The chaos pod restores the original function configuration.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio also triggers the restore call.
- **Manual recovery:** If the fault exits before the restore call, run `aws lambda update-function-configuration --function-name <name> --region <region>` with the original environment/runtime values \(recorded in the chaos pod logs\) to revert.
- **Workload recovery:** Warm Lambda containers carrying the wrapper are replaced on the next cold start; until then, intermittent failures may appear on warm invocations of the same execution environment.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **TCP only:** Only TCP connections are blocked. UDP and ICMP traffic is unaffected.
- **Outbound only:** The fault affects outbound connect calls from the function, not inbound invocations.
- **Hostname-based:** `TARGET_HOSTNAMES` matches hostnames; if the dependency is reached by IP only, list the IP\(s\) instead.
- **Provisioned concurrency:** With provisioned concurrency configured, warm-up time after the restore may briefly continue to surface errors.
- **Cross-region targeting:** A single experiment targets one region \(the value of `REGION`\).
* * *

## TroubleshootingDirect link to heading(troubleshooting)

Lambda block TCP connection fails with AccessDeniedException

The credentials supplied to the chaos pod do not have the required Lambda permissions. Confirm the IAM policy attached to the user, role, or IRSA service account includes `lambda:GetFunction`, `lambda:GetFunctionConfiguration`, `lambda:UpdateFunctionConfiguration`, `lambda:UpdateFunctionCode`, and `lambda:PublishVersion`. Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the actions each fault needs.

Function invocations still succeed against the target hostname

The most common causes are: the function uses cached DNS / connection pooling so an existing connection bypasses the wrapper; the hostname in `TARGET_HOSTNAMES` does not exactly match the resolved name used by the SDK \(different casing, subdomain, or trailing dot\); or only cold-start invocations carry the wrapper. Confirm the resolved hostname by checking the function code or CloudWatch Logs, and re-run the experiment with the correct value.

Function configuration not restored after the chaos window

If the restore call failed, the function may still carry the wrapper. Use `aws lambda get-function-configuration --function-name <function-name> --region <region>` to inspect the current configuration and roll it back to the original values recorded in the chaos pod logs.

Cold start latency increases sharply during the fault

Updating the function configuration triggers a new code revision; cold starts during the chaos window pay the full init cost. To reduce variance, use provisioned concurrency on the function before the experiment, or accept the latency spike as part of the test.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [Lambda inject latency](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/lambda/lambda-inject-latency.md): Add latency inside Lambda invocations instead of blocking TCP.
- [Lambda inject status code](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/lambda/lambda-inject-status-code.md): Override HTTP status codes returned by the function.
- [Lambda update role permission](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/lambda/lambda-update-role-permission.md): Strip IAM permissions instead of blocking TCP.

| [Previous Lambda](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/lambda.md) | [Next Lambda Delete Event Source Mapping](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/lambda/lambda-delete-event-source-mapping.md) |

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
  },
  {
   "Effect": "Allow",
   "Action": [
    "ssm:PutParameter",
    "ssm:DeleteParameter"
   ],
   "Resource": "*"
  }
 ]
}
```
```bash
aws lambda invoke --region <region> --function-name <name> /tmp/out.json
cat /tmp/out.json
```
```bash
aws logs tail --region <region> /aws/lambda/<name> --since 5m
```
```bash
aws cloudwatch get-metric-statistics --region <region> \

 --namespace AWS/Lambda \

 --metric-name Errors \

 --dimensions Name=FunctionName,Value=<name> \

 --start-time <iso> --end-time <iso> \

 --period 60 --statistics Sum
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Lambda block TCP connection blocks outbound TCP connections from a target Lambda function \(`FUNCTION_NAME` in `REGION`\) to the hostnames listed in `TARGET_HOSTNAMES` for `TOTAL_CHAOS_DURATION` seconds. The fault injects a runtime wrapper that intercepts TCP connect calls during the chaos window and restores normal behavior at the end.

Use Lambda block TCP connection to test how a Lambda-backed workload behaves when a TCP-based dependency \(database, cache, external API, internal service\) becomes unreachable: whether the function fails fast with a clear error, whether monitoring detects the dependency outage, and whether downstream consumers handle the resulting failures gracefully.

Property

Value

**Fault ID**

`lambda-block-tcp-connection`

**Target**

Lambda functions

**Failure type**

Network

**Chaos infrastructure**

Kubernetes

**Supported environments**

All except Lambda@Edge

**Reversible**

Yes. The fault restores the original function configuration when it ends.