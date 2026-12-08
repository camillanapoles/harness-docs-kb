---
title: "datadog-memory-check"
path: /resilience-testing/chaos-testing/probes/probe-template-library/datadog/datadog-memory-check.md
depth: 5
in_degree: 3
out_degree: 3
images_b64: 0
---
## Infrastructure typeDirect link to heading(infrastructure-type)

This template runs on the following infrastructure:
- **Kubernetes**

## Use casesDirect link to heading(use-cases)

Datadog Memory Check probe helps you:
- Verify memory stays within limits during memory hog faults
- Monitor container memory after OOM-related chaos
- Validate memory limits during stress experiments
- Detect memory leaks under sustained load
* * *

## OverviewDirect link to heading(overview)

This probe queries Datadog for `sum:container.memory.usage` filtered by `kube_deployment` and `kube_namespace`, converts bytes to MiB using the formula `memory/1048576`, and compares the mean aggregated value against your threshold.

### Probe typeDirect link to heading(probe-type)

**APM Probe \(Datadog\)**

### PrerequisitesDirect link to heading(prerequisites)
- Kubernetes chaos infrastructure with Harness Delegate
- A configured [Datadog connector](../../../../../resilience-testing/chaos-testing/probes/apm-probes.md)
- Datadog agent reporting `container.memory.usage` for the target deployment
- Probe variables `SERVICE_NAME` and `NAMESPACE` set at experiment runtime
* * *

## Probe propertiesDirect link to heading(probe-properties)

### ComparatorDirect link to heading(comparator)

Type

Criteria

Default value

float

<=

1024

The probe passes when the mean memory usage \(in MiB\) is less than or equal to the comparator value.

### Datadog APM probe inputsDirect link to heading(datadog-apm-probe-inputs)

Field

Description

Default

Identifier of the Datadog connector

Required at runtime

Look-back window in minutes

5

`queryType`

Datadog query API version

v2

`queries[0].name`

Query alias used in the formula

memory

`queries[0].dataSource`

Metric source type

metrics

`queries[0].params.query`

Datadog metric query

`sum:container.memory.usage{kube_deployment:<+probe.variables.SERVICE_NAME>,kube_namespace:<+probe.variables.NAMESPACE>}`

`formula`

Converts query result to MiB

memory/1048576

`aggregation`

Aggregation over the time window

mean

### Probe variablesDirect link to heading(probe-variables)

Variable

Required

`SERVICE_NAME`

Kubernetes deployment name of the target service

Yes

`NAMESPACE`

Kubernetes namespace of the target service

### Configurable inputsDirect link to heading(configurable-inputs)

Input

`CONNECTOR_ID`

Datadog connector identifier
`DURATION_IN_MIN`

No

`COMPARATOR_VALUE`

Memory threshold in MiB
* * *

## Run propertiesDirect link to heading(run-properties)

Property

`timeout`

Maximum time to wait for the probe to complete

String

30s

`interval`

Time between probe executions

5s

`attempt`

Number of retry attempts before marking as failed

Integer

1

`pollingInterval`

Time between retry attempts

`initialDelay`

Initial delay before starting the probe

1s

`stopOnFailure`

Stop the experiment if the probe fails

Boolean

false

`verbosity`

Log verbosity level

debug
* * *

## Probe definitionDirect link to heading(probe-definition)

You can define this probe in your chaos experiment as follows:
* * *

## TroubleshootingDirect link to heading(troubleshooting)

The probe cannot read metrics from Datadog

The template uses the `metrics` data source, so the application key on the Datadog connector requires the `timeseries_query` scope. Go to to check the scopes for each query mode.

The probe returns no data for the target service

The query filters on `kube_deployment` and `kube_namespace`, so `SERVICE_NAME` must be the Kubernetes deployment name, not the Datadog APM service name, and `NAMESPACE` must be its namespace. Both variables are required, and the Datadog agent must report `container.memory.usage` for that deployment.

The probe fails even though memory usage looks normal in Datadog

The formula `memory/1048576` converts bytes to MiB, so the probe compares the result in MiB. Enter `COMPARATOR_VALUE` in MiB, for example `1024` for 1 GiB.
* * *

## Next stepsDirect link to heading(next-steps)
- Go to [Datadog CPU Check](../../../../../resilience-testing/chaos-testing/probes/probe-template-library/datadog/datadog-cpu-check.md) to validate CPU utilisation.
- Go to [Datadog APM Probe Templates](../../../../../resilience-testing/chaos-testing/probes/probe-template-library/datadog/index.md) to browse all Datadog probe templates.

Last updated 1 month ago

Was this helpful?
```
probe:
 - name: datadog-memory-check
  type: apmProbe
  mode: Continuous
  apmProbe/inputs:
   type: Datadog
   comparator:
    type: float
    value: "1024"
    criteria: <=
   datadogApmProbeInputs:
    connectorID: <+connector.identifier>
    durationInMin: 5
    queryType: v2
    queries:
     - name: memory
      dataSource: metrics
      params:
       query: sum:container.memory.usage{kube_deployment:<+probe.variables.SERVICE_NAME>,kube_namespace:<+probe.variables.NAMESPACE>}
    formula: memory/1048576
    aggregation: mean
  runProperties:
   timeout: 30s
   interval: 5s
   attempt: 1
   pollingInterval: 30s
   initialDelay: 1s
   stopOnFailure: false
   verbosity: debug
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Datadog memory check validates the memory utilisation of a service using Datadog container metrics. The target service name and Kubernetes namespace are supplied at runtime via probe variables, allowing this probe to be reused across services.