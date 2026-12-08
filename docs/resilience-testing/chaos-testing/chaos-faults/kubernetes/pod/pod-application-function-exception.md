---
title: "pod-application-function-exception"
path: /resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-application-function-exception.md
depth: 5
in_degree: 3
out_degree: 10
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Unchecked exception propagation:** When a deep function throws, does the request boundary catch the exception, log it, and return a clean response, or does the stack trace leak to the client?
- **Exception-aware fallback paths:** Does a wrapper that catches a specific exception type route to a fallback implementation, or does it rethrow and break the caller?
- **Retry filter correctness:** Do retry policies treat the injected exception as retryable or non-retryable as intended, and does the policy match the framework's behavior?
- **Circuit breaker behavior:** Does a circuit breaker that counts exceptions open after the configured failure threshold and short-circuit subsequent calls?
- **Observability coverage:** Does the exception surface in traces, logs, and alerts with the right error type and message?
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

Configure the following tunables when you add Pod application function exception to an experiment in Chaos Studio.

**Required**

Tunable

Description

Default

`TARGET_APPLICATION_NAME`

Name of the target application as registered with the chaos infrastructure.

`TARGET_APPLICATION_FUNCTION`

Name of the function inside the target application to throw the exception from.

**Chaos**

`MESSAGE`

Exception message attached to the injected throw. Empty uses a default message.

`""`

`TOTAL_CHAOS_DURATION`

Duration of the fault in seconds.

`60`

The fault also supports the [common tunables](../../../../../resilience-testing/chaos-testing/chaos-faults/common-tunables.md) shared by every fault.

**Use a recognizable exception message**

Set `MESSAGE` to a unique string so you can grep logs and traces to confirm the injected exception during analysis.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The fault signals the instrumented application to make the function named in `TARGET_APPLICATION_FUNCTION` throw an exception containing `MESSAGE` for `TOTAL_CHAOS_DURATION` seconds.
- Calls to the named function throw the configured exception. Other functions in the same application run normally.
- Direct callers see the exception propagate up the stack unless they catch it. Frameworks may surface it as a 5xx response, a queued message rollback, or a propagated failure depending on the runtime.
- Downstream services may see reduced or absent traffic if the throwing function fronted upstream calls.
- Error dashboards and traces should show the injected exception type and message alongside any cascading failures.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Application error rate:** Use an [HTTP probe](../../../../../resilience-testing/chaos-testing/probes/http-probe.md) against endpoints that exercise the function to detect 4xx/5xx spikes.
- **Function-level metrics:** Use a [Prometheus probe](../../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on the function's exception counter or success rate to confirm the injection.
- **Application logs:** Use a [command probe](../../../../../resilience-testing/chaos-testing/probes/command-probe.md) to grep container logs for the configured `MESSAGE`.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the function is throwing:
1. Exercise the function from a client.
The response should reflect the failure, either as an HTTP error or an error payload that mentions the injected exception.
2. Confirm the exception surfaces in logs.
The configured `MESSAGE` should appear in stack traces or error logs for each thrown invocation.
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
- **Exception type is fixed by the instrumentation:** The runtime exception type thrown is determined by the application's instrumentation layer; only `MESSAGE` is configurable. Use Pod JVM method exception for JVM-specific exception-type control.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

Pod application function exception experiment stays Pending or never starts

Inspect the chaos pods with `kubectl describe pod <chaos-pod> -n <chaos-namespace>`. The most common causes are taints on the target node that the chaos pods do not tolerate, insufficient resources, or a Pod Security admission policy. Add the required tolerations, or adjust the namespace's Pod Security level.

No exceptions observed during Pod application function exception

The most common causes are: `TARGET_APPLICATION_NAME` does not match the registered application name; `TARGET_APPLICATION_FUNCTION` does not match a registered function; the application image does not include the chaos instrumentation; or the call path under test never invokes the named function. Verify registration by listing instrumented applications and confirm by exercising the function with a known client.

Function appears to throw intermittently after Pod application function exception ends

Check whether the application has a circuit breaker or cooldown window that keeps the function in a degraded state after the injection ends. Adjust the circuit breaker reset interval or restart the pod to clear it.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [Pod application function error](../../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-application-function-error.md): Inject an error from a function instead of throwing an exception.
- [Pod application function latency](../../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-application-function-latency.md): Inject latency into a function instead of failing it.
- [Pod JVM method exception](../../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-jvm-method-exception.md): JVM-specific method-level exception injection with full exception-type control.

| [Previous Pod Application Function Error](../../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-application-function-error.md) | [Next Pod Application Function Latency](../../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-application-function-latency.md) |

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

Pod application function exception causes a specific function in an instrumented application to throw a configurable exception for a configurable duration. Only the named function is affected; other application code paths run normally. When the fault ends, the function returns to its normal behavior immediately.

Use Pod application function exception to validate how callers and dependents behave when a specific business function starts throwing: an unchecked exception from a library wrapper, a domain-specific exception from a validation routine, or any failure path that propagates as a thrown exception rather than a returned error.

Property

Value

**Fault ID**

`pod-application-function-exception`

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