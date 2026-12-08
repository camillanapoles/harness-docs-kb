---
title: "dynamodb"
path: /resilience-testing/chaos-testing/chaos-faults/aws/dynamodb.md
depth: 4
in_degree: 2
out_degree: 5
images_b64: 0
---
## FaultsDirect link to heading(faults)

Fault

What it does

Failure type

Reversible

[DynamoDB replication pause](../../../../resilience-testing/chaos-testing/chaos-faults/aws/dynamodb/dynamodb-replication-pause.md)

Pauses replication of a DynamoDB global table through AWS FIS

State

Yes
* * *

## TroubleshootingDirect link to heading(troubleshooting)

A DynamoDB fault finds no replicas

The table is not a global table, or its replicas are in other regions than the fault expects. Check the replicas with `aws dynamodb describe-table --table-name <table>`.

A DynamoDB fault fails to start the FIS experiment

The fault principal is missing an `fis` action or cannot pass the FIS execution role. Allow the `fis` actions and `iam:PassRole` on the execution role.

A fault in this group fails with an AccessDenied error

The IAM principal the fault runs as is missing an action the fault calls. Go to [AWS fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the actions each fault needs.
* * *

## Next stepsDirect link to heading(next-steps)
- Go to [AWS fault authentication](../../../../resilience-testing/chaos-testing/chaos-faults/aws/authentication.md) to set up credentials.
- Go to [AWS](../../../../resilience-testing/chaos-testing/chaos-faults/aws.md) to browse other AWS faults.

| [Previous NLB AZ Down](../../../../resilience-testing/chaos-testing/chaos-faults/aws/load-balancers/nlb-az-down.md) | [Next DynamoDB Replication Pause](../../../../resilience-testing/chaos-testing/chaos-faults/aws/dynamodb/dynamodb-replication-pause.md) |

Last updated 12 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

DynamoDB faults act on DynamoDB global tables. The faults run an AWS Fault Injection Service experiment that pauses replication between replicas, so you can test how applications handle stale reads across regions.