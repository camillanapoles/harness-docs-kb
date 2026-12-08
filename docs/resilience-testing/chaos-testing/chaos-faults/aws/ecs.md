---
title: "ecs"
path: /resilience-testing/chaos-testing/chaos-faults/aws/ecs.md
depth: 4
in_degree: 2
out_degree: 23
images_b64: 0
---
## FaultsDirect link to heading(faults)

The following faults are grouped by failure type.

### ResourceDirect link to heading(resource)

Fault

What it does

Reversible

[ECS container CPU hog](../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-container-cpu-hog.md)

Consumes CPU in containers of ECS tasks

Yes

[ECS container IO stress](../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-container-io-stress.md)

Generates file system IO load in containers of ECS tasks

[ECS container memory hog](../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-container-memory-hog.md)

Consumes memory in containers of ECS tasks

### NetworkDirect link to heading(network)

[ECS container network latency](../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-container-network-latency.md)

Adds latency to network traffic in containers of ECS tasks

[ECS container network loss](../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-container-network-loss.md)

Drops a percentage of packets in containers of ECS tasks

[ECS network restrict](../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-network-restrict.md)

Adds or removes a security group rule for ECS services

### HTTP and APIDirect link to heading(http-and-api)

[ECS container HTTP latency](../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-container-http-latency.md)

Adds latency to HTTP requests in containers of ECS tasks

[ECS container HTTP modify body](../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-container-http-modify-body.md)

Replaces the body of HTTP responses in containers of ECS tasks

[ECS container HTTP reset peer](../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-container-http-reset-peer.md)

Resets HTTP connections in containers of ECS tasks

[ECS container HTTP status code](../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-container-http-status-code.md)

Returns a chosen HTTP status code from containers of ECS tasks

### StateDirect link to heading(state)

[ECS agent stop](../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-agent-stop.md)

Stops the ECS agent on the container instances of a cluster

[ECS instance stop](../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-instance-stop.md)

Stops EC2 container instances of an ECS cluster

Partial

[ECS task scale](../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-task-scale.md)

Changes the desired task count of ECS services

[ECS task stop](../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-task-stop.md)

Stops a percentage of running ECS tasks

### StorageDirect link to heading(storage)

[ECS container volume detach](../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-container-volume-detach.md)

Detaches the EBS volumes attached to ECS tasks

### ConfigurationDirect link to heading(configuration)

[ECS invalid container image](../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-invalid-container-image.md)

Points an ECS service at a task definition with an invalid image

[ECS update container resource limit](../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-update-container-resource-limit.md)

Lowers the CPU and memory limits of containers in an ECS service

[ECS update container timeout](../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-update-container-timeout.md)

Changes the start and stop timeouts of containers in an ECS service

[ECS update task role](../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-update-task-role.md)

Swaps or removes the IAM task role of an ECS service
* * *

## TroubleshootingDirect link to heading(troubleshooting)

An ECS fault finds no target tasks

The cluster name, service name, or `REGION` does not match. Check that `CLUSTER_NAME` is the cluster name, not its ARN, and that the service has running tasks.

An ECS fault leaves the service on a modified task definition

The fault was stopped before it reverted the service. Update the service to the task definition revision it used before the fault, then deregister the revision the fault created.

A fault in this group fails with an AccessDenied error

The IAM principal the fault runs as is missing an action the fault calls. Go to [AWS fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the actions each fault needs.
* * *

## Next stepsDirect link to heading(next-steps)
- Go to [AWS fault authentication](../../../../resilience-testing/chaos-testing/chaos-faults/aws/authentication.md) to set up credentials.
- Go to [AWS](../../../../resilience-testing/chaos-testing/chaos-faults/aws.md) to browse other AWS faults.

| [Previous Windows EC2 Process Kill](../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/windows-ec2-process-kill.md) | [Next ECS Agent Stop](../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-agent-stop.md) |

Last updated 12 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

ECS faults act on ECS tasks, services, and container instances. Some stop tasks or agents through the ECS API; others run inside the containers through SSM on the container instance, or update the task definition and redeploy the service. Use them to test service scheduling, task replacement, and dependent services when a container degrades.