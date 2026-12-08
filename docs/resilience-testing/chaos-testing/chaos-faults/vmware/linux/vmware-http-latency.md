---
title: "vmware-http-latency"
path: /resilience-testing/chaos-testing/chaos-faults/vmware/linux/vmware-http-latency.md
depth: 5
in_degree: 4
out_degree: 10
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Slow downstream service:** When the service slows by `LATENCY` ms, does the caller honour its timeout?
- **Partial slowdown:** With `TOXICITY < 100`, only a percentage of requests slow down: do tail-latency dashboards reflect this correctly?
- **Retry-storm risk:** Do retries amplify the load when responses slow?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **VMware Tools running on the guest:** Verify with `vmware-toolbox-cmd -v`.
- **HTTP proxy binary installed inside the guest:** Go to to install Toxiproxy.
- **Free port:** `PROXY_PORT` is not already in use on `NETWORK_INTERFACE`.
- **Capability for the port:** `VM_USER_NAME` can bind `PROXY_PORT` \(ports below 1024 require `sudo` or `CAP_NET_BIND_SERVICE`\).
- **Traffic redirected to the proxy:** The fault's traffic-redirection requires `iptables` or equivalent to send service traffic through `PROXY_PORT`.
- **vCenter chaos role:** `GOVC_USERNAME` is mapped to the chaos role per [VMware permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/permissions.md).

### PermissionsDirect link to heading(permissions)

**On vCenter.** Map `GOVC_USERNAME` to the chaos role described in [VMware permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/permissions.md). The role needs Guest Operations \(Program execution, Modifications, Queries\).

**On the guest OS.** `VM_USER_NAME` must be able to launch the HTTP chaos binary, bind `PROXY_PORT`, and update `iptables` rules for traffic redirection.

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

**HTTP chaos parameters**

`NETWORK_INTERFACE`

Interface where the proxy is inserted.

`ens160`

`TARGET_SERVICE_PORT`

Port of the target HTTP service on the guest.

`80`

`PROXY_PORT`

Port the chaos proxy listens on.

`8080`

`LATENCY`

HTTP response latency to inject in milliseconds.

`2000`

`TOXICITY`

Percentage of intercepted requests affected \(0-100\).

`100`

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

The fault authenticates to vCenter, opens a Guest Operations session on `VM_NAME` as `VM_USER_NAME`, runs an HTTP chaos proxy on `PROXY_PORT` of `NETWORK_INTERFACE`, redirects traffic destined for `TARGET_SERVICE_PORT` through the proxy, applies `LATENCY` ms of latency to `TOXICITY` percent of requests for `TOTAL_CHAOS_DURATION` seconds, then removes the redirection and stops the proxy.
- HTTP response latency on `TARGET_SERVICE_PORT` rises by `LATENCY` ms for `TOXICITY` percent of requests.
- Callers see higher round-trip latency; SLO-sensitive paths may breach.
- After the duration ends, the redirection is removed and the proxy stopped; latency returns to baseline.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **End-to-end latency:** Use an [HTTP probe](../../../../../resilience-testing/chaos-testing/probes/http-probe.md) from outside the VM and assert p95 within the SLA.
- **Caller behavior:** Use a Prometheus probe on caller-side timeout, retry, and circuit-breaker metrics.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the fault takes effect and then clears:
1. Send an HTTP request to the target service during the chaos window.
Latency should rise by `LATENCY` \(within `TOXICITY` percent of requests\).
2. Inspect `iptables` rules on the guest.
You should see the chaos redirection during the window and it should be removed afterwards.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The chaos pod removes the redirection and stops the proxy.
- **Abort the experiment early:** Stopping the experiment also removes the redirection and stops the proxy.
- **Manual recovery:** If the redirection remains, SSH into the VM and remove the offending `iptables` rule, and kill the chaos process listening on `PROXY_PORT`.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **HTTP only:** The fault affects HTTP traffic. HTTPS \(TLS\) requires the proxy to terminate TLS or the client to trust the proxy CA.
- **Single port per run:** Each fault run targets one `TARGET_SERVICE_PORT`.
- **VMware Tools required:** Without VMware Tools, the fault cannot run.
- **Traffic redirection invasive:** The fault mutates `iptables` NAT rules. Workloads that depend on specific NAT behavior may interact in unexpected ways.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

VMware HTTP latency has no observable effect

Verify that traffic is actually flowing through the chaos proxy \(`sudo iptables -t nat -L -n` on the guest\). Confirm `TARGET_SERVICE_PORT` matches the live service port. Confirm the workload talks HTTP, not HTTPS.

VMware HTTP latency fails with address already in use

Another process is already listening on `PROXY_PORT`. Either stop that process or choose a different `PROXY_PORT` in the experiment tunables.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [VMware HTTP reset peer](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/linux/vmware-http-reset-peer.md): Reset TCP connections instead of slowing them.
- [VMware HTTP response modify](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/linux/vmware-http-response-modify.md): Modify HTTP responses \(status code, body, headers\) instead of slowing them.
- [VMware network latency](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/linux/vmware-network-latency.md): Inject latency at the network layer instead of at HTTP layer.

| [Previous VMware DNS Chaos](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/linux/vmware-dns-chaos.md) | [Next VMware HTTP Reset Peer](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/linux/vmware-http-reset-peer.md) |

Last updated 12 days ago

Was this helpful?
```
time curl http://<VM_IP>:<TARGET_SERVICE_PORT>/health
```
```bash
sudo iptables -t nat -L -n
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

VMware HTTP latency adds `LATENCY` milliseconds to HTTP responses from the service listening on `TARGET_SERVICE_PORT` inside the Linux VM `VM_NAME`. The fault inserts an HTTP proxy on `PROXY_PORT` \(on interface `NETWORK_INTERFACE`\) that intercepts a `TOXICITY` percentage of traffic for `TOTAL_CHAOS_DURATION` seconds, then restores normal routing. The proxy is launched via VMware Tools \(Guest Operations API\) as `VM_USER_NAME`.

Use VMware HTTP latency to test how callers behave when a service slows down: whether the caller honours its timeout, whether circuit breakers trip, whether retries amplify load, whether monitoring detects the regression within the alerting SLA, and whether on-call alerts fire correctly.

Property

Value

**Fault ID**

`vmware-http-latency`

**Target**

Linux VMs on vCenter

**Failure type**

HTTP and API

**Chaos infrastructure**

Kubernetes

**Supported environments**

Linux VMs with VMware Tools in all

**Reversible**

Yes. The fault removes its traffic redirect and stops the proxy when it ends.