---
title: "ec2-http-latency"
path: /resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-http-latency.md
depth: 5
in_degree: 8
out_degree: 12
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Client timeout correctness:** When responses are delayed by 2-5 seconds, do clients abort at their configured timeout instead of waiting forever?
- **Connection-pool capacity:** Does the client-side connection pool absorb the added latency, or does it exhaust and block all callers?
- **Retry storms:** Do retries with backoff prevent storms, or do they amplify load on a slow service?
- **Load-balancer behaviour:** Does the load balancer remove the slow instance from rotation based on response-time-based health checks?
- **End-to-end SLO impact:** When one service slows down by 2 seconds, how much does end-to-end latency rise across the call graph?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **Target instance is reachable via SSM:** The instance has the SSM Agent running and an instance profile with `AmazonSSMManagedInstanceCore`.
- **Selector provided:** Either `EC2_INSTANCE_ID` or `EC2_INSTANCE_TAG` is set.
- **HTTP service on the target port:** A plaintext HTTP service is listening on `TARGET_SERVICE_PORT` \(the proxy operates on HTTP; for HTTPS, terminate TLS at a layer in front of the service\).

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

`LATENCY`

Latency to add to HTTP responses \(in milliseconds\).

`2000`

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

HTTP/HTTPS proxy used by the in-instance installer \(for example `https_proxy=http://proxy.server`\).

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

**Use a non-production port if possible**

The HTTP proxy needs to interpose on `TARGET_SERVICE_PORT`. On most production hosts you cannot bind the same port twice, so the fault uses traffic redirection. If your service binds with `SO_REUSEPORT` or unusual socket options, behaviour may differ from a vanilla setup.

The fault also supports the [common tunables](../../../../../resilience-testing/chaos-testing/chaos-faults/common-tunables.md) shared by every fault.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The fault sends an SSM Run Command to the selected instance\(s\) in `REGION` that interposes an HTTP proxy on `NETWORK_INTERFACE` for traffic destined to `TARGET_SERVICE_PORT`; the proxy delays every HTTP response by `LATENCY` milliseconds for `TOTAL_CHAOS_DURATION` seconds before being removed.
- HTTP responses from the targeted service on `TARGET_SERVICE_PORT` are delayed by approximately `LATENCY` milliseconds.
- Other traffic on the instance \(other ports, non-HTTP traffic, traffic on other interfaces\) is unaffected.
- Clients with timeouts shorter than `LATENCY` abort and see timeout errors.
- Clients with timeouts longer than `LATENCY` succeed but report inflated latency.
- Load balancers performing slow-start or response-time-based health checks may detach the instance.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **End-to-end response time:** Use an [HTTP probe](../../../../../resilience-testing/chaos-testing/probes/http-probe.md) against the target endpoint.
- **Application-side request latency:** Use a Prometheus probe on the application's HTTP request-duration histograms.
- **Load-balancer health:** Use a Prometheus probe on `aws_applicationelb_target_response_time_average` to confirm the load balancer observed the slowdown.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running:
1. Issue HTTP requests from the instance.
The reported time should be close to `LATENCY` divided by 1000.
2. Confirm other ports are unaffected.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The chaos pod stops the HTTP proxy and removes the redirection rules.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio cancels the in-flight SSM command and runs cleanup.
- **Manual cleanup:** If the proxy is left running, kill it via SSM Session Manager and remove any installed iptables rules.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **HTTP only \(no HTTPS\):** The proxy operates on plaintext HTTP. If TLS terminates at the target port, the fault cannot inject latency. Move TLS termination upstream \(load balancer, sidecar\) before using the fault.
- **Linux-only payload:** The fault runs on Linux instances.
- **SSM Agent required:** Instances without the SSM Agent online cannot be targeted.
- **Single-port scope:** One fault instance affects one port. Run multiple faults in parallel to affect multiple ports.
- **HTTP/2 and gRPC:** Behaviour with multiplexed protocols may differ from HTTP/1.1; validate before relying on the fault for HTTP/2 services.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

EC2 HTTP latency fails with InvalidInstanceId

The SSM Agent is not online for the target instance. Confirm with `aws ssm describe-instance-information --filters "Key=InstanceIds,Values=<instance-id>"`. If missing, install the SSM Agent and attach an instance profile that includes `AmazonSSMManagedInstanceCore`.

EC2 HTTP latency runs but client response time does not change

The most common causes are: the in-instance proxy failed to install \(set `INSTALL_DEPENDENCIES=True` and check egress, or use `PROXY`\); `TARGET_SERVICE_PORT` does not host an HTTP server \(the proxy cannot interpose on a non-HTTP service\); the client connects directly to the service IP bypassing the rules; or TLS terminates at the port \(HTTPS is not supported on `TARGET_SERVICE_PORT`\). Verify with `curl --max-time 30 -w '%{time_total}\n' http://localhost:<target-service-port>/` via SSM during the fault.

EC2 HTTP latency leaves orphan iptables rules after the experiment

The fault was killed before cleanup ran. Connect via SSM Session Manager and remove the rules: `iptables -t nat -L | grep <target-service-port>` to identify them, then `iptables -t nat -D PREROUTING <rule-number>`. Also kill any orphan proxy process: `pkill -f <proxy-process>`.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [EC2 HTTP status code](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-http-status-code.md): Rewrite HTTP responses to return a specific status code.
- [EC2 HTTP modify body](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-http-modify-body.md): Modify the body of HTTP responses.
- [EC2 HTTP modify header](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-http-modify-header.md): Modify HTTP request or response headers.
- [EC2 HTTP reset peer](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-http-reset-peer.md): Reset TCP connections mid-flight.
- [EC2 network latency](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-network-latency.md): Add latency to all outbound traffic, not just HTTP.

| [Previous EC2 DNS Chaos](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-dns-chaos.md) | [Next EC2 HTTP Modify Body](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-http-modify-body.md) |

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

 --parameters 'commands=["curl -s -o /dev/null -w \"%{time_total}\\n\" http://localhost:<TARGET_SERVICE_PORT>/healthz"]'
```
--parameters 'commands=["curl -s -o /dev/null -w \"%{time_total}\\n\" http://localhost:<other-port>/"]'
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

EC2 HTTP latency adds a configurable amount of latency to inbound HTTP traffic on a specified port of a target EC2 instance for a configurable duration. The fault interposes a transparent HTTP proxy on the instance, scoped to `TARGET_SERVICE_PORT` and `NETWORK_INTERFACE`, and dispatches the proxy via AWS Systems Manager Run Command. Unlike `ec2-network-latency`, the fault affects only HTTP traffic on a specific port, leaving other traffic untouched.

Use EC2 HTTP latency to test how clients of an HTTP service react when responses become slow: do retries pile on, do connection pools exhaust, do callers honour timeouts, does the service surface the degradation in metrics?

Property

Value

**Fault ID**

`ec2-http-latency`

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