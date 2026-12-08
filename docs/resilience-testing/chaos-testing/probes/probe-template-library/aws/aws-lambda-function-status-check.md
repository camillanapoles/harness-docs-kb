---
title: "aws-lambda-function-status-check"
path: /resilience-testing/chaos-testing/probes/probe-template-library/aws/aws-lambda-function-status-check.md
depth: 5
in_degree: 3
out_degree: 6
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Use this probe template to:
- Verify that Lambda functions stay active during chaos experiments.
- Validate function availability after configuration changes.
- Monitor serverless application health and readiness.
- Confirm that functions remain deployable and invocable.
* * *

## How the probe worksDirect link to heading(how-the-probe-works)

The template configures a Command Probe that runs `healthchecks -name lambda-update-function`. The utility resolves the function named in `FUNCTION_NAME` in the supplied `REGION`, calls the AWS Lambda API, and prints `[Pass]` when the function exists and is in the `Active` state. The comparator passes the probe when the output contains `[Pass]`, and fails it otherwise.
* * *

## PrerequisitesDirect link to heading(prerequisites)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure with network access to the AWS Lambda API endpoints.
- **AWS credentials:** Cloud credentials available to the chaos infrastructure, with the permissions listed below.
- **Target function exists:** The function named in `FUNCTION_NAME` exists in `REGION`.
* * *

## Permissions requiredDirect link to heading(permissions-required)

The credentials used by the probe need the following AWS actions:

The probe uses the AWS credentials available to your chaos infrastructure. Go to [AWS IAM integration](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/authentication.md) to set up access through IAM Roles for Service Accounts \(IRSA\), or go to [common policy for all AWS faults](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) to apply a single superset policy.
* * *

## Probe propertiesDirect link to heading(probe-properties)

### CommandDirect link to heading(command)

### ComparatorDirect link to heading(comparator)

Type

Criteria

Value

string

contains

`[Pass]`

The probe passes when the command output contains `[Pass]`, which indicates that the Lambda function is in the `Active` state.

### Environment variablesDirect link to heading(environment-variables)

Variable

Description

Required

Default

`FUNCTION_NAME`

Name of the Lambda function to check \(for example, `my-lambda-function`\).

Yes
`REGION`

AWS region where the Lambda function is located \(for example, `us-east-1`\).
* * *

## Run propertiesDirect link to heading(run-properties)

Property

`timeout`

Maximum time to wait for the probe to complete \(for example, `30s`, `1m`, `5m`\).

`300s`

`interval`

Time between probe executions \(for example, `5s`, `30s`, `1m`\).

`10s`

`attempt`

Number of retry attempts before the probe is marked as failed.

Integer

`1`

`pollingInterval`

Time between retry attempts \(for example, `1s`, `5s`, `10s`\).
`initialDelay`

Initial delay before the probe starts \(for example, `0s`, `10s`, `30s`\).
`stopOnFailure`

Stop the experiment if the probe fails.

Boolean

`false`

`verbosity`

Log verbosity level \(`info`, `debug`, `trace`\).
* * *

## TroubleshootingDirect link to heading(troubleshooting)

AWS Lambda Function Status Check probe fails with an authorization error

The credentials available to the chaos infrastructure do not have the required Lambda permissions in the target region. Confirm that the IAM policy attached to the role or IRSA service account includes lambda:GetFunction, and that any policy condition allows the region passed in REGION.

AWS Lambda Function Status Check probe reports the function was not found

The function did not resolve in the supplied REGION. Verify that FUNCTION\_NAME matches the function name exactly, that REGION matches the function region, and that the AWS account used by the credentials owns the function.

AWS Lambda Function Status Check probe fails because the function is not Active

The function exists but is in a Pending or Failed state, which can happen during configuration updates or while VPC-attached functions provision elastic network interfaces. Increase the run-property timeout and attempt count so the probe waits for the function to return to Active, and review the function's last update status in the AWS console.
* * *

## Related probe templatesDirect link to heading(related-probe-templates)

The following probe templates validate related resources:
- [AWS ECS Service Status Check](../../../../../resilience-testing/chaos-testing/probes/probe-template-library/aws/aws-ecs-service-status-check.md): Validate the desired state of an Amazon ECS service.
- [AWS EC2 Instance Status Check](../../../../../resilience-testing/chaos-testing/probes/probe-template-library/aws/aws-ec2-instance-status-check.md): Validate the state of EC2 instances.
- [Built-in probe templates](../../../../../resilience-testing/chaos-testing/probes/probe-templates.md): Browse the full probe template library.

Last updated 12 days ago

Was this helpful?
```
{
 "Version": "2012-10-17",
 "Statement": [
  {
   "Effect": "Allow",
   "Action": [
    "lambda:GetFunction"
   ],
   "Resource": "*"
  }
 ]
}
```
```bash
healthchecks -name lambda-update-function
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

AWS Lambda Function Status Check is a built-in Command Probe template that validates whether an AWS Lambda function exists and is in the `Active` state during a chaos experiment. Use it to assert that serverless functions stay available and invocable while a fault disrupts your application.

The probe runs the `healthchecks` utility bundled in the chaos probe image, queries the AWS Lambda API, and prints `[Pass]` when the function is in the `Active` state. The comparator marks the probe as passed when the output contains `[Pass]`.

**BUILT-IN PROBE TEMPLATE**

This is a built-in Command Probe template that runs on Kubernetes chaos infrastructure. Add it to an experiment from the probe library and customize its inputs. Go to [Built-in probe templates](../../../../../resilience-testing/chaos-testing/probes/probe-templates.md) to browse the full library, or go to [Command probe](../../../../../resilience-testing/chaos-testing/probes/command-probe.md) to understand how command probes work.