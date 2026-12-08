---
title: "fargate"
path: /resilience-testing/chaos-testing/chaos-faults/aws/fargate.md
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

[ECS Fargate CPU hog](../../../../resilience-testing/chaos-testing/chaos-faults/aws/fargate/ecs-fargate-cpu-hog.md)

Consumes CPU in Fargate tasks through a stress sidecar

Resource

Yes

[ECS Fargate memory hog](../../../../resilience-testing/chaos-testing/chaos-faults/aws/fargate/ecs-fargate-memory-hog.md)

Consumes memory in Fargate tasks through a stress sidecar
* * *

## TroubleshootingDirect link to heading(troubleshooting)

A Fargate fault fails because the task CPU or memory is invalid

Adding the sidecar took the task definition outside the CPU and memory combinations Fargate allows. Raise the task-level CPU or memory in the base task definition, or lower the stress the fault applies.

The service is left on the chaos task definition revision

The fault was stopped before it restored the service. Update the service to the original revision with `aws ecs update-service`, then deregister the chaos revision.

A fault in this group fails with an AccessDenied error

The IAM principal the fault runs as is missing an action the fault calls. Go to [AWS fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the actions each fault needs.
* * *

## Next stepsDirect link to heading(next-steps)
- Go to [AWS fault authentication](../../../../resilience-testing/chaos-testing/chaos-faults/aws/authentication.md) to set up credentials.
- Go to [AWS](../../../../resilience-testing/chaos-testing/chaos-faults/aws.md) to browse other AWS faults.

| [Previous ECS Update Task Role](../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-update-task-role.md) | [Next ECS Fargate CPU Hog](../../../../resilience-testing/chaos-testing/chaos-faults/aws/fargate/ecs-fargate-cpu-hog.md) |

Last updated 12 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Fargate faults act on ECS tasks that run on AWS Fargate, where there is no host to reach. The faults register a task definition revision with a stress sidecar, roll the service onto it, and restore the original revision when the fault ends. Use them to test task sizing and autoscaling on Fargate.