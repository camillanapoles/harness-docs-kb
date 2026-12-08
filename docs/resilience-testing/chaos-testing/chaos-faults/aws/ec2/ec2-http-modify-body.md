---
title: "ec2-http-modify-body"
path: /resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-http-modify-body.md
depth: 5
in_degree: 5
out_degree: 11
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Schema validation:** When the response body is replaced with garbage text, does the client surface a clean schema validation error or crash on a JSON parse failure?
- **Empty response handling:** When the body is empty, does the client treat it as "no data" or as a transient error worth retrying?
- **Truncated payload handling:** When the body is truncated relative to `Content-Length`, do clients abort cleanly?
- **Defensive UX:** When the API returns unexpected content, does the UI degrade gracefully \(loading state, fallback content\) instead of breaking?
- **Test parsing-error coverage:** Force the corrupt-payload code path in production-like conditions.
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

`RESPONSE_BODY`

String that replaces the body of every HTTP response on `TARGET_SERVICE_PORT`. Empty string returns an empty body.

`hii`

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

**Choose a body that drives the test path**

The default `RESPONSE_BODY=hii` exercises the parse-failure path for most schemas. Set `RESPONSE_BODY=""` to test empty-response handling, or a syntactically valid but semantically wrong JSON object to test schema-validation behaviour.

The fault also supports the [common tunables](../../../../../resilience-testing/chaos-testing/chaos-faults/common-tunables.md) shared by every fault.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The fault sends an SSM Run Command to the selected instance\(s\) in `REGION` that interposes an HTTP proxy on `NETWORK_INTERFACE` for traffic destined to `TARGET_SERVICE_PORT`; the proxy rewrites every HTTP response body to `RESPONSE_BODY` for `TOTAL_CHAOS_DURATION` seconds before being removed.
- Every HTTP response from the service on `TARGET_SERVICE_PORT` carries the body specified in `RESPONSE_BODY`.
- Other ports and non-HTTP traffic are unaffected.
- Clients with strict schema validation see parsing errors.
- Clients without validation may silently propagate the wrong payload to downstream systems; the test surfaces this gap.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Application response body:** Use a [command probe](../../../../../resilience-testing/chaos-testing/probes/command-probe.md) that runs `curl http://localhost:<port>/healthz` via SSM and asserts on the body.
- **Client error rate:** Use a Prometheus probe on the client's parse-error or schema-validation counter.
- **Downstream propagation:** Use an [HTTP probe](../../../../../resilience-testing/chaos-testing/probes/http-probe.md) one or two layers downstream to confirm whether the bad payload escapes the immediate caller.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running:
1. Issue an HTTP request and check the body.
The response body should match `RESPONSE_BODY`.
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
- **All-or-nothing body rewrite:** Every response on the port gets the same `RESPONSE_BODY`. There is no per-URL or per-status-code filter.
- **Content-Length recalculation:** The proxy adjusts `Content-Length` to match the new body, so clients that depend on streaming or `Transfer-Encoding: chunked` may see different behaviour than under real corruption.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

EC2 HTTP modify body fails with InvalidInstanceId

The SSM Agent is not online for the target instance. Confirm with `aws ssm describe-instance-information --filters "Key=InstanceIds,Values=<instance-id>"`. If missing, install the SSM Agent and attach an instance profile that includes `AmazonSSMManagedInstanceCore`.

EC2 HTTP modify body runs but the response body is unchanged

The most common causes are: `TARGET_SERVICE_PORT` does not host an HTTP server \(the proxy cannot interpose on non-HTTP\); the client connects to the service over an interface other than `NETWORK_INTERFACE`; TLS terminates at the port \(HTTPS is not supported on `TARGET_SERVICE_PORT`\); or the in-instance proxy failed to install \(set `INSTALL_DEPENDENCIES=True`\). Verify with `curl http://localhost:<target-service-port>/` via SSM during the fault.

EC2 HTTP modify body left orphan rules after the experiment

The fault was killed before cleanup ran. Connect via SSM Session Manager and remove the rules: `iptables -t nat -L | grep <target-service-port>`, then `iptables -t nat -D PREROUTING <rule-number>`. Kill the orphan proxy with `pkill -f <proxy-process>`.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [EC2 HTTP latency](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-http-latency.md): Delay HTTP responses instead of changing the body.
- [EC2 HTTP modify header](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-http-modify-header.md): Modify HTTP headers instead of the body.
- [EC2 HTTP status code](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-http-status-code.md): Rewrite the response status code.
- [EC2 HTTP reset peer](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-http-reset-peer.md): Reset TCP connections mid-flight.

| [Previous EC2 HTTP Latency](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-http-latency.md) | [Next EC2 HTTP Modify Header](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-http-modify-header.md) |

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

 --parameters 'commands=["curl -s http://localhost:<TARGET_SERVICE_PORT>/"]'
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

EC2 HTTP modify body replaces the body of HTTP responses returned by a service on a specified port of a target EC2 instance for a configurable duration. The fault interposes a transparent HTTP proxy on the instance, scoped to `TARGET_SERVICE_PORT` and `NETWORK_INTERFACE`, and dispatches the proxy via AWS Systems Manager Run Command.

Use EC2 HTTP modify body to test how clients react when an upstream returns unexpected, malformed, or empty content: do parsers fail gracefully, do clients validate response shape, does the system surface the corruption in monitoring rather than propagating the bad payload?

Property

Value

**Fault ID**

`ec2-http-modify-body`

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