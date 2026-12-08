---
title: "rds"
path: /resilience-testing/chaos-testing/chaos-faults/aws/rds.md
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

[RDS instance delete](../../../../resilience-testing/chaos-testing/chaos-faults/aws/rds/rds-instance-delete.md)

Deletes RDS DB instances

State

No

[RDS instance reboot](../../../../resilience-testing/chaos-testing/chaos-faults/aws/rds/rds-instance-reboot.md)

Reboots RDS DB instances, with or without failover

Yes
* * *

## TroubleshootingDirect link to heading(troubleshooting)

An RDS fault fails because the instance is not available

The instance is in a state such as `modifying` or `backing-up`, which does not accept a reboot. Wait for the instance status to be `available`, then run the fault again.

A fault in this group fails with an AccessDenied error

The IAM principal the fault runs as is missing an action the fault calls. Go to [AWS fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the actions each fault needs.
* * *

## Next stepsDirect link to heading(next-steps)
- Go to [AWS fault authentication](../../../../resilience-testing/chaos-testing/chaos-faults/aws/authentication.md) to set up credentials.
- Go to [AWS](../../../../resilience-testing/chaos-testing/chaos-faults/aws.md) to browse other AWS faults.

| [Previous Lambda Update Role Permission](../../../../resilience-testing/chaos-testing/chaos-faults/aws/lambda/lambda-update-role-permission.md) | [Next RDS Instance Delete](../../../../resilience-testing/chaos-testing/chaos-faults/aws/rds/rds-instance-delete.md) |

Last updated 12 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

RDS faults act on RDS database instances and Aurora cluster members. The faults reboot or delete an instance so you can observe failover to a standby or a reader and how connections recover.