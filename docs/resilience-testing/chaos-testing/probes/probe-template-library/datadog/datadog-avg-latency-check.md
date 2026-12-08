---
title: "datadog-avg-latency-check"
path: /resilience-testing/chaos-testing/probes/probe-template-library/datadog/datadog-avg-latency-check.md
depth: 5
in_degree: 3
out_degree: 3
images_b64: 0
---
## Infrastructure typeDirect link to heading(infrastructure-type)

This template runs on the following infrastructure:
- **Kubernetes**

## Use casesDirect link to heading(use-cases)

Datadog Avg Latency Check probe helps you:
- Verify mean latency stays within budget during chaos
- Monitor average response time after fault injection
- Validate latency stability across experiment phases
- Compare baseline and post-chaos average latency
* * *

## OverviewDirect link to heading(overview)

This probe queries Datadog APM for the `latency_avg` stat of the target service, converts seconds to milliseconds using the formula `avgLatency*1000`, and compares the mean aggregated value against your threshold.

### Probe typeDirect link to heading(probe-type)

**APM Probe \(Datadog\)**

### PrerequisitesDirect link to heading(prerequisites)
- Kubernetes chaos infrastructure with Harness Delegate
- A configured [Datadog connector](../../../../../resilience-testing/chaos-testing/probes/apm-probes.md)
- Datadog APM instrumented on the target service
- Probe variable `SERVICE_NAME` set at experiment runtime
* * *

## Probe propertiesDirect link to heading(probe-properties)

### ComparatorDirect link to heading(comparator)

Type

Criteria

Default value

float

<=

300

The probe passes when the mean average latency \(in milliseconds\) is less than or equal to the comparator value.

### Datadog APM probe inputsDirect link to heading(datadog-apm-probe-inputs)

Field

Description

Default

Identifier of the Datadog connector

Required at runtime

Look-back window in minutes

10

`queryType`

Datadog query API version

v2

`queries[0].name`

Query alias used in the formula

avgLatency

`queries[0].dataSource`

Metric source type

apm\_metrics

`queries[0].params.env`

Datadog APM environment

`<+probe.variables.ENV>`

`queries[0].params.service`

Datadog APM service name

`<+probe.variables.SERVICE_NAME>`

`queries[0].params.stat`

APM latency stat

latency\_avg

`formula`

Converts seconds to milliseconds

avgLatency\*1000

`aggregation`

Aggregation over the time window

mean

### Probe variablesDirect link to heading(probe-variables)

Variable

Required

`SERVICE_NAME`

Yes

`ENV`

Datadog APM environment tag

No

### Configurable inputsDirect link to heading(configurable-inputs)

Input

`CONNECTOR_ID`

Datadog connector identifier
`DURATION_IN_MIN`

`COMPARATOR_VALUE`

Average latency threshold in milliseconds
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

The probe cannot read APM metrics from Datadog

The template uses the `apm_metrics` data source, so the application key on the Datadog connector requires both the `timeseries_query` and `apm_read` scopes. Go to to check the scopes for each query mode.

The probe returns no data for the target service

`SERVICE_NAME` must match the Datadog APM service name of a service that is instrumented with Datadog APM. `ENV` is optional; if you set it, it must match the APM environment tag of that service.

The probe fails even though average latency looks normal in Datadog

The formula `avgLatency*1000` converts seconds to milliseconds, so the probe compares the result in milliseconds. Enter `COMPARATOR_VALUE` in milliseconds, for example `300` for 300 ms.
* * *

## Next stepsDirect link to heading(next-steps)
- Go to [Datadog P95 Latency Check](../../../../../resilience-testing/chaos-testing/probes/probe-template-library/datadog/datadog-p95-latency-check.md) to validate p95 latency.
- Go to [Datadog APM Probe Templates](../../../../../resilience-testing/chaos-testing/probes/probe-template-library/datadog/index.md) to browse all Datadog probe templates.

Last updated 1 month ago

Was this helpful?
```
probe:
 - name: datadog-avg-latency-check
  type: apmProbe
  mode: Continuous
  apmProbe/inputs:
   type: Datadog
   comparator:
    type: float
    value: "300"
    criteria: <=
   datadogApmProbeInputs:
    connectorID: <+connector.identifier>
    durationInMin: 10
    queryType: v2
    queries:
     - name: avgLatency
      dataSource: apm_metrics
      params:
       env: <+probe.variables.ENV>
       service: <+probe.variables.SERVICE_NAME>
       stat: latency_avg
    formula: avgLatency*1000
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

Datadog APM average latency check validates the average latency of a service using Datadog APM metrics. The target service and environment are supplied at runtime via probe variables, allowing this probe to be reused across services.