---
title: "ssm"
path: /resilience-testing/chaos-testing/chaos-faults/aws/ssm.md
depth: 4
in_degree: 2
out_degree: 6
images_b64: 0
---
## FaultsDirect link to heading(faults)

Fault

What it does

Failure type

Reversible

[SSM chaos by ID](../../../../resilience-testing/chaos-testing/chaos-faults/aws/ssm/ssm-chaos-by-id.md)

Runs your SSM document on EC2 instances selected by ID

State

Partial

[SSM chaos by tag](../../../../resilience-testing/chaos-testing/chaos-faults/aws/ssm/ssm-chaos-by-tag.md)

Runs your SSM document on EC2 instances selected by tag
* * *

## TroubleshootingDirect link to heading(troubleshooting)

A fault that runs on the instance times out waiting for the SSM command

The SSM agent is not running on the instance, or the instance profile does not allow SSM. Check that the instance appears as **Online** in **Systems Manager** > **Fleet Manager**. If it does not, start the agent and attach the `AmazonSSMManagedInstanceCore` policy to the instance profile.

An SSM fault fails because the document is not found

The document name is wrong or the document is in another region. Check it with `aws ssm describe-document --name <name> --region <region>`.

A fault in this group fails with an AccessDenied error

The IAM principal the fault runs as is missing an action the fault calls. Go to [AWS fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the actions each fault needs.
* * *

## Next stepsDirect link to heading(next-steps)
- Go to [AWS fault authentication](../../../../resilience-testing/chaos-testing/chaos-faults/aws/authentication.md) to set up credentials.
- Go to [AWS](../../../../resilience-testing/chaos-testing/chaos-faults/aws.md) to browse other AWS faults.

| [Previous VPC Route Misconfiguration](../../../../resilience-testing/chaos-testing/chaos-faults/aws/networking/vpc-route-misconfiguration.md) | [Next SSM Chaos by ID](../../../../resilience-testing/chaos-testing/chaos-faults/aws/ssm/ssm-chaos-by-id.md) |

Last updated 12 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

SSM faults run a Systems Manager document on EC2 instances, so you can inject chaos that the built-in faults do not cover. Use them to bring your own chaos script while Harness handles targeting, duration, and probes.