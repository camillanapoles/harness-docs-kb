---
title: "aws-load-balancer-az-check"
path: /resilience-testing/chaos-testing/probes/probe-template-library/aws/aws-load-balancer-az-check.md
depth: 5
in_degree: 4
out_degree: 6
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Use this probe template to:
- Verify load balancer availability zone configuration during AZ failures.
- Validate traffic distribution across availability zones.
- Monitor load balancer health during network chaos experiments.
- Confirm that multi-AZ redundancy is maintained.
* * *

## How the probe worksDirect link to heading(how-the-probe-works)

The template configures a Command Probe that runs `healthchecks -name aws-lb-az`. The utility resolves the load balancer from `LOAD_BALANCER_ARN` \(for an ALB\) or `LOAD_BALANCER_NAME` \(for a CLB\) in the supplied `REGION`, calls the Elastic Load Balancing API, and prints `[Pass]` when every zone in `ZONES` is available on the load balancer. The comparator passes the probe when the output contains `[Pass]`, and fails it otherwise.
* * *

## PrerequisitesDirect link to heading(prerequisites)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure with network access to the Elastic Load Balancing API endpoints.
- **AWS credentials:** Cloud credentials available to the chaos infrastructure, with the permissions listed below.
- **Target load balancer exists:** The ALB referenced by `LOAD_BALANCER_ARN` or the CLB referenced by `LOAD_BALANCER_NAME` exists in `REGION`.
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

The probe passes when the command output contains `[Pass]`, which indicates that the target availability zones are configured on the load balancer.

### Environment variablesDirect link to heading(environment-variables)

Variable

Description

Required

Default

`LOAD_BALANCER_ARN`

ARN of the ALB to check \(for example, `arn:aws:elasticloadbalancing:us-east-1:123456789012:loadbalancer/app/my-alb/1234567890abcdef`\). Provide this for an ALB.

Conditional
`LOAD_BALANCER_NAME`

Name of the CLB to check \(for example, `my-classic-lb`\). Provide this for a CLB.
`REGION`

AWS region where the load balancer is located \(for example, `us-east-1`, `eu-west-2`\).

Yes
`ZONES`

Comma-separated list of availability zones to check \(for example, `us-east-1a,us-east-1b,us-east-1c`\).
**LOAD BALANCER SELECTION**

Provide `LOAD_BALANCER_ARN` for an Application Load Balancer or `LOAD_BALANCER_NAME` for a Classic Load Balancer.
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

AWS Load Balancer AZ Check probe fails with an authorization error

The credentials available to the chaos infrastructure do not have the required Elastic Load Balancing permissions in the target region. Confirm that the IAM policy attached to the role or IRSA service account includes elasticloadbalancing:DescribeLoadBalancers, and that any policy condition allows the region passed in REGION.

AWS Load Balancer AZ Check probe cannot find the load balancer

The load balancer did not resolve in the supplied REGION. For an ALB, confirm that LOAD\_BALANCER\_ARN is correct and that you did not also set LOAD\_BALANCER\_NAME. For a CLB, confirm that LOAD\_BALANCER\_NAME is correct. Verify that REGION matches the load balancer region.

AWS Load Balancer AZ Check probe reports a zone is unavailable

One or more zones listed in ZONES are not enabled on the load balancer, or were removed by the injected fault. Confirm that the values in ZONES exactly match the availability zones attached to the load balancer, and that the experiment is expected to keep those zones enabled at the probe's execution phase.
* * *

## Related probe templatesDirect link to heading(related-probe-templates)

The following probe templates validate related resources:
- [AWS EC2 Instance Status Check](../../../../../resilience-testing/chaos-testing/probes/probe-template-library/aws/aws-ec2-instance-status-check.md): Validate the state of EC2 instances.
- [AWS Security Group Rule Check](../../../../../resilience-testing/chaos-testing/probes/probe-template-library/aws/aws-security-group-rule-check.md): Validate that security groups have rules configured.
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
    "elasticloadbalancing:DescribeLoadBalancers"
   ],
   "Resource": "*"
  }
 ]
}
```
```bash
healthchecks -name aws-lb-az
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

AWS Load Balancer AZ Check is a built-in Command Probe template that validates the availability of one or more target availability zones in a given Application Load Balancer \(ALB\) or Classic Load Balancer \(CLB\) during a chaos experiment. Use it to assert that load balancer zone coverage and multi-AZ redundancy hold up while a fault disrupts a zone or the network path to it.

The probe runs the `healthchecks` utility bundled in the chaos probe image, queries the Elastic Load Balancing API, and prints `[Pass]` when the target zones are available on the load balancer. The comparator marks the probe as passed when the output contains `[Pass]`.

**BUILT-IN PROBE TEMPLATE**

This is a built-in Command Probe template that runs on Kubernetes chaos infrastructure. Add it to an experiment from the probe library and customize its inputs. Go to [Built-in probe templates](../../../../../resilience-testing/chaos-testing/probes/probe-templates.md) to browse the full library, or go to [Command probe](../../../../../resilience-testing/chaos-testing/probes/command-probe.md) to understand how command probes work.