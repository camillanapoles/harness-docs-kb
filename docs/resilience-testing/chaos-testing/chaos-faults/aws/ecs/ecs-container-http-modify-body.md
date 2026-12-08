---
title: "ecs-container-http-modify-body"
path: /resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-container-http-modify-body.md
depth: 5
in_degree: 4
out_degree: 10
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Deserialization safety:** When the body is malformed, does the client return a clear error to its caller, or does it crash on a parse exception?
- **Schema contract tests:** Do contract or schema-validation gates in your CI detect the same break?
- **Downstream consumer behaviour:** Does the modified body break a downstream consumer that assumes specific fields, and is the failure surfaced via logs and metrics?
- **Cache poisoning risk:** Do downstream caches store the chaos body, and is that risk understood?
- **Recovery time:** When the chaos ends, do clients clear stale state and recover within SLO?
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

Configure the following tunables when you add ECS container HTTP modify body to an experiment in Chaos Studio.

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

`RESPONSE_BODY`

String the proxy returns as the HTTP response body for every intercepted request.

`This is a modified response body by chaos`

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

The fault resolves the running tasks for `SERVICE_NAME` \(or the explicit `TASK_REPLICA_ID`\), picks `TASK_REPLICA_AFFECTED_PERC` of them, and dispatches a transparent HTTP proxy via AWS Systems Manager Run Command into the affected container. New HTTP requests on `TARGET_SERVICE_PORT` are redirected through the proxy on `PROXY_PORT`, the proxy forwards the request to the application, then replaces the response body with `RESPONSE_BODY` \(preserving status code and content length recalculation\) before returning to the client. After `TOTAL_CHAOS_DURATION` seconds the proxy is stopped and the redirect rules are removed.
- HTTP clients of the affected containers receive responses with the original status code and headers, but the body is replaced by `RESPONSE_BODY`.
- Clients that expect a specific schema \(JSON, XML, Protobuf\) likely fail deserialization and surface errors to their callers.
- Downstream caches that key on URL may cache the chaos body until they expire.
- Application logs on the server side are unaffected; the chaos is invisible from inside the application.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Response body assertion:** Use an [HTTP probe](../../../../../resilience-testing/chaos-testing/probes/http-probe.md) and assert the body matches the expected schema; the probe should fail during the chaos window and pass afterwards.
- **Client deserialization errors:** Use a [Prometheus probe](../../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on client-side parse-error counters.
- **Downstream error rate:** Use a Prometheus probe on application-level error counters to confirm the chaos surfaces as visible errors.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the modified body is returned:
1. Curl the endpoint.
The body should match `RESPONSE_BODY` during the chaos window; the status code is unchanged.
2. Inspect the redirect rules on the host \(via SSM\).
3. Inspect SSM command status.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The chaos pod stops the proxy and removes the redirect rules on each host.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio cancels the SSM command and removes the proxy.
- **Manual recovery:** If the fault exits before cleanup, remove the redirect rules and kill the proxy process via SSM.
- **Workload recovery:** Downstream caches that stored the chaos body may need to be flushed explicitly.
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
- **Downstream cache pollution:** Caches that key on URL may cache the chaos body for their TTL; account for this when planning the experiment.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

ECS container HTTP modify body fails with AccessDeniedException

The credentials supplied to the chaos pod do not have the required ECS or SSM permissions. Confirm the IAM policy attached to the user, role, or IRSA service account includes `ecs:DescribeServices`, `ecs:DescribeTasks`, `ssm:SendCommand`, and `ssm:GetCommandInvocation`. Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the actions each fault needs.

Body modification not observed by client

The most common causes are: the client connects on a port other than `TARGET_SERVICE_PORT` \(set the correct port\); the client speaks HTTPS to the container and the proxy cannot decrypt; the request bypassed the affected tasks because the load balancer routed elsewhere; or the proxy could not install the iptables redirect rule \(check `NETWORK_INTERFACE`\). Inspect the chaos pod logs for proxy startup errors.

Downstream cache returned the chaos body after the experiment

CDNs and reverse proxies cache responses keyed on URL. Even after the experiment ends, the chaos body remains cached until the cache entry expires. Flush the affected cache entries explicitly, or design the experiment to use cache-busting query parameters.

Redirect rules remain after the chaos window

If the cleanup SSM command failed, the iptables `PREROUTING` redirect rules may persist on the container instance. Send an SSM `AWS-RunShellScript` command to the affected container instance that flushes the iptables `nat` `PREROUTING` chain. Be cautious if the host has other iptables rules in `PREROUTING`. The exact command is recorded in the chaos pod logs.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [ECS container HTTP latency](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-container-http-latency.md): Delay the response instead of modifying the body.
- [ECS container HTTP status code](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-container-http-status-code.md): Return a chaos status code instead of modifying the body.
- [ECS container HTTP reset peer](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-container-http-reset-peer.md): Reset the connection instead of returning a chaos body.

| [Previous ECS Container HTTP Latency](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-container-http-latency.md) | [Next ECS Container HTTP Reset Peer](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-container-http-reset-peer.md) |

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
curl -i http://<service-endpoint>:<port>/some-endpoint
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

ECS container HTTP modify body replaces the HTTP response body of every request served on `TARGET_SERVICE_PORT` inside a percentage of running ECS tasks \(EC2 launch type\) with the value of `RESPONSE_BODY` for a configurable duration. The fault interposes a transparent HTTP proxy on the container instance, scoped to the target container via ECS container metadata and dispatched via AWS Systems Manager Run Command. The status code is preserved; only the body is rewritten.

Use ECS container HTTP modify body to test how HTTP clients behave when they receive a syntactically or semantically wrong body \(corrupt JSON, missing fields, unexpected content type\): whether deserialization fails cleanly, whether contract tests catch the discrepancy, and whether downstream consumers degrade gracefully.

Property

Value

**Fault ID**

`ecs-container-http-modify-body`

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