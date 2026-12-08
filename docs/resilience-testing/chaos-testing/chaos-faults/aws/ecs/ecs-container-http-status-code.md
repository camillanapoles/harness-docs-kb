---
title: "ecs-container-http-status-code"
path: /resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-container-http-status-code.md
depth: 5
in_degree: 5
out_degree: 11
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **5xx handling:** When the service returns 503, do clients retry with appropriate backoff and does the circuit breaker engage?
- **4xx handling:** When the service returns 404 or 401 unexpectedly, do clients surface a clear error and stop retrying?
- **Redirect handling:** When the service returns 302, do clients follow the redirect safely?
- **Load balancer health checks:** Does the target group mark the affected tasks unhealthy and route traffic away?
- **Monitoring fidelity:** Do alarms on `HTTPCode_Target_5XX_Count` \(or equivalent\) fire as expected?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **Target ECS service or cluster:** `CLUSTER_NAME` exists in `REGION` and uses the EC2 launch type.
- **Container instances are SSM-managed.**
- **ECS container metadata enabled.**

### PermissionsDirect link to heading(permissions)

The IAM principal the fault authenticates as needs the following AWS actions.

Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the combined permissions that cover every AWS fault.

### AuthenticationDirect link to heading(authentication)

The fault authenticates with a Harness file secret in `AWS_AUTHENTICATION_SECRET`, an IAM role for the chaos service account \(IRSA\), or a role in `ASSUME_ROLE_ARN`. Go to [AWS fault authentication](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/authentication.md) to set one up.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add ECS container HTTP status code to an experiment in Chaos Studio.

**Required**

Tunable

Description

Default

`CLUSTER_NAME`

Name of the target ECS cluster.

`REGION`

AWS region that hosts the ECS cluster \(for example `us-east-1`\).

**Targeting**

`SERVICE_NAME`

Name of the target ECS service. When set, the fault selects `TASK_REPLICA_AFFECTED_PERC` of the service's running tasks.

`""`

`TASK_REPLICA_ID`

ID of a specific task replica to target.

`""`

`TASK_REPLICA_AFFECTED_PERC`

Percentage of running tasks to affect when `SERVICE_NAME` is set.

`100`

**Chaos**

`STATUS_CODE`

HTTP status code the proxy returns for every intercepted request \(for example `503`, `404`, `429`\).

`503`

`MODIFY_RESPONSE_BODY`

When `true`, the proxy also replaces the response body with a chaos string aligned with the status code. When `false`, the original body is forwarded with the chaos status code.

`true`

`TARGET_SERVICE_PORT`

TCP port the affected container serves on.

`80`

`PROXY_PORT`

Port the chaos proxy listens on inside the container.

`20000`

`NETWORK_INTERFACE`

Network interface inside the container on which to install the redirect rules. `auto` discovers the primary interface.

`auto`

`TOTAL_CHAOS_DURATION`

Duration of the fault in seconds.

`60`

`INSTALL_DEPENDENCIES`

Install the proxy and networking tooling on each container instance if missing.

`SEQUENCE`

Order in which multiple tasks are affected: `parallel` installs the proxy on all selected tasks at once; `serial` does so one at a time.

`parallel`

**Authentication**

`ASSUME_ROLE_ARN`

ARN of an IAM role to assume on top of the base credentials. Leave empty to use the base credentials directly.

`""`

`AWS_AUTHENTICATION_SECRET`

Identifier of the **File Secret in Harness Secret Manager** that contains the AWS credentials file. Not required when using IRSA.

`""`

The fault also supports the [common tunables](../../../../../resilience-testing/chaos-testing/chaos-faults/common-tunables.md) shared by every fault.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The fault resolves the running tasks for `SERVICE_NAME` \(or the explicit `TASK_REPLICA_ID`\), picks `TASK_REPLICA_AFFECTED_PERC` of them, and dispatches a transparent HTTP proxy via AWS Systems Manager Run Command into the affected container. New HTTP requests on `TARGET_SERVICE_PORT` are redirected through the proxy on `PROXY_PORT`; the proxy returns `STATUS_CODE` \(and a chaos body when `MODIFY_RESPONSE_BODY=true`\) without forwarding the request to the application. After `TOTAL_CHAOS_DURATION` seconds the proxy is stopped and the redirect rules are removed.
- HTTP clients of the affected containers receive `STATUS_CODE` for every request.
- Load balancers and ingress controllers that key health off status code may mark the tasks unhealthy.
- Client-side error counters \(5xx, 4xx\) rise; retries and circuit breakers may engage.
- Application logs on the server side do not show the requests because the proxy short-circuits them.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **HTTP status code:** Use an [HTTP probe](../../../../../resilience-testing/chaos-testing/probes/http-probe.md) and assert the expected `STATUS_CODE` during the chaos window.
- **Client error counters:** Use a [Prometheus probe](../../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on client-side 5xx/4xx counters.
- **Circuit breaker state:** Use a Prometheus probe on circuit breaker open/closed counters.
- **Load balancer health:** Use a Prometheus probe on `aws_applicationelb_unhealthy_host_count` to confirm the LB detected the failure.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the chaos status code is returned:
1. Probe with curl.
The status code should equal `STATUS_CODE` during the chaos window.
2. Inspect the redirect rules on the host \(via SSM\).
3. Inspect SSM command status.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The chaos pod stops the proxy and removes the redirect rules on each host.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio cancels the SSM command and removes the proxy.
- **Manual recovery:** If the fault exits before cleanup, remove the redirect rules and kill the proxy process via SSM.
- **Workload recovery:** Clients that opened circuit breakers during the chaos window need their breakers to close before they retry normally; consult the breaker's reset policy.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **EC2 launch type only.**
- **Container metadata must be enabled.**
- **SSM-managed hosts only.**
- **Linux-only.**
- **HTTPS terminated inside the container is not supported.**
- **One port per experiment:** The proxy intercepts only `TARGET_SERVICE_PORT`.
- **Cross-region targeting:** A single experiment targets one region \(the value of `REGION`\).
* * *

## TroubleshootingDirect link to heading(troubleshooting)

ECS container HTTP status code fails with AccessDeniedException

The credentials supplied to the chaos pod do not have the required ECS or SSM permissions. Confirm the IAM policy attached to the user, role, or IRSA service account includes `ecs:DescribeServices`, `ecs:DescribeTasks`, `ssm:SendCommand`, and `ssm:GetCommandInvocation`. Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the actions each fault needs.

Client still sees the original status code during the chaos window

The most common causes are: the client connects on a different port \(set `TARGET_SERVICE_PORT` correctly\); the client used a pre-existing pooled connection that escaped the proxy; the request goes through a CDN or cache that returned a cached response; or the proxy could not install the redirect rule \(check `NETWORK_INTERFACE`\). Force a fresh connection from the client and disable caching for the test.

Load balancer takes the entire service offline during the chaos window

If you set `TASK_REPLICA_AFFECTED_PERC=100` and `STATUS_CODE` in the 5xx range, the target group will mark every task unhealthy and the load balancer will fail all requests. Lower `TASK_REPLICA_AFFECTED_PERC` to a fraction \(for example `33`\) so the experiment is realistic without an outage, or use a non-5xx `STATUS_CODE` that does not affect target health.

Redirect rules remain after the chaos window

If the cleanup SSM command failed, the iptables `PREROUTING` redirect rules may persist on the container instance. Send an SSM `AWS-RunShellScript` command to the affected container instance that flushes the iptables `nat` `PREROUTING` chain. The exact command is recorded in the chaos pod logs.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [ECS container HTTP latency](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-container-http-latency.md): Delay the response instead of overriding the status.
- [ECS container HTTP modify body](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-container-http-modify-body.md): Modify the body instead of the status.
- [ECS container HTTP reset peer](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-container-http-reset-peer.md): Reset the connection instead of returning a chaos status.

| [Previous ECS Container HTTP Reset Peer](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-container-http-reset-peer.md) | [Next ECS Container IO Stress](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-container-io-stress.md) |

Last updated 12 days ago

Was this helpful?
```
{
 "Version": "2012-10-17",
 "Statement": [
  {
   "Effect": "Allow",
   "Action": [
    "ecs:DescribeClusters",
    "ecs:DescribeServices",
    "ecs:DescribeTasks",
    "ecs:ListTasks",
    "ecs:ListContainerInstances",
    "ecs:DescribeContainerInstances"
   ],
   "Resource": "*"
  },
  {
   "Effect": "Allow",
   "Action": [
    "ssm:SendCommand",
    "ssm:CancelCommand",
    "ssm:GetCommandInvocation",
    "ssm:DescribeInstanceInformation",
    "ssm:CreateDocument",
    "ssm:DeleteDocument"
   ],
   "Resource": "*"
  },
  {
   "Effect": "Allow",
   "Action": [
    "ec2:DescribeInstances",
    "ec2messages:AcknowledgeMessage",
    "ec2messages:DeleteMessage",
    "ec2messages:FailMessage",
    "ec2messages:GetEndpoint",
    "ec2messages:GetMessages",
    "ec2messages:SendReply"
   ],
   "Resource": "*"
  }
 ]
}
```
```bash
curl -i http://<service-endpoint>:<port>/
```
```bash
aws ssm send-command \

 --region <region> \

 --document-name AWS-RunShellScript \

 --instance-ids <container-instance-id> \

 --parameters 'commands=["iptables -t nat -L PREROUTING -n"]'
```
```bash
aws ssm list-command-invocations --region <region> --details --filters "key=Status,value=InProgress"
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

ECS container HTTP status code returns the configured HTTP `STATUS_CODE` \(and optionally rewrites the body when `MODIFY_RESPONSE_BODY=true`\) for every request on `TARGET_SERVICE_PORT` inside a percentage of running ECS tasks \(EC2 launch type\) for a configurable duration. The fault interposes a transparent HTTP proxy on the container instance, scoped to the target container via ECS container metadata and dispatched via AWS Systems Manager Run Command.

Use ECS container HTTP status code to test how HTTP clients behave when the service returns an unexpected status code \(5xx outage, 4xx client error, 3xx redirect\): whether retries engage, whether circuit breakers protect downstream systems, and whether dashboards and alarms correctly identify the failure mode.

Property

Value

**Fault ID**

`ecs-container-http-status-code`

**Target**

Containers in ECS tasks on the EC2 launch type

**Failure type**

HTTP and API

**Chaos infrastructure**

Kubernetes

**Supported environments**

All except Amazon ECS on Fargate launch type, HTTPS terminated inside the container, and Windows container instances

**Reversible**

Yes. The fault removes its HTTP proxy when it ends.