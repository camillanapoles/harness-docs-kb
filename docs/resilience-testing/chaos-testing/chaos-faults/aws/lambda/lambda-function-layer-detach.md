---
title: "lambda-function-layer-detach"
path: /resilience-testing/chaos-testing/chaos-faults/aws/lambda/lambda-function-layer-detach.md
depth: 5
in_degree: 4
out_degree: 12
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Dependency removal:** When the layer disappears, does the function fail fast with a clear "module not found" / "binary missing" error?
- **Library auditing:** Identify whether the function actually uses libraries provided by the layer \(functions that succeed without the layer can drop the dependency\).
- **Monitoring fidelity:** Do CloudWatch alarms on Lambda `Errors` fire within the SLA?
- **Downstream impact:** Do consumers downstream of the Lambda function degrade gracefully when invocations start failing?
- **Recovery:** When the layer is reattached, do new invocations succeed without manual intervention?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **Target Lambda function:** `FUNCTION_NAME` exists in `REGION` and currently has `LAMBDA_FUNCTION_LAYER_ARN` attached.
- **Layer ARN:** `LAMBDA_FUNCTION_LAYER_ARN` is the full ARN including the version \(for example `arn:aws:lambda:us-east-1:123456789012:layer:my-layer:5`\).

### PermissionsDirect link to heading(permissions)

The IAM principal the fault authenticates as needs the following AWS actions.

Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the combined permissions that cover every AWS fault.

### AuthenticationDirect link to heading(authentication)

The fault authenticates with a Harness file secret in `AWS_AUTHENTICATION_SECRET`, an IAM role for the chaos service account \(IRSA\), or a role in `ASSUME_ROLE_ARN`. Go to [AWS fault authentication](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/authentication.md) to set one up.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add Lambda function layer detach to an experiment in Chaos Studio.

**Required**

Tunable

Description

Default

`FUNCTION_NAME`

Name of the target Lambda function.

`REGION`

AWS region where the Lambda function is deployed.

`LAMBDA_FUNCTION_LAYER_ARN`

Full ARN \(including version\) of the layer to detach.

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

The fault reads the current layer list on `FUNCTION_NAME`, removes `LAMBDA_FUNCTION_LAYER_ARN` from the configuration, waits for `TOTAL_CHAOS_DURATION` seconds, then restores the original layer list.
- New invocations of the function no longer have access to the layer's contents.
- Code paths that depend on the layer fail with `ModuleNotFoundError`, missing-binary errors, or other runtime errors.
- CloudWatch metric `Errors` rises if the workload exercises the affected code paths during the chaos window.
- Warm containers initialized before the detach continue to use the layer until they are recycled by Lambda.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Lambda errors:** Use a [Prometheus probe](../../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on `aws_lambda_errors_sum` and assert it rises during the chaos window.
- **Function logs:** Inspect CloudWatch Logs for module/import errors.
- **Downstream availability:** Use an [HTTP probe](../../../../../resilience-testing/chaos-testing/probes/http-probe.md) on the user-visible endpoint.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the layer is detached and then reattached:
1. Inspect function configuration.
During the fault the listed layers should not include `LAMBDA_FUNCTION_LAYER_ARN`. After recovery the original layer should be back.
2. Invoke the function and inspect the response.
Invocations that exercise layer-provided code should return an error during the chaos window.
3. Check CloudWatch Logs.
Look for missing-module or missing-binary errors.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The chaos pod restores the original layer configuration on the function.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio also triggers the restore call.
- **Manual recovery:** If the fault exits before restore, run `aws lambda update-function-configuration --function-name <name> --layers <layer-arn-list> --region <region>` with the original layer list \(recorded in the chaos pod logs\).
- **Workload recovery:** Containers initialized during the chaos window are replaced on next cold start; warm containers may continue to operate normally until then.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Single layer per experiment:** The fault detaches one layer ARN per experiment. Run multiple experiments in sequence to detach multiple layers.
- **Container images unaffected:** Container-image-based Lambda functions do not use layers; the fault has no effect on them.
- **Layer version specificity:** `LAMBDA_FUNCTION_LAYER_ARN` must include the version \(the ARN ends with `:<version>`\). A bare layer ARN without a version is not valid.
- **Cross-region targeting:** A single experiment targets one region \(the value of `REGION`\).
* * *

## TroubleshootingDirect link to heading(troubleshooting)

Lambda function layer detach fails with AccessDeniedException

The credentials supplied to the chaos pod do not have the required Lambda permissions. Confirm the IAM policy attached to the user, role, or IRSA service account includes `lambda:GetFunction`, `lambda:GetFunctionConfiguration`, `lambda:UpdateFunctionConfiguration`, and `lambda:GetLayerVersion`. Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the actions each fault needs.

LAMBDA\_FUNCTION\_LAYER\_ARN not found on the function

The layer ARN must currently be attached to `FUNCTION_NAME`. Run `aws lambda get-function-configuration --function-name <function-name> --region <region> --query Layers` to list the attached layers and confirm the ARN \(including version\) matches exactly.

Function continues to work normally without the layer

The function may not actually use the libraries provided by the layer, in which case removing it has no effect. Use the experiment as a deliberate audit: if no invocation fails, the layer is a candidate for removal in normal deployments to reduce package size.

Layer not restored after the chaos window

If the restore call failed, the layer may stay detached. Run `aws lambda update-function-configuration --function-name <function-name> --layers <layer-arn-list> --region <region>` with the original layer list recorded in the chaos pod logs to restore.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [Lambda update function memory](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/lambda/lambda-update-function-memory.md): Test the function under tightened memory.
- [Lambda update function timeout](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/lambda/lambda-update-function-timeout.md): Test the function under tightened timeout.
- [Lambda update role permission](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/lambda/lambda-update-role-permission.md): Strip IAM permissions instead of a layer.

| [Previous Lambda Delete Function Concurrency](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/lambda/lambda-delete-function-concurrency.md) | [Next Lambda Inject Latency](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/lambda/lambda-inject-latency.md) |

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
    "lambda:GetLayerVersion"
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

 --query "Layers[].Arn"
```
```bash
aws lambda invoke --region <region> --function-name <name> /tmp/out.json
cat /tmp/out.json
```
```bash
aws logs tail --region <region> /aws/lambda/<name> --since 5m
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Lambda function layer detach removes a Lambda layer \(`LAMBDA_FUNCTION_LAYER_ARN`\) from a target function \(`FUNCTION_NAME` in `REGION`\) for `TOTAL_CHAOS_DURATION` seconds, then reattaches it. While the layer is detached, code in the function that depends on the layer's libraries, binaries, or assets fails at runtime.

Use Lambda function layer detach to test how a Lambda workload behaves when a shared dependency layer is removed: whether new invocations fail with a clear error, whether monitoring detects the failure, and whether downstream consumers degrade gracefully.

Property

Value

**Fault ID**

`lambda-function-layer-detach`

**Target**

Lambda functions

**Failure type**

Configuration

**Chaos infrastructure**

Kubernetes

**Supported environments**

All except AWS Lambda \(container image\)

**Reversible**

Yes. The fault restores the original layer list when it ends.