---
title: "ec2-http-modify-header"
path: /resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-http-modify-header.md
depth: 5
in_degree: 5
out_degree: 10
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Missing auth header on requests:** When `Authorization` is stripped from incoming requests, does the server return `401` cleanly or crash?
- **Missing content-type on responses:** When `Content-Type` is stripped from responses, do clients fall back gracefully?
- **Invalid CORS headers:** When CORS headers are changed, do browser clients honour the changes correctly?
- **Cache control churn:** When `Cache-Control` is set to `no-store`, do downstream caches honour it and how does this affect load?
- **Tracing-header propagation:** When tracing headers are removed, does the trace break exactly where expected \(a useful negative test\)?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **Target instance is reachable via SSM:** The instance has the SSM Agent running and an instance profile with `AmazonSSMManagedInstanceCore`.
- **Selector provided:** Either `EC2_INSTANCE_ID` or `EC2_INSTANCE_TAG` is set.
- **HTTP service on the target port:** A plaintext HTTP service is listening on `TARGET_SERVICE_PORT`.

### PermissionsDirect link to heading(permissions)

Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the combined permissions that cover every AWS fault.

### AuthenticationDirect link to heading(authentication)

The fault authenticates with a Harness file secret in `AWS_AUTHENTICATION_SECRET`, an IAM role for the chaos service account \(IRSA\), or a role in `ASSUME_ROLE_ARN`. Go to [AWS fault authentication](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/authentication.md) to set one up.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

**Required**

Tunable

Description

Default

`REGION`

AWS region that hosts the target instance.

`EC2_INSTANCE_ID` *or* `EC2_INSTANCE_TAG`

One of these must be set to select the target instance\(s\).

`""`

`TARGET_SERVICE_PORT`

Port the target HTTP service listens on.

`80`

`HEADERS_MAP`

JSON object mapping header names to values to inject. Setting a value to an empty string removes the header. Example: `{"X-Auth": "fake", "Content-Type": ""}`.

`{"key": "value"}`

`HEADERS_MODE`

Side to apply the rewrite to: `request` \(incoming requests to the service\) or `response` \(outgoing responses from the service\).

`response`

**Chaos**

`NETWORK_INTERFACE`

Network interface where the HTTP proxy intercepts traffic.

`eth0`

`TOTAL_CHAOS_DURATION`

Duration of the fault in seconds.

`30`

`INSTANCE_AFFECTED_PERC`

Percentage of matching instances to target \(only with `EC2_INSTANCE_TAG`\). `0` targets one instance.

`0`

`INSTALL_DEPENDENCIES`

Install the in-instance HTTP proxy if missing. Set to `False` to skip.

`True`

`PROXY`

HTTP/HTTPS proxy used by the in-instance installer.

`""`

`SEQUENCE`

Order in which multiple instances are processed: `parallel` or `serial`.

`parallel`

**Authentication**

`ASSUME_ROLE_ARN`

ARN of an IAM role to assume on top of the base credentials.

`""`

`AWS_AUTHENTICATION_SECRET`

Identifier of the **File Secret in Harness Secret Manager** that contains the AWS credentials file. Not required when using IRSA.

`""`

**Remove headers with the empty string**

To remove a header rather than overwrite it, set its value to `""` in `HEADERS_MAP`. For example, `{"Authorization": ""}` strips the auth header from every request when `HEADERS_MODE=request`.

The fault also supports the [common tunables](../../../../../resilience-testing/chaos-testing/chaos-faults/common-tunables.md) shared by every fault.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The fault sends an SSM Run Command to the selected instance\(s\) in `REGION` that interposes an HTTP proxy on `NETWORK_INTERFACE` for traffic destined to `TARGET_SERVICE_PORT`; the proxy applies the header rewrites in `HEADERS_MAP` on either incoming requests or outgoing responses \(per `HEADERS_MODE`\) for `TOTAL_CHAOS_DURATION` seconds before being removed.
- Every HTTP request \(`HEADERS_MODE=request`\) or response \(`HEADERS_MODE=response`\) is modified by the rewrites in `HEADERS_MAP`.
- Headers explicitly set in `HEADERS_MAP` are added or overwritten.
- Headers set to an empty string are removed.
- Other ports and non-HTTP traffic are unaffected.
- Application behavior depends on which header was modified: auth changes typically cause `401`/`403`, content-type changes typically cause parse errors, cache-control changes affect downstream caches.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Observed headers:** Use a [command probe](../../../../../resilience-testing/chaos-testing/probes/command-probe.md) that runs `curl -I http://localhost:<port>/` via SSM and asserts on the headers.
- **Auth failures:** Use a Prometheus probe on the application's auth-failure counter when stripping `Authorization`.
- **Client-side cache hit rate:** When changing `Cache-Control`, watch downstream cache hit rate metrics for a drop.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running:
1. Inspect response headers via SSM.
The output should reflect the headers in `HEADERS_MAP`.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The chaos pod stops the HTTP proxy and removes the redirection rules.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio cancels the in-flight SSM command and runs cleanup.
- **Manual cleanup:** If the proxy is left running, kill it via SSM Session Manager and remove any installed iptables rules.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **HTTP only \(no HTTPS\):** The proxy operates on plaintext HTTP. Move TLS termination upstream before using the fault.
- **Linux-only payload:** The fault runs on Linux instances.
- **SSM Agent required:** Instances without the SSM Agent online cannot be targeted.
- **All-or-nothing header rewrite:** Every request or response on the port is modified. There is no per-URL or per-status-code filter.
- **Valid JSON in**`HEADERS_MAP`**:** Quote keys and values correctly. Malformed JSON fails the SSM Run Command.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

EC2 HTTP modify header fails with InvalidInstanceId

The SSM Agent is not online for the target instance. Confirm with `aws ssm describe-instance-information --filters "Key=InstanceIds,Values=<instance-id>"`. If missing, install the SSM Agent and attach an instance profile that includes `AmazonSSMManagedInstanceCore`.

EC2 HTTP modify header runs but headers are unchanged in client responses

The most common causes are: `HEADERS_MODE` is set to the wrong side \(use `request` to mutate inbound or `response` to mutate outbound\); `HEADERS_MAP` is malformed JSON; TLS terminates at the port \(HTTPS is not supported\); or a downstream proxy strips or re-adds the header after the chaos proxy modifies it. Verify with `curl -I http://localhost:<target-service-port>/` via SSM during the fault.

EC2 HTTP modify header rejected my HEADERS\_MAP

`HEADERS_MAP` must be a single-line JSON object with quoted keys and string values, for example: a key `"X-Auth"` with value `"fake"`. Escape quotes if you are pasting into a YAML field. Empty values remove the header \(set the value of `"Authorization"` to an empty string to strip it\).
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [EC2 HTTP latency](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-http-latency.md): Delay HTTP responses instead of changing headers.
- [EC2 HTTP modify body](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-http-modify-body.md): Rewrite the response body instead of headers.
- [EC2 HTTP status code](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-http-status-code.md): Rewrite the response status code.
- [EC2 HTTP reset peer](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-http-reset-peer.md): Reset TCP connections mid-flight.

| [Previous EC2 HTTP Modify Body](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-http-modify-body.md) | [Next EC2 HTTP Reset Peer](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-http-reset-peer.md) |

Last updated 12 days ago

Was this helpful?
```
{
 "Version": "2012-10-17",
 "Statement": [
  {
   "Effect": "Allow",
   "Action": [
    "ec2:DescribeInstances",
    "ec2:DescribeInstanceStatus"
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
    "ssm:GetDocument",
    "ssm:DescribeDocument",
    "ssm:CreateDocument",
    "ssm:DeleteDocument"
   ],
   "Resource": "*"
  }
 ]
}
```
```bash
aws ssm send-command \

 --region <region> \

 --instance-ids <id> \

 --document-name AWS-RunShellScript \

 --parameters 'commands=["curl -I http://localhost:<TARGET_SERVICE_PORT>/"]'
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

EC2 HTTP modify header adds, changes, or removes HTTP headers on a configurable port of a target EC2 instance for a configurable duration. The fault can rewrite headers on requests entering the service or on responses leaving the service \(controlled by `HEADERS_MODE`\). The fault interposes a transparent HTTP proxy on the instance, scoped to `TARGET_SERVICE_PORT` and `NETWORK_INTERFACE`, and dispatches the proxy via AWS Systems Manager Run Command.

Use EC2 HTTP modify header to test how clients and servers react when expected headers are missing or malformed: do auth checks fail safely when the auth header is stripped, do cache layers misbehave when cache headers change, does the application surface a clean error or behave erratically?

Property

Value

**Fault ID**

`ec2-http-modify-header`

**Target**

EC2 instances

**Failure type**

HTTP and API

**Chaos infrastructure**

Kubernetes

**Supported environments**

All except HTTPS traffic \(TLS-encrypted\) and Windows instances

**Reversible**

Yes. The fault removes its HTTP proxy when it ends.