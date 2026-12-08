---
title: "aws-ecs-service-status-check"
path: /resilience-testing/chaos-testing/probes/probe-template-library/aws/aws-ecs-service-status-check.md
depth: 5
in_degree: 4
out_degree: 6
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Use this probe template to:
- Confirm that ECS services maintain the desired task count during failures.
- Validate service auto-scaling behavior during load changes.
- Monitor service health during container chaos experiments.
- Verify service deployment and rollback operations.
* * *

## How the probe worksDirect link to heading(how-the-probe-works)

The template configures a Command Probe that runs `healthchecks -name aws-ecs`. The utility resolves the services named in `SERVICE_NAMES` within the `CLUSTER_NAME` cluster and the supplied `REGION`, calls the Amazon ECS API, and prints `[Pass]` when every service reaches its desired state within `STATUS_CHECK_TIMEOUT`. The comparator passes the probe when the output contains `[Pass]`, and fails it otherwise.
* * *

## PrerequisitesDirect link to heading(prerequisites)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure with network access to the Amazon ECS API endpoints.
- **AWS credentials:** Cloud credentials available to the chaos infrastructure, with the permissions listed below.
- **Target services exist:** The cluster named in `CLUSTER_NAME` and the services in `SERVICE_NAMES` exist in `REGION`.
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

The probe passes when the command output contains `[Pass]`, which indicates that every targeted ECS service has reached its desired state.

### Environment variablesDirect link to heading(environment-variables)

Variable

Description

Required

Default

`CLUSTER_NAME`

Name of the ECS cluster that contains the service \(for example, `my-ecs-cluster`\).

Yes
`SERVICE_NAMES`

Comma-separated list of ECS service names to check \(for example, `web-service,api-service`\).
`REGION`

AWS region where the ECS cluster is located \(for example, `us-east-1`, `eu-west-2`\).
`STATUS_CHECK_TIMEOUT`

Maximum time in seconds to wait for the service to reach the desired state.

No

`180`

`STATUS_CHECK_DELAY`

Delay in seconds between status checks.

`2`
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

AWS ECS Service Status Check probe fails with an authorization error

The credentials available to the chaos infrastructure do not have the required ECS permissions in the target region. Confirm that the IAM policy attached to the role or IRSA service account includes ecs:DescribeServices, and that any policy condition allows the region passed in REGION.

AWS ECS Service Status Check probe cannot find the cluster or service

The cluster or service did not resolve in the supplied REGION. Verify that CLUSTER\_NAME matches the cluster exactly, that every name in SERVICE\_NAMES exists in that cluster, and that REGION matches the cluster region.

AWS ECS Service Status Check probe times out before the service reaches the desired state

The running task count did not match the desired count within STATUS\_CHECK\_TIMEOUT. Increase STATUS\_CHECK\_TIMEOUT and the run-property timeout, confirm that the service has enough capacity to launch replacement tasks, and check the ECS service events for task placement failures.
* * *

## Related probe templatesDirect link to heading(related-probe-templates)

The following probe templates validate related resources:
- [AWS EC2 Instance Status Check](../../../../../resilience-testing/chaos-testing/probes/probe-template-library/aws/aws-ec2-instance-status-check.md): Validate the state of EC2 instances.
- [AWS Lambda Function Status Check](../../../../../resilience-testing/chaos-testing/probes/probe-template-library/aws/aws-lambda-function-status-check.md): Validate that a Lambda function is active.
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
    "ecs:DescribeServices"
   ],
   "Resource": "*"
  }
 ]
}
```
```bash
healthchecks -name aws-ecs
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

AWS ECS Service Status Check is a built-in Command Probe template that validates the status of one or more Amazon ECS services during a chaos experiment. It confirms that each service has reached its desired state, where the running task count matches the desired task count, within the configured timeout. Use it to assert that ECS services stay healthy and self-heal while a fault disrupts the cluster.

The probe runs the `healthchecks` utility bundled in the chaos probe image, queries the Amazon ECS API, and prints `[Pass]` when every targeted service has reached its desired state. The comparator marks the probe as passed when the output contains `[Pass]`.

**BUILT-IN PROBE TEMPLATE**

This is a built-in Command Probe template that runs on Kubernetes chaos infrastructure. Add it to an experiment from the probe library and customize its inputs. Go to [Built-in probe templates](../../../../../resilience-testing/chaos-testing/probes/probe-templates.md) to browse the full library, or go to [Command probe](../../../../../resilience-testing/chaos-testing/probes/command-probe.md) to understand how command probes work.