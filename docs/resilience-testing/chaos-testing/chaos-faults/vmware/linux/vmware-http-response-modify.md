---
title: "vmware-http-response-modify"
path: /resilience-testing/chaos-testing/chaos-faults/vmware/linux/vmware-http-response-modify.md
depth: 5
in_degree: 4
out_degree: 9
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Bad status codes:** When the service returns `503` instead of `200`, does the caller retry inside the SLO budget?
- **Garbled body:** When the body is replaced with arbitrary content, does the caller's parser handle the error gracefully?
- **Header injection / removal:** Does the workload depend on a header that may disappear?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **VMware Tools running on the guest:** Verify with `vmware-toolbox-cmd -v`.
- **HTTP proxy binary installed inside the guest:** Go to to install Toxiproxy.
- **Free port:** `PROXY_PORT` is not already in use on `NETWORK_INTERFACE`.
- **Capability for the port:** `VM_USER_NAME` can bind `PROXY_PORT` \(ports below 1024 require `sudo` or `CAP_NET_BIND_SERVICE`\).
- **Traffic redirected to the proxy:** The fault requires `iptables` \(or equivalent\) on the guest to route service traffic through `PROXY_PORT`.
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

`HTTP_CHAOS_TYPE`

Type of modification: `status_code`, `body`, or `header`.

`status_code`

`TARGET_SERVICE_PORT`

Port of the target HTTP service on the guest.

`80`

**Status code / body parameters**

Status code to return when `HTTP_CHAOS_TYPE=status_code`.

`""`

`MODIFY_RESPONSE_BODY`

If `true`, the body is also replaced with a default error payload matching the status code.

`true`

`RESPONSE_BODY`

Custom body to return instead of the default. Used with `HTTP_CHAOS_TYPE=body` or as the override body when `MODIFY_RESPONSE_BODY=true`.

`""`

**Header parameters**

`HEADERS_MAP`

JSON object of headers to add or modify, for example `{"X-Source":"chaos"}`.

`{}`

`HEADER_MODE`

`response` \(rewrite response headers\) or `request` \(rewrite request headers\).

`response`

**Proxy parameters**

`NETWORK_INTERFACE`

Interface where the proxy is inserted.

`ens160`

`PROXY_PORT`

Port the chaos proxy listens on.

`8080`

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

The fault also supports the [common tunables](../../../../../resilience-testing/chaos-testing/chaos-faults/common-tunables.md) shared by every fault.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The fault authenticates to vCenter, opens a Guest Operations session on `VM_NAME` as `VM_USER_NAME`, runs an HTTP chaos proxy on `PROXY_PORT` of `NETWORK_INTERFACE`, redirects traffic destined for `TARGET_SERVICE_PORT` through the proxy, and rewrites responses \(status code / body / headers per `HTTP_CHAOS_TYPE`\) for `TOXICITY` percent of requests for `TOTAL_CHAOS_DURATION` seconds, then removes the redirection and stops the proxy.
- HTTP responses on `TARGET_SERVICE_PORT` are mutated according to `HTTP_CHAOS_TYPE`:
 - `status_code`: Status is replaced with `STATUS_CODE`. If `MODIFY_RESPONSE_BODY=true`, the body is replaced as well.
 - `body`: The body is replaced with `RESPONSE_BODY`.
 - `header`: Headers are modified per `HEADERS_MAP` in `HEADER_MODE` direction.
- Callers may treat modified responses as errors and retry, or may surface incorrect data.
- After the duration ends, the redirection is removed; responses return to baseline.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **HTTP error rate:** Use an [HTTP probe](../../../../../resilience-testing/chaos-testing/probes/http-probe.md).
- **Caller retry behavior:** Use a Prometheus probe on caller-side retry and error metrics.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the fault takes effect and then clears:
1. Send an HTTP request to the target service during the chaos window.
For `HTTP_CHAOS_TYPE=status_code`, the response should show `STATUS_CODE` instead of the original.
2. After the fault ends, repeat the request. The response should match the original behavior of the service.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The chaos pod removes the redirection and stops the proxy.
- **Abort the experiment early:** Stopping the experiment also removes the redirection.
- **Manual recovery:** If the redirection remains, SSH into the VM and remove the offending `iptables` rule, and kill the chaos process listening on `PROXY_PORT`.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **HTTP only:** The fault affects HTTP traffic. HTTPS requires the proxy to terminate TLS or the client to trust the proxy CA.
- **Single port per run:** Each fault run targets one `TARGET_SERVICE_PORT`.
- `HEADERS_MAP`**format:** Must be valid JSON; invalid JSON causes the fault to error out.
- **VMware Tools required:** Without VMware Tools, the fault cannot run.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

VMware HTTP response modify has no observable effect

Verify that traffic is actually flowing through the chaos proxy \(`sudo iptables -t nat -L -n` on the guest\). Confirm `TARGET_SERVICE_PORT` matches the live service port. Confirm the workload talks HTTP, not HTTPS.

VMware HTTP response modify rejects HEADERS\_MAP as invalid JSON

`HEADERS_MAP` must be a flat JSON object of strings, for example `{"X-Source":"chaos"}`. Validate the JSON before submitting the experiment.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [VMware HTTP latency](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/linux/vmware-http-latency.md): Slow responses instead of modifying them.
- [VMware HTTP reset peer](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/linux/vmware-http-reset-peer.md): Reset connections instead of modifying responses.

| [Previous VMware HTTP Reset Peer](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/linux/vmware-http-reset-peer.md) | [Next VMware IO Stress](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/linux/vmware-io-stress.md) |

Last updated 12 days ago

Was this helpful?
```bash
curl -v http://<VM_IP>:<TARGET_SERVICE_PORT>/health
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

VMware HTTP response modify rewrites HTTP responses from the service listening on `TARGET_SERVICE_PORT` inside the Linux VM `VM_NAME`. Depending on `HTTP_CHAOS_TYPE`, the fault overrides the status code \(`STATUS_CODE`, optionally with a body via `MODIFY_RESPONSE_BODY` and `RESPONSE_BODY`\) or modifies headers \(`HEADERS_MAP`, `HEADER_MODE`\). The fault inserts an HTTP proxy on `PROXY_PORT` \(on interface `NETWORK_INTERFACE`\) that affects a `TOXICITY` percentage of traffic for `TOTAL_CHAOS_DURATION` seconds, then restores normal routing.

Use VMware HTTP response modify to test how callers behave when responses are corrupted: whether the caller honors error semantics for non-2xx status codes, whether body-parsing handles unexpected payloads gracefully, whether monitoring detects the regression within the alerting SLA, and whether on-call alerts fire correctly.

Property

Value

**Fault ID**

`vmware-http-response-modify`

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