---
title: "ecs-container-http-latency"
path: /resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-container-http-latency.md
depth: 5
in_degree: 7
out_degree: 11
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Client timeout tuning:** When the service responds `LATENCY` ms slower, do client timeouts fire correctly without breaking upstream callers?
- **Retry storm risk:** Do retries amplify the latency into an outage, or does an exponential backoff calm the system?
- **Synchronous call chains:** For services with deep call graphs, does the added latency push end-to-end latency over SLO?
- **Customer experience:** Does the user-facing application surface the increased latency clearly, or does it appear to hang?
- **Downstream isolation:** Does the slow service affect dependents in unexpected ways \(thread pools, connection pools, queues\)?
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

Configure the following tunables when you add ECS container HTTP latency to an experiment in Chaos Studio.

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

ID of a specific task replica to target \(overrides `SERVICE_NAME` and percentage selection\).

`""`

`TASK_REPLICA_AFFECTED_PERC`

Percentage of running tasks to affect when `SERVICE_NAME` is set.

`100`

**Chaos**

`LATENCY`

Latency to inject in milliseconds.

`2000`

`TARGET_SERVICE_PORT`

TCP port the affected container serves on.

`80`

`PROXY_PORT`

Port the chaos proxy listens on inside the container. Choose a port not used by the application.

`20000`

`NETWORK_INTERFACE`

Network interface inside the container on which to install the redirect rules. `auto` discovers the primary interface.

`auto`

`TOTAL_CHAOS_DURATION`

Duration of the fault in seconds.

`60`

`INSTALL_DEPENDENCIES`

Install the proxy and networking tooling on each container instance if missing.

`true`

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

The fault resolves the running tasks for `SERVICE_NAME` \(or the explicit `TASK_REPLICA_ID`\), picks `TASK_REPLICA_AFFECTED_PERC` of them, and dispatches a transparent HTTP proxy via AWS Systems Manager Run Command into the affected container. New HTTP requests on `TARGET_SERVICE_PORT` are redirected through the proxy on `PROXY_PORT`, delayed by `LATENCY` ms, and forwarded to the application. After `TOTAL_CHAOS_DURATION` seconds, the proxy is stopped and the redirect rules are removed.
- New HTTP requests on `TARGET_SERVICE_PORT` to the affected containers see a response latency of approximately `LATENCY` ms \(one-way\).
- TCP latency below the HTTP layer is unaffected.
- Application latency dashboards show the increase on the affected service.
- Client timeouts below `LATENCY` ms trigger; retries may follow.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **HTTP latency:** Use an [HTTP probe](../../../../../resilience-testing/chaos-testing/probes/http-probe.md) and assert percentile latency rises by approximately `LATENCY` ms during the fault.
- **Timeout failures:** Use a [Prometheus probe](../../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on client-side timeout counters.
- **Retry counters:** Use a Prometheus probe on client-side retry counters to detect retry storms.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm HTTP latency rose and recovered:
1. Probe the endpoint with curl.
Response time should rise by approximately `LATENCY` ms during the chaos window.
2. Inspect the redirect rules on the host \(via SSM\).
You should see rules redirecting `TARGET_SERVICE_PORT` to `PROXY_PORT` during the chaos window.
3. Inspect SSM command status.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The chaos pod stops the proxy and removes the redirect rules on each host.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio cancels the SSM command and removes the proxy.
- **Manual recovery:** If the fault exits before cleanup, remove the redirect rules with `iptables -t nat -D PREROUTING ...` \(via SSM\) and kill the proxy process on the affected hosts.
- **Workload recovery:** Requests in flight during the chaos window may already have timed out; client code is responsible for retry.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **EC2 launch type only.**
- **Container metadata must be enabled.**
- **SSM-managed hosts only.**
- **Linux-only.**
- **HTTPS terminated inside the container is not supported.**
- **One port per experiment:** The proxy intercepts only `TARGET_SERVICE_PORT`. To affect multiple ports, run multiple experiments.
- **Cross-region targeting:** A single experiment targets one region \(the value of `REGION`\).
* * *

## TroubleshootingDirect link to heading(troubleshooting)

ECS container HTTP latency fails with AccessDeniedException

The credentials supplied to the chaos pod do not have the required ECS or SSM permissions. Confirm the IAM policy attached to the user, role, or IRSA service account includes `ecs:DescribeServices`, `ecs:DescribeTasks`, `ssm:SendCommand`, and `ssm:GetCommandInvocation`. Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the actions each fault needs.

ECS container HTTP latency reports PROXY\_PORT is in use

Choose a different `PROXY_PORT` that is not used by your application or any sidecar inside the container. The default `20000` works in most environments. Verify free ports inside the container by running `ss -ltn` via SSM on the host.

Probe shows no extra latency during the chaos window

The most common causes are: the request bypasses the proxy because the client connected to a different port \(set `TARGET_SERVICE_PORT` to the actual application port\); the request uses HTTPS terminated inside the container \(the proxy cannot intercept TLS\); the proxy could not install the iptables redirect rule \(check `NETWORK_INTERFACE`\); or the load balancer routed traffic away from the affected tasks. Inspect the chaos pod logs for proxy startup errors.

Redirect rules remain after the chaos window

If the cleanup SSM command failed, the iptables `PREROUTING` redirect rules may persist on the container instance. Send an SSM `AWS-RunShellScript` command to the affected container instance that flushes the iptables `nat` `PREROUTING` chain. Be cautious if the host has other iptables rules in `PREROUTING`. The exact command is recorded in the chaos pod logs.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [ECS container HTTP modify body](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-container-http-modify-body.md): Modify the HTTP response body instead of delaying it.
- [ECS container HTTP status code](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-container-http-status-code.md): Return a chaos status code instead of the actual response.
- [EC2 HTTP latency](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-http-latency.md): HTTP latency at the EC2 host level instead of the container.

| [Previous ECS Container CPU Hog](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-container-cpu-hog.md) | [Next ECS Container HTTP Modify Body](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-container-http-modify-body.md) |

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
curl -w "@curl-format.txt" -o /dev/null -s http://<service-endpoint>:<port>/healthz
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

ECS container HTTP latency adds `LATENCY` milliseconds of latency to inbound HTTP traffic on `TARGET_SERVICE_PORT` inside a percentage of running ECS tasks \(EC2 launch type\) for a configurable duration. The fault interposes a transparent HTTP proxy on the container instance, scoped to the target container via ECS container metadata and dispatched via AWS Systems Manager Run Command. Unlike `ecs-container-network-latency`, the fault affects only HTTP traffic on the specified port; other traffic is untouched.

Use ECS container HTTP latency to test how HTTP clients of an ECS service behave when the service responds slowly: whether client timeouts engage, whether circuit breakers protect downstream systems, and whether retry storms get amplified or absorbed.

Property

Value

**Fault ID**

`ecs-container-http-latency`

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