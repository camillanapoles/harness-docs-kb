---
title: "cf-app-jvm-modify-return"
path: /resilience-testing/chaos-testing/chaos-faults/cloud-foundry/cf-app-jvm-modify-return.md
depth: 4
in_degree: 3
out_degree: 8
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Null-safety validation:** Confirm callers handle `null` returns from a method that normally returns a value.
- **Corrupted-data resilience:** Test the caller's response to obviously-wrong return values.
- **Feature-flag bypass:** Force a method to return a specific value \(for example, `false`\) to short-circuit a flag and exercise the disabled code path.
- **Cache poisoning rehearsal:** Simulate a poisoned cache layer returning incorrect values.
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Linux chaos infrastructure installed in one of the , with network access to the Cloud Foundry API and UAA endpoints.
- **CF and BOSH credentials:** The `CF_*`, `UAA_SERVER_ENDPOINT`, and `BOSH_*` credentials are configured on the chaos infrastructure host. Go to [Cloud Foundry fault authentication](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/authentication.md) to set them.
- **Target identifiers:** You know the `organization`, `space`, `app`, and the `boshDeployment`.
- **Java app:** The target app exposes a JVM agent on `port` \(default `9091`\).
- **Return-type compatibility:** The value you provide in `return` is assignable to the method's declared return type.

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

Configure the following tunables when you add CF app JVM modify return to an experiment in Chaos Studio.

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

Fully qualified class name.

`method`

Method on `class` to instrument.

`return`

Value to return from every invocation. Must be assignable to the method's declared return type \(for example, `null`, `false`, `0`, `"failure"`\).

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

Value of `JAVA_HOME`.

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

### Force a method to return nullDirect link to heading(force-a-method-to-return-null)

This example makes every call to `com.example.UserRepository.findById` in `cf-app` return `null` for 30 seconds.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The fault authenticates to Cloud Foundry and BOSH, locates the target app instance\(s\), attaches an agent to the JVM via the debug port, and installs a rule that returns the configured `return` value for every call to `class.method`. The rule is removed when `duration` elapses.
- Every invocation of the targeted method returns the configured `return` value, bypassing the method's normal body.
- Callers observe whatever happens next given the unexpected value: fallbacks, defensive checks, downstream errors.
- After the fault ends, the method returns to its normal behavior.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Caller response:** Use an [HTTP probe](../../../../resilience-testing/chaos-testing/probes/http-probe.md) on an endpoint that calls the method and assert the expected fallback or error response.
- **Logs:** Verify the caller logs the unexpected value at the right severity.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- The instrumentation is removed at the end of `duration`, restoring the method's normal behavior.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Name-only matching:** Matches methods by name only; overloaded methods on the same class all receive the override.
- **Literal values only:** The return value must be expressible as a literal compatible with the declared return type. Complex object construction is not supported.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

CF app JVM modify return fails because the agent rejects the configured return value

The value in `return` must be assignable to the method's declared return type. For object returns, common choices are `null` or a static reference. For primitive returns use the literal form \(`true`, `false`, `0`, `42`\).

Caller still observes the original return value

The method may have been JIT-inlined before the agent attached. Restart the app instance and rerun the experiment so the method is recompiled with the instrumentation in place.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [CF app JVM method exception](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/cf-app-jvm-method-exception.md): Make the method throw an exception instead of returning a wrong value.
- [CF app JVM method latency](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/cf-app-jvm-method-latency.md): Make the method slow.

| [Previous CF App JVM Method Latency](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/cf-app-jvm-method-latency.md) | [Next CF App JVM Trigger GC](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/cf-app-jvm-trigger-gc.md) |

Last updated 12 days ago

Was this helpful?
```
apiVersion: litmuschaos.io/v1alpha1
kind: LinuxFault
metadata:
 name: cf-app-jvm-modify-return
 labels:
  name: app-jvm-modify-return
spec:
 cfAppJVMChaos/inputs:
  duration: 30s
  deploymentModel: model-2
  faultInjectorLocation: vSphere
  app: cf-app
  organization: dev-org
  space: dev-space
  boshDeployment: cf
  class: com.example.UserRepository
  method: findById
  return: "null"
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

CF app JVM modify return overrides the return value of a specific JVM method \(`class`.`method`\) inside a running Java app. Every invocation of the method returns the value you provide in `return` for `duration` seconds, after which the method behaves normally again.

Use CF app JVM modify return to simulate corrupted upstream data, unexpected `null` returns, stale cache values, or wrong-type responses, and validate the caller's defensive checks, fallbacks, and observability.

Property

Value

**Fault ID**

`cf-app-jvm-modify-return`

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