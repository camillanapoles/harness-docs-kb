---
title: "index"
path: /resilience-testing/chaos-testing/probes/probe-template-library/aws/index.md
depth: 5
in_degree: 1
out_degree: 7
images_b64: 0
---
## AWS EC2 instance status checkDirect link to heading(aws-ec2-instance-status-check)

Validates the current state of an EC2 instance. This probe checks if the specified EC2 instance\(s\) are in the expected state. At least one of `EC2_INSTANCE_ID` or `EC2_INSTANCE_TAG` must be provided.

**Key environment variables:**
- `EC2_INSTANCE_ID`: Comma-separated list of EC2 instance IDs \(either this or `EC2_INSTANCE_TAG` required\)
- `EC2_INSTANCE_TAG`: Comma-separated list of EC2 instance tags \(either this or `EC2_INSTANCE_ID` required\)
- `REGION`: AWS region where the EC2 instances are located

Use cases
- Verify EC2 instances remain running during chaos experiments
- Validate instance state transitions after fault injection
- Monitor instance health in multi-AZ deployments
- Ensure auto-scaling groups maintain healthy instances

[View details](../../../../../resilience-testing/chaos-testing/probes/probe-template-library/aws/aws-ec2-instance-status-check.md)

## AWS ECS service status checkDirect link to heading(aws-ecs-service-status-check)

Validates the status of an Amazon ECS service. This probe checks if the specified ECS service has reached the desired state \(e.g., running tasks count matches desired count\) within the given timeout.
- `CLUSTER_NAME`: Name of the ECS cluster containing the service
- `SERVICE_NAMES`: Comma-separated list of ECS service names to check
- `REGION`: AWS region where the ECS cluster is located

Use cases
- Ensure ECS services maintain desired task count during failures
- Validate service auto-scaling behavior during load changes
- Monitor service health during container chaos experiments
- Verify service deployment and rollback operations

[View details](../../../../../resilience-testing/chaos-testing/probes/probe-template-library/aws/aws-ecs-service-status-check.md)

## AWS Lambda function status checkDirect link to heading(aws-lambda-function-status-check)
- `FUNCTION_NAME`: Name of the Lambda function to check
- `REGION`: AWS region where the Lambda function is located

Use cases
- Verify Lambda functions remain active during chaos experiments
- Validate function availability after configuration changes
- Monitor serverless application health and readiness
- Ensure functions are deployable and invocable

[View details](../../../../../resilience-testing/chaos-testing/probes/probe-template-library/aws/aws-lambda-function-status-check.md)

## AWS load balancer AZ checkDirect link to heading(aws-load-balancer-az-check)
- `LOAD_BALANCER_ARN`: ARN of the ALB to check \(required for ALB\)
- `LOAD_BALANCER_NAME`: Name of the CLB to check \(required for CLB\)
- `REGION`: AWS region where the load balancer is located
- `ZONES`: Comma-separated list of Availability Zones to check

Use cases
- Verify load balancer AZ configuration during AZ failures
- Validate traffic distribution across availability zones
- Monitor load balancer health during network chaos experiments
- Ensure multi-AZ redundancy is maintained

[View details](../../../../../resilience-testing/chaos-testing/probes/probe-template-library/aws/aws-load-balancer-az-check.md)

## AWS security group rule checkDirect link to heading(aws-security-group-rule-check)

Validates the presence of rules in AWS security groups. This probe checks if the specified security groups have any rules configured. It can be used to verify that security groups are not left open.
- `SECURITY_GROUP_IDS`: Comma-separated list of security group IDs to check
- `REGION`: AWS region where the security groups are located

Use cases
- Validate security group configurations remain intact during chaos
- Verify network access rules are properly configured
- Monitor security posture during infrastructure changes
- Ensure security groups are not accidentally left without rules

[View details](../../../../../resilience-testing/chaos-testing/probes/probe-template-library/aws/aws-security-group-rule-check.md)
* * *

## Next stepsDirect link to heading(next-steps)

Add one of these templates to an experiment as a Command probe:
- [Built-in probe templates](../../../../../resilience-testing/chaos-testing/probes/probe-templates.md): Use a built-in template in a chaos experiment and customize its inputs.
- [Command probe](../../../../../resilience-testing/chaos-testing/probes/command-probe.md): Configure the shell command, comparator, and run properties a template is built on.

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Pre-built Command Probe templates for validating AWS infrastructure health and status during chaos experiments. These templates help you quickly set up probes to monitor AWS resources like EC2 instances, ECS services, Lambda functions, and more.

Here are AWS probe templates that you can use in your chaos experiments.

**AWS EC2 Instance Status Check**

Validates the current state of an EC2 instance. This probe checks if the specified EC2 instance\(s\) are in the expected state.

ec2 instance status health-check

**AWS ECS Service Status Check**

Validates the status of an Amazon ECS service. This probe checks if the specified ECS service has reached the desired state.

ecs service status scaling

**AWS Lambda Function Status Check**

This probe checks if a Lambda function exists and is in the 'Active' state.

lambda function status serverless

**AWS Load Balancer AZ Check**

Validates the availability of target availability zone\(s\) in the given ALB or CLB.

load-balancer alb clb availability-zone

**AWS Security Group Rule Check**

Validates the presence of rules in AWS security groups.

security-group rules network access-control