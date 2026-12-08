---
title: "ec2-dns-chaos"
path: /resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-dns-chaos.md
depth: 5
in_degree: 4
out_degree: 11
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Dependency resolution failure:** When `api.partner.example` cannot be resolved, does the application surface a clean error or hang forever?
- **DNS retry semantics:** When resolution fails, does the resolver back off correctly, or does it amplify load on the upstream DNS server?
- **Cached endpoint reuse:** Does the application keep using a previously resolved IP, or does every request re-resolve?
- **Multi-target outage:** When several hostnames fail at once \(multiple `TARGET_HOSTNAMES`\), does the application degrade gracefully?
- **DNS observability:** Does the failure show up in DNS-related metrics and alerts with enough context to drive a runbook?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **Target instance is reachable via SSM:** The instance has the SSM Agent running and an instance profile with `AmazonSSMManagedInstanceCore`.
- **Selector provided:** Either `EC2_INSTANCE_ID` or `EC2_INSTANCE_TAG` is set.
- **DNS server can bind locally:** `PORT` \(default `54`\) is free on the target. The fault redirects the system resolver to this port for the fault duration.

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

`PORT`

Port the in-instance DNS server listens on.

`54`

**Chaos**

`TARGET_HOSTNAMES`

Comma-separated list of hostnames whose resolution should fail. Leave empty to fail all queries.

`""`

`MATCH_SCHEME`

How `TARGET_HOSTNAMES` is matched: `exact` \(full hostname match\) or `substring` \(any hostname containing the value\).

`substring`

`UPSTREAM_SERVER`

DNS server to forward non-targeted queries to. Defaults to the instance's existing resolver if empty.

`""`

`TOTAL_CHAOS_DURATION`

Duration of the fault in seconds.

`30`

`INSTANCE_AFFECTED_PERC`

Percentage of matching instances to target \(only with `EC2_INSTANCE_TAG`\). `0` targets one instance.

`0`

`INSTALL_DEPENDENCIES`

Install dependencies inside the target instance if missing. Set to `False` to skip.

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

**Match scheme matters**

`MATCH_SCHEME=substring` matches any hostname containing the value, which can be over-broad \(for example, `api` matches `api.example.com` *and* `internal-api.example.com`\). Use `MATCH_SCHEME=exact` for predictable blast radius.

The fault also supports the [common tunables](../../../../../resilience-testing/chaos-testing/chaos-faults/common-tunables.md) shared by every fault.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The fault sends an SSM Run Command to the selected instance\(s\) in `REGION` that starts an in-instance DNS server on `PORT` and redirects the system resolver to it; the server fails queries for `TARGET_HOSTNAMES` \(matching by `MATCH_SCHEME`\) and forwards others to `UPSTREAM_SERVER` for `TOTAL_CHAOS_DURATION` seconds before reverting the resolver.
- `nslookup <target-host>` and similar tools return `NXDOMAIN` or `SERVFAIL` for hostnames in `TARGET_HOSTNAMES`.
- Other hostnames resolve normally via `UPSTREAM_SERVER`.
- Applications that resolve once and cache the IP continue working until the cache expires; long-lived processes that re-resolve hit the failure immediately.
- Applications that retry indefinitely on DNS failure may exhaust threads or sockets.
- DNS-aware caches \(Java's `networkaddress.cache.ttl`, glibc's `nscd`\) influence how quickly the failure surfaces.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Resolution failures from the target:** Use a [command probe](../../../../../resilience-testing/chaos-testing/probes/command-probe.md) that runs `dig <target-host>` via SSM during the fault.
- **Application error rate:** Use a Prometheus probe on the application's DNS or upstream-error counters.
- **End-to-end availability:** Use an [HTTP probe](../../../../../resilience-testing/chaos-testing/probes/http-probe.md) against an endpoint that depends on the failing hostname.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running:
1. Confirm resolution fails for the target hostname.
2. Confirm resolution still works for other hostnames.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The chaos pod stops the in-instance DNS server and restores the original resolver.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio cancels the in-flight SSM command and runs cleanup.
- **Manual cleanup:** If the resolver is left pointed at the local server, restore `/etc/resolv.conf` \(or the systemd-resolved config\) and stop the local DNS process via SSM.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Linux-only payload:** The fault runs on Linux instances.
- **SSM Agent required:** Instances without the SSM Agent online cannot be targeted.
- **Port conflict:** `PORT=54` must be free on the target. Change `PORT` if another service binds to it.
- **DNS caches outside the fault scope:** Application-level DNS caches \(JVM `InetAddress` cache, glibc `nscd`\) survive the fault. They may continue returning the cached address until the cache TTL expires.
- **Substring matching is broad:** `MATCH_SCHEME=substring` can match unintended hostnames. Use `exact` for predictable scope.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

EC2 DNS chaos fails with InvalidInstanceId

The SSM Agent is not online for the target instance. Confirm with `aws ssm describe-instance-information --filters "Key=InstanceIds,Values=<instance-id>"`. If missing, install the SSM Agent and attach an instance profile that includes `AmazonSSMManagedInstanceCore`.

EC2 DNS chaos runs but the application still resolves the target hostname

The most common causes are: the application caches DNS results \(JVM `InetAddress` cache, glibc `nscd`\) and is using a stale entry; `MATCH_SCHEME` is `exact` but the application appends a search domain \(for example `api` becomes `api.region.compute.internal`\); or the application uses a custom DNS resolver that bypasses the system resolver. Verify with `dig +short <hostname>` via SSM during the fault, and either set `MATCH_SCHEME=substring`, lower the application's DNS TTL, or pass the full FQDN in `TARGET_HOSTNAMES`.

EC2 DNS chaos fails to start because PORT is in use

Another process is bound to `PORT` \(default `54`\). Change `PORT` to an unused TCP/UDP port \(for example `5354`\) and rerun. Confirm with `ss -ulnp | grep <port>` via SSM.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [EC2 network latency](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-network-latency.md): Add latency to traffic instead of failing DNS resolution.
- [EC2 network loss](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-network-loss.md): Drop packets instead of failing DNS resolution.

| [Previous EC2 CPU Hog](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-cpu-hog.md) | [Next EC2 HTTP Latency](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-http-latency.md) |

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

 --parameters 'commands=["dig +short <target-host>"]'
```
--parameters 'commands=["dig +short example.com"]'
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

EC2 DNS chaos fails DNS resolution for a configurable list of hostnames on a target EC2 instance for a configurable duration. The fault dispatches the in-instance DNS server via AWS Systems Manager Run Command, listens on a configurable port, and selectively rejects queries for the targeted hostnames while forwarding the rest to the configured upstream DNS server.

Use EC2 DNS chaos to test how a workload reacts when a critical dependency cannot be resolved: does it retry endlessly, does it fall back to a cached endpoint, does the application crash on the first lookup failure?

Property

Value

**Fault ID**

`ec2-dns-chaos`

**Target**

EC2 instances

**Failure type**

Network

**Chaos infrastructure**

Kubernetes

**Supported environments**

All except Windows instances

**Reversible**

Yes. The fault restores the original resolver when it ends.