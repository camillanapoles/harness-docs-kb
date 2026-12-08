---
title: "networking"
path: /resilience-testing/chaos-testing/chaos-faults/aws/networking.md
depth: 4
in_degree: 2
out_degree: 7
images_b64: 0
---
## FaultsDirect link to heading(faults)

Fault

What it does

Failure type

Reversible

[AZ blackhole](../../../../resilience-testing/chaos-testing/chaos-faults/aws/networking/az-blackhole.md)

Isolates the subnets of availability zones with a deny-all network ACL

Network

Yes

[Resource access restrict](../../../../resilience-testing/chaos-testing/chaos-faults/aws/networking/resource-access-restrict.md)

Revokes the ingress or egress rules of security groups

[VPC route misconfiguration](../../../../resilience-testing/chaos-testing/chaos-faults/aws/networking/vpc-route-misconfiguration.md)

Deletes routes for target CIDRs from VPC route tables
* * *

## TroubleshootingDirect link to heading(troubleshooting)

A networking fault leaves the original network ACL or route unrestored

The fault was stopped before it reverted the change. Reassociate the original network ACL with the subnet, or recreate the deleted route, then delete the network ACL the fault created.

A fault in this group fails with an AccessDenied error

The IAM principal the fault runs as is missing an action the fault calls. Go to [AWS fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the actions each fault needs.
* * *

## Next stepsDirect link to heading(next-steps)
- Go to [AWS fault authentication](../../../../resilience-testing/chaos-testing/chaos-faults/aws/authentication.md) to set up credentials.
- Go to [AWS](../../../../resilience-testing/chaos-testing/chaos-faults/aws.md) to browse other AWS faults.

| [Previous DynamoDB Replication Pause](../../../../resilience-testing/chaos-testing/chaos-faults/aws/dynamodb/dynamodb-replication-pause.md) | [Next AZ Blackhole](../../../../resilience-testing/chaos-testing/chaos-faults/aws/networking/az-blackhole.md) |

Last updated 12 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Networking faults change VPC configuration. The faults replace network ACLs to black-hole a subnet, remove routes from a route table, or change security group rules to block access to a resource. Use them to test zone failover and how services handle lost network paths.