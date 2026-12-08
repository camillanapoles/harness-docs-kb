---
title: "lambda-update-role-permission"
path: /resilience-testing/chaos-testing/chaos-faults/aws/lambda/lambda-update-role-permission.md
depth: 5
in_degree: 5
out_degree: 11
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Permission outage:** When `POLICY_ARN` is detached, does the function fail fast with `AccessDeniedException` or hang until the function timeout?
- **Function timeout exposure:** Does the function timeout protect against permission-blocked dependencies, or does it amplify cost and consumer latency?
- **Downstream impact:** Do API Gateway / EventBridge / Step Functions callers degrade gracefully when the function starts failing?
- **Monitoring fidelity:** Do CloudWatch alarms on Lambda `Errors` and downstream service error logs fire within the SLA?
- **Recovery:** When the policy is reattached, does the function resume normal operation without manual intervention?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **Target Lambda function:** `FUNCTION_NAME` exists in `REGION` and is in the `Active` state.
- **Role and policy match:** `POLICY_ARN` is currently attached to `ROLE_ARN`, and `ROLE_ARN` is the execution role on `FUNCTION_NAME`.
- **Inline vs managed:** The fault targets attached managed policies, not inline policies.

### PermissionsDirect link to heading(permissions)

The IAM principal the fault authenticates as needs the following AWS actions.

Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the combined permissions that cover every AWS fault.

### AuthenticationDirect link to heading(authentication)

The fault authenticates with a Harness file secret in `AWS_AUTHENTICATION_SECRET`, an IAM role for the chaos service account \(IRSA\), or a role in `ASSUME_ROLE_ARN`. Go to [AWS fault authentication](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/authentication.md) to set one up.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add Lambda update role permission to an experiment in Chaos Studio.

**Required**

Tunable

Description

Default

`FUNCTION_NAME`

Name of the target Lambda function.

`REGION`

AWS region where the Lambda function is deployed.

`ROLE_ARN`

ARN of the IAM role attached to the function \(the function's execution role\).

`POLICY_ARN`

ARN of the managed IAM policy to detach from `ROLE_ARN` during the chaos window.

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

The fault confirms that `POLICY_ARN` is currently attached to `ROLE_ARN`, detaches it, waits for `TOTAL_CHAOS_DURATION` seconds, then re-attaches the policy to the role.
- New invocations that exercise APIs covered by `POLICY_ARN` fail with `AccessDeniedException` at runtime.
- CloudWatch Logs surface `AccessDenied` messages for the affected SDK calls.
- CloudWatch metric `Errors` rises for affected invocations; downstream service metrics \(DynamoDB throttles, S3 4xx, SQS 4xx\) reflect the access denials.
- IAM evaluation caching can delay the visible impact by up to a minute even though the detach call succeeds immediately.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Lambda errors:** Use a [Prometheus probe](../../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on `aws_lambda_errors_sum`.
- **Downstream service:** Use a Prometheus probe on the relevant downstream metric \(DynamoDB throttles, S3 4xx, SQS 4xx\) to confirm access denials.
- **End-to-end availability:** Use an [HTTP probe](../../../../../resilience-testing/chaos-testing/probes/http-probe.md) on the user-visible endpoint.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the policy is detached and then reattached:
1. Inspect role policies.
`POLICY_ARN` should be absent during the chaos window and present after recovery.
2. Invoke the function and inspect the response/logs.
Invocations that exercise the affected APIs should report `AccessDeniedException` during the chaos window.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The chaos pod reattaches `POLICY_ARN` to `ROLE_ARN`.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio also triggers the reattach call.
- **Manual recovery:** If the fault exits before reattach, run `aws iam attach-role-policy --role-name <role-name> --policy-arn <POLICY_ARN>` to restore the policy.
- **Workload recovery:** IAM caching may take up to a minute to refresh; expect a short tail of failures after reattach before invocations succeed.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Single policy per experiment:** The fault detaches one policy per experiment. Chain multiple experiments to detach several policies.
- **Inline policies untouched:** Inline policies attached directly to the role are not affected; only managed policy attachments are.
- **Service control policies override:** Permission boundaries and service control policies \(SCPs\) take precedence; detaching `POLICY_ARN` does not remove any boundary already restricting the role.
- **IAM propagation delay:** Detach and reattach take effect within seconds but IAM may cache decisions for up to a minute.
- **Cross-region targeting:** A single experiment targets one region \(the value of `REGION`\).
* * *

## TroubleshootingDirect link to heading(troubleshooting)

Lambda update role permission fails with AccessDeniedException

The credentials supplied to the chaos pod do not have the required IAM and Lambda permissions. Confirm the IAM policy attached to the user, role, or IRSA service account includes `iam:ListAttachedRolePolicies`, `iam:AttachRolePolicy`, `iam:DetachRolePolicy`, and `lambda:GetFunctionConfiguration`. Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the actions each fault needs.

POLICY\_ARN not attached to ROLE\_ARN

The chaos pod cannot detach a policy that is not currently attached. Run `aws iam list-attached-role-policies --role-name <role-name>` and confirm the ARN matches exactly \(case sensitive, including the path\).

Function still has access after detach

Lambda function code may have cached an SDK session that holds long-lived signed requests; permissions cached by an in-flight invocation can complete successfully. Drive new invocations during the chaos window. Also confirm that the same permissions are not granted by another attached policy or by an inline policy on the same role.

Policy not reattached after the chaos window

If the reattach call failed, the role may stay without the policy. Run `aws iam attach-role-policy --role-name <role-name> --policy-arn <POLICY_ARN>` to restore the policy.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [Lambda function layer detach](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/lambda/lambda-function-layer-detach.md): Detach a shared dependency layer instead of an IAM policy.
- [Lambda update function memory](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/lambda/lambda-update-function-memory.md): Test the function under tightened memory.
- [Lambda update function timeout](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/lambda/lambda-update-function-timeout.md): Test the function under tightened timeout.

| [Previous Lambda Update Function Timeout](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/lambda/lambda-update-function-timeout.md) | [Next RDS](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/rds.md) |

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
    "iam:GetRole",
    "iam:ListAttachedRolePolicies",
    "iam:AttachRolePolicy",
    "iam:DetachRolePolicy"
   ],
   "Resource": "*"
  }
 ]
}
```
```bash
aws iam list-attached-role-policies --role-name <role-name>
```
```bash
aws lambda invoke --region <region> --function-name <name> /tmp/out.json
aws logs tail --region <region> /aws/lambda/<name> --since 5m
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Lambda update role permission detaches the IAM policy at `POLICY_ARN` from the execution role at `ROLE_ARN` \(the role attached to the target Lambda function `FUNCTION_NAME` in `REGION`\) for `TOTAL_CHAOS_DURATION` seconds, then reattaches it. While the policy is detached, any function code that depends on the permissions in `POLICY_ARN` \(for example, access to RDS, DynamoDB, S3, SQS, Secrets Manager\) fails with `AccessDeniedException` at runtime.

Use Lambda update role permission to test how a Lambda workload behaves when it loses permission to call a downstream AWS service: whether the function fails fast with a clear error, whether monitoring detects the elevated error rate, and whether downstream consumers degrade gracefully under permission failures.

Property

Value

**Fault ID**

`lambda-update-role-permission`

**Target**

IAM execution roles of Lambda functions

**Failure type**

Configuration

**Chaos infrastructure**

Kubernetes

**Supported environments**

All except Inline policy on the execution role

**Reversible**

Yes. The fault reattaches the policy when it ends.