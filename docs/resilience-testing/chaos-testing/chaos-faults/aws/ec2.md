---
title: "ec2"
path: /resilience-testing/chaos-testing/chaos-faults/aws/ec2.md
depth: 4
in_degree: 0
out_degree: 23
images_b64: 0
---
## FaultsDirect link to heading(faults)

The following faults are grouped by failure type.

### ResourceDirect link to heading(resource)

Fault

What it does

Reversible

[EC2 CPU hog](../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-cpu-hog.md)

Consumes CPU on EC2 instances

Yes

[EC2 IO stress](../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-io-stress.md)

Generates file system IO load on EC2 instances

[EC2 memory hog](../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-memory-hog.md)

Consumes memory on EC2 instances

[Windows EC2 CPU hog](../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/windows-ec2-cpu-hog.md)

Consumes CPU on Windows EC2 instances

[Windows EC2 memory hog](../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/windows-ec2-memory-hog.md)

Consumes memory on Windows EC2 instances

### NetworkDirect link to heading(network)

[EC2 DNS chaos](../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-dns-chaos.md)

Fails DNS resolution for target hostnames on EC2 instances

[EC2 network latency](../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-network-latency.md)

Adds latency to outbound traffic on EC2 instances

[EC2 network loss](../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-network-loss.md)

Drops a percentage of outbound packets on EC2 instances

[Windows EC2 blackhole chaos](../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/windows-ec2-blackhole-chaos.md)

Blocks traffic to target hosts on Windows EC2 instances

[Windows EC2 network latency](../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/windows-ec2-network-latency.md)

Adds latency to traffic on Windows EC2 instances

[Windows EC2 network loss](../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/windows-ec2-network-loss.md)

Drops a percentage of packets on Windows EC2 instances

### HTTP and APIDirect link to heading(http-and-api)

[EC2 HTTP latency](../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-http-latency.md)

Adds latency to HTTP responses on a port of EC2 instances

[EC2 HTTP modify body](../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-http-modify-body.md)

Replaces the body of HTTP responses on EC2 instances

[EC2 HTTP modify header](../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-http-modify-header.md)

Adds, changes, or removes HTTP headers on EC2 instances

[EC2 HTTP reset peer](../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-http-reset-peer.md)

Resets HTTP connections on a port of EC2 instances

[EC2 HTTP status code](../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-http-status-code.md)

Rewrites the status code of HTTP responses on EC2 instances

### StateDirect link to heading(state)

[EC2 process kill](../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-process-kill.md)

Kills processes by PID on EC2 instances

Partial

[EC2 stop by ID](../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-stop-by-id.md)

Stops EC2 instances selected by ID

[EC2 stop by tag](../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-stop-by-tag.md)

Stops a percentage of EC2 instances selected by tag

[Windows EC2 process kill](../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/windows-ec2-process-kill.md)

Kills processes by PID or name on Windows EC2 instances
* * *

## TroubleshootingDirect link to heading(troubleshooting)

An EC2 fault finds no target instances

The instance IDs or the `EC2_INSTANCE_TAG` value do not match running instances in `REGION`. Check them with `aws ec2 describe-instances --region <region>`. Stopped instances are not targeted.

A fault that runs on the instance times out waiting for the SSM command

The SSM agent is not running on the instance, or the instance profile does not allow SSM. Check that the instance appears as **Online** in **Systems Manager** > **Fleet Manager**. If it does not, start the agent and attach the `AmazonSSMManagedInstanceCore` policy to the instance profile.

A fault in this group fails with an AccessDenied error

The IAM principal the fault runs as is missing an action the fault calls. Go to [AWS fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the actions each fault needs.
* * *

## Next stepsDirect link to heading(next-steps)
- Go to [AWS fault authentication](../../../../resilience-testing/chaos-testing/chaos-faults/aws/authentication.md) to set up credentials.
- Go to [AWS](../../../../resilience-testing/chaos-testing/chaos-faults/aws.md) to browse other AWS faults.

| [Previous AWS Fault Permissions](../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) | [Next EC2 CPU Hog](../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-cpu-hog.md) |

Last updated 12 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

EC2 faults act on EC2 instances. State faults stop instances through the EC2 API; the other faults run on the instance through AWS Systems Manager to stress resources, disrupt network and HTTP traffic, or kill processes. Use them to test Auto Scaling replacement, health checks, and how dependent services behave when an instance degrades.