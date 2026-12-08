---
title: "ec2-http-reset-peer"
path: /resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-http-reset-peer.md
depth: 5
in_degree: 5
out_degree: 10
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Client retry safety:** When a connection is reset before the response arrives, does the client retry only idempotent requests, or does it retry POSTs and risk duplicate side effects?
- **Connection-pool churn:** Does the client's HTTP pool recover after every connection in it is reset within seconds?
- **Load-balancer behaviour:** Does the LB detach the instance because of failed health-check responses?
- **Observability:** Do TCP-level metrics \(`tcp_reset_received`\) and HTTP-level metrics \(5xx rate\) both show the failure?
- **Upstream propagation:** Does the reset surface to the end user as a clean error, or does it cause a cryptic upstream-level message?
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

The fault also supports the [common tunables](../../../../../resilience-testing/chaos-testing/chaos-faults/common-tunables.md) shared by every fault.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The fault sends an SSM Run Command to the selected instance\(s\) in `REGION` that interposes an HTTP proxy on `NETWORK_INTERFACE` for traffic destined to `TARGET_SERVICE_PORT`; the proxy aborts every incoming connection by sending a TCP RST instead of an HTTP response for `TOTAL_CHAOS_DURATION` seconds before being removed.
- Every new TCP connection to `TARGET_SERVICE_PORT` is reset; clients see "connection reset by peer".
- Long-lived connections established before the fault are torn down by the next request that traverses the proxy.
- Clients that retry blindly may pile additional load on the instance during the fault.
- Load-balancer health checks against the port typically fail; the LB detaches the instance until checks recover.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Client connection-reset rate:** Use a Prometheus probe on the client's `tcp_connection_reset` or HTTP `5xx` counter.
- **Load-balancer target health:** Use a Prometheus probe on `aws_applicationelb_unhealthy_host_count`.
- **Application logs:** Use a [command probe](../../../../../resilience-testing/chaos-testing/probes/command-probe.md) that tails the application log via SSM and matches on `connection reset` or `EOF`.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running:
1. Issue a request and observe the reset.
The output should show `Connection reset by peer` or similar.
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
- **All connections affected:** Every connection to the port is reset; there is no per-URL or per-percentage filter.
- **Client-side pool recovery:** Some HTTP clients keep using a poisoned connection pool until they receive a fresh address. After the fault, force-refresh the pool from the client if needed.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

EC2 HTTP reset peer fails with InvalidInstanceId

The SSM Agent is not online for the target instance. Confirm with `aws ssm describe-instance-information --filters "Key=InstanceIds,Values=<instance-id>"`. If missing, install the SSM Agent and attach an instance profile that includes `AmazonSSMManagedInstanceCore`.

EC2 HTTP reset peer runs but connections still complete normally

The most common causes are: `TARGET_SERVICE_PORT` does not host an HTTP server \(the proxy cannot interpose\); the client connects via a different interface than `NETWORK_INTERFACE`; TLS terminates at the port \(HTTPS is not supported\); or the in-instance proxy failed to install \(set `INSTALL_DEPENDENCIES=True`\). Verify with `curl -v http://localhost:<target-service-port>/` via SSM during the fault.

EC2 HTTP reset peer left orphan iptables rules after the experiment

The fault was killed before cleanup ran. Connect via SSM Session Manager and remove the rules: `iptables -t nat -L | grep <target-service-port>`, then `iptables -t nat -D PREROUTING <rule-number>`. Kill the orphan proxy with `pkill -f <proxy-process>`.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [EC2 HTTP latency](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-http-latency.md): Delay responses instead of resetting connections.
- [EC2 HTTP status code](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-http-status-code.md): Return a specific status code instead of resetting.
- [EC2 HTTP modify body](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-http-modify-body.md): Rewrite the response body.
- [EC2 HTTP modify header](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-http-modify-header.md): Rewrite request or response headers.

| [Previous EC2 HTTP Modify Header](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-http-modify-header.md) | [Next EC2 HTTP Status Code](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-http-status-code.md) |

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

 --parameters 'commands=["curl -v http://localhost:<TARGET_SERVICE_PORT>/ 2>&1 | tail -10"]'
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

EC2 HTTP reset peer resets inbound TCP connections to an HTTP service on a specified port of a target EC2 instance for a configurable duration. The fault interposes a transparent HTTP proxy on the instance, scoped to `TARGET_SERVICE_PORT` and `NETWORK_INTERFACE`, and dispatches the proxy via AWS Systems Manager Run Command. The proxy answers incoming requests by sending a TCP RST instead of an HTTP response, simulating an unclean peer reset.

Use EC2 HTTP reset peer to test how clients react when the server tears down connections mid-flight: do they retry safely, do they distinguish a reset from a clean failure, do they tear down keep-alive pools cleanly, does the load balancer detach the misbehaving instance?

Property

Value

**Fault ID**

`ec2-http-reset-peer`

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