---
title: "vmware-dns-chaos"
path: /resilience-testing/chaos-testing/chaos-faults/vmware/linux/vmware-dns-chaos.md
depth: 5
in_degree: 3
out_degree: 10
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **DNS-driven dependency outage:** When DNS fails for one dependency, does the caller honour its timeout and circuit breaker?
- **Caching behavior:** Does the workload's local DNS cache absorb short blips, or does it fail on the first failure?
- **Alert fidelity:** Do downstream alerts fire when DNS resolution starts failing?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **VMware Tools running on the guest:** Verify with `vmware-toolbox-cmd -v`.
- **DNS chaos binary installed inside the guest:** Go to to install the DNS interceptor.
- **Resolver configuration on the guest:** The workload's DNS resolver on the VM is configured to query `127.0.0.1:<PORT>` \(or the interceptor sits on the guest's default DNS port\). Without that, the interceptor cannot affect the workload.
- **Capability for the port:** `VM_USER_NAME` can bind `PORT` \(ports below 1024 require `sudo` or `CAP_NET_BIND_SERVICE`\).
- **vCenter chaos role:** `GOVC_USERNAME` is mapped to the chaos role per [VMware permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/permissions.md).

### PermissionsDirect link to heading(permissions)

**On vCenter.** Map `GOVC_USERNAME` to the chaos role described in [VMware permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/permissions.md). The role needs Guest Operations \(Program execution, Modifications, Queries\).

**On the guest OS.** `VM_USER_NAME` must be able to launch the DNS chaos binary, bind `PORT`, and update the resolver configuration \(`/etc/resolv.conf`\) if required.

Go to [VMware fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/permissions.md) for the combined permissions that cover every VMware fault.

### AuthenticationDirect link to heading(authentication)

The fault signs in to vCenter with `GOVC_USERNAME` and `GOVC_PASSWORD`, and to the guest with `VM_USER_NAME` and `VM_PASSWORD`. Go to [VMware fault authentication](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/authentication.md) to store them.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

**Required**

Tunable

Description

Default

`VM_NAME`

Name of the target VM as it appears in vCenter.

`VM_USER_NAME`

OS user account on the target VM.

`VM_PASSWORD`

Password for `VM_USER_NAME`.

**DNS chaos parameters**

`TARGET_HOSTNAMES`

Comma-separated list of hostnames to fail. Empty means fail every query.

`""`

`MATCH_SCHEME`

Matching scheme: `exact` or `substring`.

`substring`

`UPSTREAM_SERVER`

DNS server \(IP\) to forward unmatched queries to. Empty uses the guest's existing resolver.

`""`

`PORT`

UDP port the DNS interceptor binds to on the guest.

`54`

**Chaos**

`TOTAL_CHAOS_DURATION`

Total duration of the fault in seconds.

`30`

`CHAOS_INTERVAL`

Delay in seconds between iterations.

`10`

`SEQUENCE`

`parallel` or `serial`.

`parallel`

**Authentication**

`GOVC_URL`

vCenter server URL.

`""`

`GOVC_USERNAME`

vCenter user mapped to the chaos role.

`""`

`GOVC_PASSWORD`

Password for `GOVC_USERNAME`.

`""`

`GOVC_INSECURE`

Skip SSL certificate verification when set to `true`.

`true`

The fault also supports the [common tunables](../../../../../resilience-testing/chaos-testing/chaos-faults/common-tunables.md) shared by every fault.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The fault authenticates to vCenter, opens a Guest Operations session on `VM_NAME` as `VM_USER_NAME`, runs a DNS interceptor on `PORT` that fails queries matching `TARGET_HOSTNAMES` \(per `MATCH_SCHEME`\) and forwards the rest to `UPSTREAM_SERVER`, for `TOTAL_CHAOS_DURATION` seconds, then stops the interceptor.
- DNS queries for `TARGET_HOSTNAMES` fail \(NXDOMAIN or SERVFAIL\).
- Workloads that resolve those names get connection failures; callers may retry or trip circuit breakers.
- After the duration ends, the interceptor is stopped and normal DNS resolution resumes.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **DNS failure rate:** Use a Prometheus probe on your DNS metrics \(CoreDNS, BIND\) or a [command probe](../../../../../resilience-testing/chaos-testing/probes/command-probe.md) running `dig <hostname>` and asserting `NOERROR`.
- **Workload:** Use an [HTTP probe](../../../../../resilience-testing/chaos-testing/probes/http-probe.md) and assert error budget is respected.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the fault takes effect and then clears:
1. From inside the VM, query a target hostname.
For names in `TARGET_HOSTNAMES`, expect a failure status. For other names, expect `NOERROR`.
2. After the fault ends, repeat the query. All queries should resolve normally.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The chaos pod stops the interceptor via Guest Operations.
- **Abort the experiment early:** Stopping the experiment also stops the interceptor.
- **Manual recovery:** If the interceptor survived, SSH into the VM, find the listening process on `PORT` \(`sudo ss -lnup`\), and kill it.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Resolver configuration:** The workload must use the DNS interceptor's port for the fault to take effect. If the workload uses an external DNS server directly, the fault has no impact.
- `MATCH_SCHEME`**semantics:** `substring` matches any hostname that contains the target string; use `exact` for stricter matching.
- **VMware Tools required:** Without VMware Tools, the fault cannot run.
- **Single VM per run:** Each fault run targets one `VM_NAME`.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

VMware DNS chaos has no effect on the workload

Confirm the workload uses the DNS interceptor. If the workload caches DNS or uses its own resolver, update `/etc/resolv.conf` inside the VM to point to `127.0.0.1:<PORT>`, or run the interceptor on the system DNS port \(53\) with appropriate capability.

VMware DNS chaos fails with bind permission denied

Binding to ports below 1024 requires `sudo` or `CAP_NET_BIND_SERVICE`. The default `PORT`, `54`, is below 1024, so either run the interceptor as root or set `PORT` to 1024 or higher.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [VMware HTTP latency](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/linux/vmware-http-latency.md): Inject HTTP-level latency instead of breaking DNS.
- [VMware network loss](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/linux/vmware-network-loss.md): Drop packets at the network layer instead of failing DNS.

| [Previous VMware CPU Hog](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/linux/vmware-cpu-hog.md) | [Next VMware HTTP Latency](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/linux/vmware-http-latency.md) |

Last updated 12 days ago

Was this helpful?
```bash
dig <hostname> @127.0.0.1 -p <PORT>
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

VMware DNS chaos intercepts DNS queries on the Linux VM `VM_NAME` and returns errors for hostnames matching `TARGET_HOSTNAMES` \(compared via `MATCH_SCHEME`\) for `TOTAL_CHAOS_DURATION` seconds, then restores normal resolution. Non-matching queries are forwarded to `UPSTREAM_SERVER` \(or the guest's existing resolver when empty\). The fault listens on `PORT` and uses VMware Tools \(Guest Operations API\) to act inside the guest as `VM_USER_NAME`.

Use VMware DNS chaos to test how a workload on a VMware-hosted VM behaves when DNS resolution fails for a specific dependency: whether the caller retries correctly, whether circuit breakers trip, whether monitoring detects the regression within the alerting SLA, and whether on-call alerts fire correctly.

Property

Value

**Fault ID**

`vmware-dns-chaos`

**Target**

Linux VMs on vCenter

**Failure type**

Network

**Chaos infrastructure**

Kubernetes

**Supported environments**

Linux VMs with VMware Tools in all

**Reversible**

Yes. The fault stops its DNS interceptor when it ends.