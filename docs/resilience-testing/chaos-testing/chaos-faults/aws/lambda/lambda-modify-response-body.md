---
title: "lambda-modify-response-body"
path: /resilience-testing/chaos-testing/chaos-faults/aws/lambda/lambda-modify-response-body.md
depth: 5
in_degree: 4
out_degree: 11
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Response validation:** When the function returns an unexpected body, do client applications validate the schema and fail gracefully, or do they crash on parsing?
- **Contract testing:** Identify callers that silently consume invalid responses without alerting.
- **Monitoring fidelity:** Do alarms on application-level error rate or response-shape validation fire within the SLA?
- **Downstream impact:** Do consumers downstream of the Lambda function degrade gracefully when payloads are corrupted?
- **Recovery:** When the chaos ends, do new invocations return the original payload without manual intervention?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **Target Lambda function:** `FUNCTION_NAME` exists in `REGION` and is in the `Active` state.
- **HTTP-style response shape:** The function returns a response object with a top-level `body` field \(Lambda proxy integration, function URL, ALB target\).

### PermissionsDirect link to heading(permissions)

The IAM principal the fault authenticates as needs the following AWS actions.

Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the combined permissions that cover every AWS fault.

### AuthenticationDirect link to heading(authentication)

The fault authenticates with a Harness file secret in `AWS_AUTHENTICATION_SECRET`, an IAM role for the chaos service account \(IRSA\), or a role in `ASSUME_ROLE_ARN`. Go to [AWS fault authentication](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/authentication.md) to set one up.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add Lambda modify response body to an experiment in Chaos Studio.

**Required**

Tunable

Description

Default

`FUNCTION_NAME`

Name of the target Lambda function.

`REGION`

AWS region where the Lambda function is deployed.

`RESPONSE_BODY`

Body string to return from every invocation during the chaos window. Pass a JSON string if the caller expects JSON.

`"hello, Chaos!!!"`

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

The fault reads the current function configuration, injects a runtime wrapper that rewrites the response body to `RESPONSE_BODY`, waits for `TOTAL_CHAOS_DURATION` seconds, then restores the original function configuration.
- Every new invocation of `FUNCTION_NAME` returns the value of `RESPONSE_BODY` as the body.
- API Gateway / ALB caller responses carry the modified body but the original status code.
- Clients that expect a specific schema may fail parsing or report contract violations.
- Application-level error metrics rise; Lambda's own `Errors` metric stays unchanged unless the wrapper itself throws.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Application error rate:** Use a [Prometheus probe](../../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on your application-level error counter.
- **HTTP probe with body assertion:** Use an [HTTP probe](../../../../../resilience-testing/chaos-testing/probes/http-probe.md) on the user-visible endpoint and assert the body shape during and after the chaos window.
- **Downstream availability:** Use an HTTP probe on consumer endpoints to verify graceful degradation.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the function returns the modified body and then recovers:
1. Invoke the function via its caller and inspect the body.
The body should match `RESPONSE_BODY` during the chaos window and return to the original payload afterwards.
2. Invoke via the Lambda API.
`body` should equal `RESPONSE_BODY` during the chaos window.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The chaos pod restores the original function configuration.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio also triggers the restore call.
- **Manual recovery:** If the fault exits before restore, run `aws lambda update-function-configuration --function-name <name> --region <region>` with the original environment/runtime values \(recorded in the chaos pod logs\).
- **Workload recovery:** Warm containers carrying the wrapper are replaced on the next cold start.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **HTTP-style response only:** The fault rewrites the top-level `body` field. Functions that return non-HTTP-shaped responses are unaffected.
- **All invocations affected:** Every invocation during the chaos window returns `RESPONSE_BODY`; the fault cannot target a percentage of invocations or specific code paths.
- **Headers and status untouched:** The status code and headers are not modified. Use [Lambda inject status code](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/lambda/lambda-inject-status-code.md) to override the status as well.
- **Cold-start interaction:** Updating the function configuration triggers cold starts during the chaos window.
- **Cross-region targeting:** A single experiment targets one region \(the value of `REGION`\).
* * *

## TroubleshootingDirect link to heading(troubleshooting)

Lambda modify response body fails with AccessDeniedException

The credentials supplied to the chaos pod do not have the required Lambda permissions. Confirm the IAM policy attached to the user, role, or IRSA service account includes `lambda:GetFunction`, `lambda:GetFunctionConfiguration`, `lambda:UpdateFunctionConfiguration`, `lambda:UpdateFunctionCode`, and `lambda:PublishVersion`. Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the actions each fault needs.

Response body is unchanged

If the function does not return an HTTP-style payload \(top-level `body` field\), the wrapper has nothing to rewrite. Confirm the function follows the Lambda proxy integration response shape, or invoke through API Gateway / ALB / a Function URL where the wrapper applies.

RESPONSE\_BODY values containing special characters break invocations

Some payloads \(multi-line strings, embedded quotes, binary content\) need to be escaped before being passed in as a tunable value. Pass simple JSON or plain text and escape quotes per the YAML rules of your experiment manifest.

Function configuration not restored after the chaos window

If the restore call failed, the function may still carry the wrapper. Use `aws lambda get-function-configuration --function-name <function-name> --region <region>` to inspect the current configuration and roll it back to the original values recorded in the chaos pod logs.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [Lambda inject status code](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/lambda/lambda-inject-status-code.md): Override the status code as well as \(or instead of\) the body.
- [Lambda inject latency](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/lambda/lambda-inject-latency.md): Add latency instead of corrupting the body.
- [Lambda block TCP connection](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/lambda/lambda-block-tcp-connection.md): Block outbound TCP connections from the function.

| [Previous Lambda Inject Status Code](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/lambda/lambda-inject-status-code.md) | [Next Lambda Toggle Event Mapping State](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/lambda/lambda-toggle-event-mapping-state.md) |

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
curl -s https://<api-or-function-url>/<path>
```
```bash
aws lambda invoke --region <region> --function-name <name> /tmp/out.json
cat /tmp/out.json
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Lambda modify response body replaces the response body returned by a target Lambda function \(`FUNCTION_NAME` in `REGION`\) with the value of `RESPONSE_BODY` for `TOTAL_CHAOS_DURATION` seconds. The fault injects a runtime wrapper that rewrites the response just before the function returns; at the end of the window it restores the original function configuration.

Use Lambda modify response body to test how an API-driven workload behaves when a Lambda function starts returning unexpected payloads: whether client code validates the response shape, whether monitoring detects schema drift or contract violations, and whether downstream consumers degrade gracefully under corrupted data.

Property

Value

**Fault ID**

`lambda-modify-response-body`

**Target**

Lambda functions

**Failure type**

HTTP and API

**Chaos infrastructure**

Kubernetes

**Supported environments**

All except Lambda with custom \(non-HTTP\) response shape

**Reversible**

Yes. The fault restores the original function configuration when it ends.