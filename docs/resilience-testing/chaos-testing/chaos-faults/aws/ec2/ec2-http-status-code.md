---
title: "ec2-http-status-code"
path: /resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-http-status-code.md
depth: 5
in_degree: 6
out_degree: 10
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **4xx vs 5xx semantics:** When the upstream returns `400`, does the client refrain from retrying? When it returns `500`, does it retry with backoff?
- **Rate-limit handling:** When the upstream returns `429`, does the client honour `Retry-After` and back off, or does it hammer the upstream?
- **Auth-failure handling:** When the upstream returns `401`/`403`, does the client refresh its token and retry, or does it surface the failure?
- **Circuit-breaker behaviour:** Does the circuit open after enough consecutive 5xx responses, and does it close again cleanly when the fault ends?
- **Cache fallback:** When the API returns `502`, does the client fall back to a cached or stale response?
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

`STATUS_CODE`

HTTP status code to return for every response \(for example `429`, `500`, `503`\).

`400`

`RESPONSE_BODY`

When `true`, the original response body is included with the new status code. When `false`, an empty body is returned.

`true`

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

**Choose the status code that drives the test path**
- `429` to test rate-limit handling and `Retry-After` honouring.
- `500` / `502` / `503` to test retry-with-backoff paths and circuit breakers.
- `401` / `403` to test token refresh and auth-failure handling.
- `404` to test "not found" branches.

The fault also supports the [common tunables](../../../../../resilience-testing/chaos-testing/chaos-faults/common-tunables.md) shared by every fault.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The fault sends an SSM Run Command to the selected instance\(s\) in `REGION` that interposes an HTTP proxy on `NETWORK_INTERFACE` for traffic destined to `TARGET_SERVICE_PORT`; the proxy rewrites the status code of every response to `STATUS_CODE` \(preserving the body when `RESPONSE_BODY=true`\) for `TOTAL_CHAOS_DURATION` seconds before being removed.
- Every HTTP response from the service carries `STATUS_CODE` instead of the original status.
- The body is preserved \(`RESPONSE_BODY=true`\) or stripped \(`RESPONSE_BODY=false`\).
- Other ports and non-HTTP traffic are unaffected.
- Client behaviour depends on the status code: 5xx typically triggers retries, 4xx typically does not, 429 should trigger backoff.
- Load-balancer health checks may fail if they assert on `2xx` and the new status is `5xx`.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Client error rate by status code:** Use a Prometheus probe on the client's HTTP status histogram broken down by code.
- **Retry counters:** Use a Prometheus probe on the client's retry counter for the affected endpoint.
- **Circuit-breaker state:** Use a Prometheus probe on the circuit-breaker `state` gauge if your library exposes it.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running:
1. Issue a request and read the status code.
The output should match `STATUS_CODE`.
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
- **All-or-nothing status rewrite:** Every response on the port gets the same `STATUS_CODE`. There is no per-URL or percentage filter.
- **Custom status messages:** The proxy uses the standard status reason for `STATUS_CODE`. Custom reason phrases the original service might emit are lost.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

EC2 HTTP status code fails with InvalidInstanceId

The SSM Agent is not online for the target instance. Confirm with `aws ssm describe-instance-information --filters "Key=InstanceIds,Values=<instance-id>"`. If missing, install the SSM Agent and attach an instance profile that includes `AmazonSSMManagedInstanceCore`.

EC2 HTTP status code runs but client still sees 200 OK

The most common causes are: `TARGET_SERVICE_PORT` does not host an HTTP server; the client bypasses the proxy by connecting on a different interface than `NETWORK_INTERFACE`; TLS terminates at the port \(HTTPS is not supported\); or the in-instance proxy failed to install \(set `INSTALL_DEPENDENCIES=True`\). Verify with `curl -i http://localhost:<target-service-port>/` via SSM during the fault.

EC2 HTTP status code broke client circuit breakers permanently

Circuit breakers opened during the fault and may stay open beyond `TOTAL_CHAOS_DURATION` because they wait for a successful response to half-close. Trigger a synthetic success after the fault ends, or wait for the circuit's own open-state timeout to elapse. Tune circuit-breaker open-state duration if you need faster recovery in chaos tests.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [EC2 HTTP latency](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-http-latency.md): Delay responses instead of changing the status code.
- [EC2 HTTP modify body](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-http-modify-body.md): Change the response body instead of the status code.
- [EC2 HTTP modify header](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-http-modify-header.md): Change request or response headers.
- [EC2 HTTP reset peer](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-http-reset-peer.md): Reset connections instead of returning a response.

| [Previous EC2 HTTP Reset Peer](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-http-reset-peer.md) | [Next EC2 IO Stress](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-io-stress.md) |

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

 --parameters 'commands=["curl -s -o /dev/null -w \"%{http_code}\\n\" http://localhost:<TARGET_SERVICE_PORT>/"]'
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

EC2 HTTP status code rewrites HTTP response status codes on a specified port of a target EC2 instance for a configurable duration. The fault can optionally retain or strip the response body. The fault interposes a transparent HTTP proxy on the instance, scoped to `TARGET_SERVICE_PORT` and `NETWORK_INTERFACE`, and dispatches the proxy via AWS Systems Manager Run Command.

Use EC2 HTTP status code to test how clients react when upstream services return specific HTTP error codes: do they distinguish 4xx \(do not retry\) from 5xx \(retry\), do they fall back to a cached response, does the circuit breaker trip at the right point, does the error surface cleanly to the user?

Property

Value

**Fault ID**

`ec2-http-status-code`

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