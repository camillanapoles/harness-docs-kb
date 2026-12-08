---
title: "pod-application-function-error"
path: /resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-application-function-error.md
depth: 5
in_degree: 3
out_degree: 12
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Third-party SDK failure simulation:** Inject errors into a wrapper around a payment or auth SDK and confirm callers fall back or queue retries.
- **Core-function failure modes:** When a critical business function raises an unexpected error, does the request fail closed, or does partial work leak through?
- **Retry and fallback validation:** Do retry budgets respect maximum attempts, or do retries amplify load on downstream services?
- **Circuit breaker behavior:** Does a circuit breaker around the failing function open after the configured failure threshold and short-circuit subsequent calls?
- **Observability coverage:** Does the failure surface in dashboards, traces, and alerts as expected, or does it slip past monitoring?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later is installed in the target cluster. Go to [Get started](../../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **Target pod is Running:** The application pod is in the `Running` state.
- **Application is instrumented:** The application registers a name and exposes the target function to the chaos infrastructure. Without instrumentation, the chaos pod cannot reach the function.
- **Function is identifiable:** The function to fail is reachable by the name set in `TARGET_APPLICATION_FUNCTION`.
- **Workload selector defined:** The chaos experiment knows the target application by name.

### PermissionsDirect link to heading(permissions)

The fault needs no container privileges. The fault runs on a namespace-scoped or cluster-scoped install with only the .

Go to [Kubernetes fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/permissions.md) for the core rules and the container privileges each fault needs.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add Pod application function error to an experiment in Chaos Studio.

**Required**

Tunable

Description

Default

`TARGET_APPLICATION_NAME`

Name of the target application as registered with the chaos infrastructure.

`TARGET_APPLICATION_FUNCTION`

Name of the function inside the target application to inject the error into.

**Chaos**

`MESSAGE`

Error message attached to the injected failure. Empty uses a default message.

`""`

`TOTAL_CHAOS_DURATION`

Duration of the fault in seconds.

`60`

The fault also supports the [common tunables](../../../../../resilience-testing/chaos-testing/chaos-faults/common-tunables.md) shared by every fault.

**Use a recognizable error message**

Set `MESSAGE` to a unique string so you can grep logs and traces to confirm the injected failure during analysis.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The fault signals the instrumented application to make the function named in `TARGET_APPLICATION_FUNCTION` raise an error containing `MESSAGE` for `TOTAL_CHAOS_DURATION` seconds.
- Calls to the named function fail with the configured error message. Other functions in the same application run normally.
- Direct callers of the function surface the failure as exceptions, error responses, or queued retries depending on the language and framework.
- Downstream services may see reduced or absent traffic if the failing function fronted upstream calls.
- Error dashboards and traces should show the injected error message alongside any cascading failures.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Application error rate:** Use an [HTTP probe](../../../../../resilience-testing/chaos-testing/probes/http-probe.md) against endpoints that exercise the function to detect 4xx/5xx spikes.
- **Function-level metrics:** Use a [Prometheus probe](../../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on the function's error counter or success rate to confirm the failure injection.
- **Application logs:** Use a [command probe](../../../../../resilience-testing/chaos-testing/probes/command-probe.md) to grep container logs for the configured `MESSAGE`.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the function is failing:
1. Exercise the function from a client.
The response should reflect the failure, either as an HTTP error or an error payload.
2. Confirm the failure surfaces in logs.
The configured `MESSAGE` should appear with each failed invocation.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The function returns to its normal behavior automatically.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio triggers the same cleanup path.
- **Stuck state:** If the application caches the failure \(for example by tripping a circuit breaker that does not reset on its own\), restart the pod to clear the cached state.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Instrumentation required:** The fault only affects applications that have registered themselves and their functions with the chaos infrastructure. Uninstrumented applications cannot be targeted.
- **Function-name granularity:** Only one function at a time is targeted. Use multiple experiments in sequence for multi-function scenarios.
- **No payload control:** The fault raises an error from the function; it does not modify return values or arguments. Use Pod JVM modify return for JVM-specific return-value modification.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

Pod application function error experiment stays Pending or never starts

Inspect the chaos pods with `kubectl describe pod <chaos-pod> -n <chaos-namespace>`. The most common causes are taints on the target node that the chaos pods do not tolerate, insufficient resources, or a Pod Security admission policy. Add the required tolerations, or adjust the namespace's Pod Security level.

No errors observed during Pod application function error

The most common causes are: `TARGET_APPLICATION_NAME` does not match the registered application name; `TARGET_APPLICATION_FUNCTION` does not match a registered function; the application image does not include the chaos instrumentation; or the call path under test never invokes the named function. Verify registration by listing instrumented applications and confirm by exercising the function with a known client.

Function appears to fail intermittently after Pod application function error ends

Check whether the application has a circuit breaker or cooldown window that keeps the function in a degraded state after the injection ends. Adjust the circuit breaker reset interval or restart the pod to clear it.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [Pod application function latency](../../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-application-function-latency.md): Inject latency into a function instead of failing it.
- [Pod JVM method exception](../../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-jvm-method-exception.md): JVM-specific method-level exception injection.
- [Pod JVM modify return](../../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-jvm-modify-return.md): Modify the return value of a JVM method instead of raising an exception.

| [Previous Pod API Status Code](../../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-api-status-code.md) | [Next Pod Application Function Exception](../../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-application-function-exception.md) |

Last updated 13 days ago

Was this helpful?
```bash
kubectl run -n <namespace> tester --image=nicolaka/netshoot --rm -it -- \

 curl -s http://<service>:<port>/<endpoint-that-calls-the-function>
```
```bash
kubectl logs -n <namespace> <target-pod> --tail=200 | grep "<MESSAGE>"
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Pod application function error causes a specific function in an instrumented application to raise a configurable error for a configurable duration. Only the named function is affected; other application code paths run normally. When the fault ends, the function returns to its normal behavior immediately.

Use Pod application function error to validate how callers and dependents behave when a specific business function starts failing: a third-party SDK that throws on a code path, a wrapper that emits a custom exception, or a side-effecting operation that suddenly returns an error.

Property

Value

**Fault ID**

`pod-application-function-error`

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