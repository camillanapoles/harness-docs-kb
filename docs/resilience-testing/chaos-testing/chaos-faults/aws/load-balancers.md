---
title: "load-balancers"
path: /resilience-testing/chaos-testing/chaos-faults/aws/load-balancers.md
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

[ALB AZ down](../../../../resilience-testing/chaos-testing/chaos-faults/aws/load-balancers/alb-az-down.md)

Detaches availability zones from an Application Load Balancer

Network

Yes

[CLB AZ down](../../../../resilience-testing/chaos-testing/chaos-faults/aws/load-balancers/clb-az-down.md)

Disables availability zones on a Classic Load Balancer

[NLB AZ down](../../../../resilience-testing/chaos-testing/chaos-faults/aws/load-balancers/nlb-az-down.md)

Detaches availability zones from a Network Load Balancer
* * *

## TroubleshootingDirect link to heading(troubleshooting)

A load balancer fault fails because a zone cannot be removed

An Application Load Balancer must keep subnets in at least two availability zones. Target fewer zones, so that at least two remain attached.

A fault in this group fails with an AccessDenied error

The IAM principal the fault runs as is missing an action the fault calls. Go to [AWS fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the actions each fault needs.
* * *

## Next stepsDirect link to heading(next-steps)
- Go to [AWS fault authentication](../../../../resilience-testing/chaos-testing/chaos-faults/aws/authentication.md) to set up credentials.
- Go to [AWS](../../../../resilience-testing/chaos-testing/chaos-faults/aws.md) to browse other AWS faults.

| [Previous EBS Loss by Tag](../../../../resilience-testing/chaos-testing/chaos-faults/aws/ebs/ebs-loss-by-tag.md) | [Next ALB AZ Down](../../../../resilience-testing/chaos-testing/chaos-faults/aws/load-balancers/alb-az-down.md) |

Last updated 12 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Load balancer faults detach one or more availability zones from an Application, Network, or Classic Load Balancer, so traffic reaches only the remaining zones. Use them to test zone redundancy and capacity in the remaining zones.