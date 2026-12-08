---
title: "ebs"
path: /resilience-testing/chaos-testing/chaos-faults/aws/ebs.md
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

[EBS loss by ID](../../../../resilience-testing/chaos-testing/chaos-faults/aws/ebs/ebs-loss-by-id.md)

Detaches an EBS volume selected by ID

Storage

Yes

[EBS loss by tag](../../../../resilience-testing/chaos-testing/chaos-faults/aws/ebs/ebs-loss-by-tag.md)

Detaches a percentage of EBS volumes selected by tag
* * *

## TroubleshootingDirect link to heading(troubleshooting)

An EBS volume does not reattach after the fault

The volume was detached while the instance was stopping, or the device name is now in use. Attach the volume again with `aws ec2 attach-volume` and the device name it had before the fault.

A fault in this group fails with an AccessDenied error

The IAM principal the fault runs as is missing an action the fault calls. Go to [AWS fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the actions each fault needs.
* * *

## Next stepsDirect link to heading(next-steps)
- Go to [AWS fault authentication](../../../../resilience-testing/chaos-testing/chaos-faults/aws/authentication.md) to set up credentials.
- Go to [AWS](../../../../resilience-testing/chaos-testing/chaos-faults/aws.md) to browse other AWS faults.

| [Previous RDS Instance Reboot](../../../../resilience-testing/chaos-testing/chaos-faults/aws/rds/rds-instance-reboot.md) | [Next EBS Loss by ID](../../../../resilience-testing/chaos-testing/chaos-faults/aws/ebs/ebs-loss-by-id.md) |

Last updated 12 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

EBS faults act on EBS volumes attached to EC2 instances. The faults detach a volume and reattach it after the chaos duration. Use them to test how applications and file systems handle a lost disk.