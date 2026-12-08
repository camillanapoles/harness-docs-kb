---
title: "cf-app-jvm-method-exception"
path: /resilience-testing/chaos-testing/chaos-faults/cloud-foundry/cf-app-jvm-method-exception.md
depth: 4
in_degree: 3
out_degree: 8
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Catch-block coverage:** Confirm exceptions raised by a key method are caught and mapped to the expected user-visible response.
- **Retry budgets:** Validate the caller does not retry indefinitely on a permanent-looking exception.
- **Circuit-breaker behavior:** Confirm the breaker opens after the configured threshold.
- **Observability:** Verify the exception surfaces in logs and metrics with the right severity and tags.
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Linux chaos infrastructure installed in one of the , with network access to the Cloud Foundry API and UAA endpoints.
- **CF and BOSH credentials:** The `CF_*`, `UAA_SERVER_ENDPOINT`, and `BOSH_*` credentials are configured on the chaos infrastructure host. Go to [Cloud Foundry fault authentication](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/authentication.md) to set them.
- **Target identifiers:** You know the `organization`, `space`, `app`, and the `boshDeployment`.
- **Java app:** The target app exposes a JVM agent on `port` \(default `9091`\).
- **Method signature:** You know the fully qualified class name and method name to target. Overloaded methods are matched by name; restrict the experiment in test environments to avoid false targets.

### PermissionsDirect link to heading(permissions)

Action

Requirement

List apps the CF user can access

`SpaceDeveloper`, `SpaceAuditor`, `OrgManager`, or `OrgAuditor`; scopes `cloud_controller.read` or `cloud_controller.admin`

List BOSH deployments

BOSH user with `bosh.read` scope

SSH to a Diego cell via BOSH

BOSH UAA token with `bosh.ssh` or `bosh.admin` scope

Attach the JVM agent to the target container

Operator with `sudo` or root on the cell host

Go to [Cloud Foundry fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/permissions.md) for the combined permissions that cover every Cloud Foundry fault.

### AuthenticationDirect link to heading(authentication)

The fault signs in to the Cloud Foundry API with `CF_USERNAME` and `CF_PASSWORD`, and to the BOSH director with `BOSH_CLIENT` and `BOSH_CLIENT_SECRET`. Go to [Cloud Foundry fault authentication](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/authentication.md) to configure them on the chaos infrastructure host.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add CF app JVM method exception to an experiment in Chaos Studio.

**Required**

Tunable

Description

Default

`deploymentModel`

Linux chaos infrastructure placement model. One of `model-1` or `model-2`.

`organization`

CF organization that owns the app.

`space`

CF space within the organization.

`app`

Java app whose method is targeted.

`class`

Fully qualified class name \(for example, `com.example.OrderService`\).

`method`

Method on `class` to instrument.

`exception`

Fully qualified exception class to throw \(for example, `java.lang.RuntimeException`\).

**Chaos**

`duration`

Total chaos duration.

`30s`

`rampTime`

Wait period in seconds before and after the fault.

`0`

**Targeting**

`instanceAffectedPercentage`

Percentage of instances to target. `0` targets exactly one.

**Advanced**

`port`

JVM agent port inside the container.

`9091`

`javaHome`

Value of `JAVA_HOME`. Not required if the Java binary is on the container's `PATH`.

`""`

`boshDeployment`

BOSH deployment name. Required for `deploymentModel: model-2`.

`""`

`faultInjectorLocation`

`local` or `vSphere`. Required for `deploymentModel: model-2`.

`local`

`faultInjectorPort`

Local port used by the fault-injector.

`50320`

`skipSSLValidation`

Skip SSL validation when calling CF APIs.

`false`

The fault also supports the [common tunables](../../../../resilience-testing/chaos-testing/chaos-faults/common-tunables.md) shared by every fault.

### Throw a custom exceptionDirect link to heading(throw-a-custom-exception)

This example makes every call to `com.example.OrderService.placeOrder` in `cf-app` throw `com.example.OrderRejectedException` for 30 seconds.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The fault authenticates to Cloud Foundry and BOSH, locates the target app instance\(s\), attaches an agent to the JVM via the debug port, and installs a rule that makes every call to `class.method` throw an instance of `exception`. The rule is removed when `duration` elapses.
- Every invocation of the targeted method throws the configured exception until the rule is removed.
- Callers experience whatever error path your application defines for that exception \(HTTP 500, mapped 4xx, retry-then-fail, circuit-breaker open, and so on\).
- After the fault ends, the method returns to its normal implementation.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Caller-side error rate:** Use an [HTTP probe](../../../../resilience-testing/chaos-testing/probes/http-probe.md) on an endpoint that calls the targeted method.
- **Exception logs:** Confirm the configured exception appears in the app's logs with the expected severity.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- The instrumentation is removed when `duration` elapses, restoring normal behavior.
- If the experiment is aborted, the fault still attempts to remove the rule before exiting.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Name-only matching:** Matches methods by name only. Overloaded methods on the same class throw the exception regardless of signature.
- **No synthesized stack trace:** The fault does not synthesise a stack trace; the exception originates inside the JVM agent.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

CF app JVM method exception fails with 'class or method not found'

Confirm the fully qualified class name \(with package\) and method name match the loaded code exactly. Class names are case-sensitive. Use `cf ssh <app> -c 'jcmd 1 GC.class_histogram'` to inspect what is loaded.

Method still returns normally after the fault starts

The targeted method may not have been called during the chaos window, or it was JIT-inlined before the agent attached. Generate traffic through the endpoint that calls the method, or restart the app instance before re-running.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [CF app JVM method latency](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/cf-app-jvm-method-latency.md): Make the same method slow instead of failing.
- [CF app JVM modify return](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/cf-app-jvm-modify-return.md): Make the method return a different value instead of throwing.

| [Previous CF App JVM Memory Stress](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/cf-app-jvm-memory-stress.md) | [Next CF App JVM Method Latency](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/cf-app-jvm-method-latency.md) |

Last updated 12 days ago

Was this helpful?
```
apiVersion: litmuschaos.io/v1alpha1
kind: LinuxFault
metadata:
 name: cf-app-jvm-method-exception
 labels:
  name: app-jvm-method-exception
spec:
 cfAppJVMChaos/inputs:
  duration: 30s
  deploymentModel: model-2
  faultInjectorLocation: vSphere
  app: cf-app
  organization: dev-org
  space: dev-space
  boshDeployment: cf
  class: com.example.OrderService
  method: placeOrder
  exception: com.example.OrderRejectedException
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

CF app JVM method exception forces a specific JVM method \(`class`.`method`\) inside a running Java app to throw the exception class you specify in `exception`. The fault lasts for `duration` seconds, after which the method behaves normally again.

Use CF app JVM method exception to validate the application's error-handling paths: try/catch coverage, exception-mapping, retry budgets, dead-letter queues, and circuit-breaker trips. It is also useful for testing how upstream consumers handle a known synchronous failure pattern.

Property

Value

**Fault ID**

`cf-app-jvm-method-exception`

**Target**

Java app instances on Cloud Foundry

**Failure type**

Application

**Chaos infrastructure**

Linux

**Supported environments**

Java apps in all . Non-Java apps are not supported.

**Reversible**

Yes. The fault removes its JVM instrumentation when it ends.