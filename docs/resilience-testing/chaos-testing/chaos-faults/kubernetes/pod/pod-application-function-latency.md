---
title: "pod-application-function-latency"
path: /resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-application-function-latency.md
depth: 5
in_degree: 3
out_degree: 12
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Function-level timeout sensitivity:** When a payment-processing function takes 10 seconds instead of 100 ms, does the caller honor its timeout or hang?
- **Retry storms:** Does a slow function cause clients to retry, amplifying load on the rest of the system?
- **Thread-pool saturation:** Do slow function calls block worker threads to the point where the application stops accepting new work?
- **Circuit breaker tripping:** Does a slow function trip the circuit breaker after the configured slow-call ratio, and does the breaker recover correctly when the fault ends?
- **End-to-end SLO impact:** Does the added function-level latency cause a measurable regression in service-level p99, or does back-pressure absorb it cleanly?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later is installed in the target cluster. Go to [Get started](../../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **Target pod is Running:** The application pod is in the `Running` state.
- **Application is instrumented:** The application registers a name and exposes the target function to the chaos infrastructure. Without instrumentation, the chaos pod cannot reach the function.
- **Function is identifiable:** The function to slow is reachable by the name set in `TARGET_APPLICATION_FUNCTION`.
- **Workload selector defined:** The chaos experiment knows the target application by name.

### PermissionsDirect link to heading(permissions)

The fault needs no container privileges. The fault runs on a namespace-scoped or cluster-scoped install with only the .

Go to [Kubernetes fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/permissions.md) for the core rules and the container privileges each fault needs.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add Pod application function latency to an experiment in Chaos Studio.

**Required**

Tunable

Description

Default

`TARGET_APPLICATION_NAME`

Name of the target application as registered with the chaos infrastructure.

`TARGET_APPLICATION_FUNCTION`

Name of the function inside the target application to add latency to.

**Chaos**

`LATENCY`

Delay to add to each invocation of the target function, in milliseconds.

`10000`

`TOTAL_CHAOS_DURATION`

Duration of the fault in seconds.

`60`

The fault also supports the [common tunables](../../../../../resilience-testing/chaos-testing/chaos-faults/common-tunables.md) shared by every fault.

**Start small, increase gradually**

Start with a latency value close to the callers' configured timeout. If callers handle that gracefully, increase `LATENCY` to test how the system behaves under more extreme slowdown.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The fault signals the instrumented application to add `LATENCY` milliseconds to every invocation of the function named in `TARGET_APPLICATION_FUNCTION` for `TOTAL_CHAOS_DURATION` seconds.
- Calls to the named function take longer by approximately `LATENCY` ms. Other functions run at their normal speed.
- Caller-side metrics \(request latency, queue depth, in-flight requests\) rise to reflect the added delay.
- Clients with timeouts shorter than `LATENCY` cancel the call and may retry, multiplying load on the rest of the system.
- Thread-pool-bound applications saturate quickly if many concurrent callers wait on the slow function.
- Tracing systems show the function span growing by `LATENCY` ms; downstream spans are unchanged.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Function-level latency:** Use a [Prometheus probe](../../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on the function's p99 duration to confirm the rise matches `LATENCY`.
- **Caller timeouts:** Use an [HTTP probe](../../../../../resilience-testing/chaos-testing/probes/http-probe.md) against endpoints that exercise the function to detect rising timeouts.
- **Pod readiness:** Use a [command probe](../../../../../resilience-testing/chaos-testing/probes/command-probe.md) to fail when the target pod oscillates `NotReady` because of saturated probe paths.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the function is slower:
1. Time a call to the function from a client.
`time_total` should rise by approximately `LATENCY` ms.
2. Confirm the rise in your APM dashboard. The named function's p99 latency should track `LATENCY`. Spans downstream of the function should remain unchanged.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The function returns to its normal latency automatically.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio triggers the same cleanup path.
- **Stuck threads:** If the application is wedged because of saturated thread pools, restart the pod to clear in-flight blocked work.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Instrumentation required:** The fault only affects applications that have registered themselves and their functions with the chaos infrastructure. Uninstrumented applications cannot be targeted.
- **Function-name granularity:** Only one function at a time is targeted. Use multiple experiments in sequence for multi-function scenarios.
- **No payload control:** The fault delays the function call; it does not modify return values, arguments, or error behavior. Use Pod application function error to inject a failure instead.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

Pod application function latency experiment stays Pending or never starts

Inspect the chaos pods with `kubectl describe pod <chaos-pod> -n <chaos-namespace>`. The most common causes are taints on the target node that the chaos pods do not tolerate, insufficient resources, or a Pod Security admission policy. Add the required tolerations, or adjust the namespace's Pod Security level.

No latency observed during Pod application function latency

The most common causes are: `TARGET_APPLICATION_NAME` does not match the registered application name; `TARGET_APPLICATION_FUNCTION` does not match a registered function; the application image does not include the chaos instrumentation; or the call path under test never invokes the named function. Verify registration by listing instrumented applications and confirm by timing a known client call before, during, and after the fault.

Function calls remain slow after Pod application function latency ends

Check whether the application has saturated thread or connection pools that have not drained. Restart the pod to recover, and consider lowering `LATENCY` or shortening `TOTAL_CHAOS_DURATION` for the next run.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [Pod application function error](../../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-application-function-error.md): Inject an error into a function instead of slowing it.
- [Pod JVM method latency](../../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-jvm-method-latency.md): JVM-specific method-level latency injection.
- [Pod HTTP latency](../../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-http-latency.md): Add latency to HTTP responses at the network layer.

| [Previous Pod Application Function Exception](../../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-application-function-exception.md) | [Next Pod Autoscaler](../../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-autoscaler.md) |

Last updated 13 days ago

Was this helpful?
```bash
kubectl run -n <namespace> tester --image=nicolaka/netshoot --rm -it -- \

 curl -w "time=%{time_total}\n" -o /dev/null -s http://<service>:<port>/<endpoint-that-calls-the-function>
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Pod application function latency adds a configurable delay to a specific function in an instrumented application for a configurable duration. Only the named function is slowed; other application code paths run at their normal speed. When the fault ends, the function returns to its normal latency immediately.

Use Pod application function latency to test how callers and dependents behave when a specific business function suddenly becomes slow: a third-party SDK that stalls on a code path, a wrapper around a slow database call, or a side-effecting operation that needs to obey strict client timeouts.

Property

Value

**Fault ID**

`pod-application-function-latency`

**Target**

Pods of a Kubernetes workload

**Failure type**

Application

**Chaos infrastructure**

Kubernetes

**Supported environments**

All

**Reversible**

Yes. The function returns to normal when the fault ends.