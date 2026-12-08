---
title: "lambda-update-function-memory"
path: /resilience-testing/chaos-testing/chaos-faults/aws/lambda/lambda-update-function-memory.md
depth: 5
in_degree: 7
out_degree: 11
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **OOM behaviour:** When memory drops to `MEMORY_IN_MEGABYTES`, do invocations fail with `Runtime exited with error: signal: killed` or proceed slowly?
- **Duration impact:** How much does the reduced CPU share extend `Duration`, and does it push the function past its configured timeout?
- **Caller impact:** Do synchronous callers \(API Gateway, ALB\) see timeouts and elevated 5xx?
- **Monitoring fidelity:** Do CloudWatch alarms on `Errors`, `Duration`, and downstream p99 fire within the SLA?
- **Capacity planning:** Identify the lowest safe memory setting for cost optimization without breaking the SLA.
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **Target Lambda function:** `FUNCTION_NAME` exists in `REGION` and is in the `Active` state.
- **Memory value:** `MEMORY_IN_MEGABYTES` is within Lambda's allowed range \(128 to 10240, in 1 MB increments\).

### PermissionsDirect link to heading(permissions)

The IAM principal the fault authenticates as needs the following AWS actions.

Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the combined permissions that cover every AWS fault.

### AuthenticationDirect link to heading(authentication)

The fault authenticates with a Harness file secret in `AWS_AUTHENTICATION_SECRET`, an IAM role for the chaos service account \(IRSA\), or a role in `ASSUME_ROLE_ARN`. Go to [AWS fault authentication](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/authentication.md) to set one up.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add Lambda update function memory to an experiment in Chaos Studio.

**Required**

Tunable

Description

Default

`FUNCTION_NAME`

Name of the target Lambda function.

`REGION`

AWS region where the Lambda function is deployed.

`MEMORY_IN_MEGABYTES`

Memory size \(in MB\) to set on the function during the chaos window. Allowed range 128 to 10240.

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

The fault reads the current memory allocation on `FUNCTION_NAME`, updates it to `MEMORY_IN_MEGABYTES`, waits for `TOTAL_CHAOS_DURATION` seconds, then restores the original memory value.
- New invocations of the function run with `MEMORY_IN_MEGABYTES` of RAM and a proportionally smaller CPU share.
- Workloads that previously fit comfortably may OOM \(`Runtime exited with error: signal: killed`\) or run noticeably slower.
- CloudWatch `Errors` rises for OOM-killed invocations; `Duration` rises for compute-bound invocations.
- Warm containers initialized before the update continue to run with the original memory until they are recycled.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Lambda duration:** Use a [Prometheus probe](../../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on the duration metric for the function.
- **Lambda errors:** Use a Prometheus probe on `aws_lambda_errors_sum`.
- **End-to-end availability:** Use an [HTTP probe](../../../../../resilience-testing/chaos-testing/probes/http-probe.md) on the user-visible endpoint.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the memory was reduced and then restored:
1. Inspect function configuration.
The reported value should equal `MEMORY_IN_MEGABYTES` during the chaos window and return to the original value afterwards.
2. Invoke the function and inspect the log report.
`REPORT` lines should show `Memory Size: <MEMORY_IN_MEGABYTES> MB` and may show `Max Memory Used` close to the new limit; OOM cases appear as `Runtime exited with error: signal: killed`.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The chaos pod restores the original memory value.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio also triggers the restore call.
- **Manual recovery:** If the fault exits before restore, run `aws lambda update-function-configuration --function-name <name> --memory-size <N> --region <region>` with the original value \(recorded in the chaos pod logs\).
- **Workload recovery:** Warm containers carrying the reduced memory are replaced on the next cold start.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Memory and CPU bundled:** Lambda allocates CPU proportionally to memory. Reducing memory also reduces CPU; you cannot isolate one from the other.
- **Provisioned concurrency rebuilds:** Updating memory rebuilds provisioned concurrency at the new size, which incurs init time.
- **Allowed range:** `MEMORY_IN_MEGABYTES` must be between 128 and 10240. Values outside this range are rejected by AWS.
- **Cold-start interaction:** Updating the function configuration triggers cold starts during the chaos window.
- **Cross-region targeting:** A single experiment targets one region \(the value of `REGION`\).
* * *

## TroubleshootingDirect link to heading(troubleshooting)

Lambda update function memory fails with AccessDeniedException

The credentials supplied to the chaos pod do not have the required Lambda permissions. Confirm the IAM policy attached to the user, role, or IRSA service account includes `lambda:GetFunction`, `lambda:GetFunctionConfiguration`, and `lambda:UpdateFunctionConfiguration`. Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the actions each fault needs.

MEMORY\_IN\_MEGABYTES value rejected

Lambda allows memory between 128 and 10240 MB in 1 MB increments. Re-run the experiment with a value inside this range.

No measurable impact at the reduced memory

If the workload was already running comfortably below `MEMORY_IN_MEGABYTES`, lowering the limit may have no visible effect. Drive sustained load against the function and choose a memory value below the typical `Max Memory Used` reported in CloudWatch Logs.

Memory not restored after the chaos window

If the restore call failed, the function may stay at the reduced memory. Run `aws lambda update-function-configuration --function-name <function-name> --memory-size <N> --region <region>` with the original value recorded in the chaos pod logs.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [Lambda update function timeout](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/lambda/lambda-update-function-timeout.md): Reduce the configured timeout instead of memory.
- [Lambda inject latency](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/lambda/lambda-inject-latency.md): Add invocation latency without changing the resource budget.
- [Lambda delete function concurrency](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/lambda/lambda-delete-function-concurrency.md): Remove the reserved concurrency guarantee.

| [Previous Lambda Toggle Event Mapping State](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/lambda/lambda-toggle-event-mapping-state.md) | [Next Lambda Update Function Timeout](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/lambda/lambda-update-function-timeout.md) |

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

 --query MemorySize
```
```bash
aws lambda invoke --region <region> --function-name <name> /tmp/out.json
aws logs tail --region <region> /aws/lambda/<name> --since 5m
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Lambda update function memory changes the memory allocation of a target Lambda function \(`FUNCTION_NAME` in `REGION`\) to `MEMORY_IN_MEGABYTES` for `TOTAL_CHAOS_DURATION` seconds, then restores the original value. Because Lambda allocates CPU proportionally to memory, lowering memory also reduces the CPU share available to each invocation.

Use Lambda update function memory to test how a Lambda workload behaves under a tightened memory and CPU budget: whether invocations OOM, whether duration rises, whether downstream consumers degrade gracefully, and whether monitoring detects the resource pressure before it cascades.

Property

Value

**Fault ID**

`lambda-update-function-memory`

**Target**

Lambda functions

**Failure type**

Configuration

**Chaos infrastructure**

Kubernetes

**Supported environments**

All except Lambda@Edge

**Reversible**

Yes. The fault restores the original memory setting when it ends.