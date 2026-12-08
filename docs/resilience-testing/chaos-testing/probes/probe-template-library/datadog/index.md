---
title: "index"
path: /resilience-testing/chaos-testing/probes/probe-template-library/datadog/index.md
depth: 5
in_degree: 8
out_degree: 9
images_b64: 0
---
## Next stepsDirect link to heading(next-steps)
- Go to [Datadog probe](../../../../../resilience-testing/chaos-testing/probes/apm-probes/datadog-apm-probes.md) to configure a custom Datadog probe.
- Go to [APM probes](../../../../../resilience-testing/chaos-testing/probes/apm-probes.md) to understand APM probe types and connectors.
- Go to [Built-in Probe Templates](../../../../../resilience-testing/chaos-testing/probes/probe-templates.md) to browse all probe template categories.

Last updated 11 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Pre-built Datadog APM Probe templates for validating service health using Datadog metrics during chaos experiments. These templates query Datadog container metrics or APM metrics and compare the result against a threshold you configure at runtime.

Here are Datadog probe templates that you can use in your chaos experiments.

**Datadog CPU Check**

Validates the CPU utilisation of a service using Datadog container metrics.

datadog cpu metrics kubernetes

**Datadog Memory Check**

Validates the memory utilisation of a service using Datadog container metrics.

datadog memory metrics kubernetes

**Datadog P95 Latency Check**

Validates the p95 latency of a service using Datadog APM metrics.

datadog apm latency p95

**Datadog P99 Latency Check**

Validates the p99 latency of a service using Datadog APM metrics.

datadog apm latency p99

**Datadog Avg Latency Check**

Validates the average latency of a service using Datadog APM metrics.

datadog apm latency avg

**Datadog Error Rate Check**

Validates the error rate of a service using Datadog APM metrics.

datadog apm error-rate

### Datadog CPU checkDirect link to heading(datadog-cpu-check)

Validates the CPU utilisation of a service using Datadog container metrics. The template queries `container.cpu.usage` filtered by Kubernetes deployment and namespace.

**Required probe variables:**
- `SERVICE_NAME`: Kubernetes deployment name of the target service
- `NAMESPACE`: Kubernetes namespace of the target service

**Required inputs:**
- `CONNECTOR_ID`: Datadog connector identifier

Use cases
- Verify CPU stays within limits during pod CPU hog faults
- Monitor container CPU after resource stress experiments
- Validate autoscaling behavior under load chaos
- Detect CPU saturation before it affects latency

[View details](../../../../../resilience-testing/chaos-testing/probes/probe-template-library/datadog/datadog-cpu-check.md)

### Datadog memory checkDirect link to heading(datadog-memory-check)

Validates the memory utilisation of a service using Datadog container metrics. The template queries `container.memory.usage` filtered by Kubernetes deployment and namespace.

Use cases
- Verify memory stays within limits during memory hog faults
- Monitor container memory after OOM-related chaos
- Validate memory limits during stress experiments
- Detect memory leaks under sustained load

[View details](../../../../../resilience-testing/chaos-testing/probes/probe-template-library/datadog/datadog-memory-check.md)

### Datadog P95 latency checkDirect link to heading(datadog-p95-latency-check)

Validates the 95th percentile latency of a service using Datadog APM metrics \(`latency_p95`\).
- `SERVICE_NAME`: Datadog APM service name
- `ENV`: Datadog APM environment tag \(optional\)

Use cases
- Verify tail latency stays within SLO during network chaos
- Monitor p95 latency after dependency failures
- Validate latency recovery after fault injection
- Detect latency regressions during rollout chaos

[View details](../../../../../resilience-testing/chaos-testing/probes/probe-template-library/datadog/datadog-p95-latency-check.md)

### Datadog P99 latency checkDirect link to heading(datadog-p99-latency-check)

Validates the 99th percentile latency of a service using Datadog APM metrics \(`latency_p99`\).

Use cases
- Verify worst-case latency during high-percentile SLO checks
- Monitor p99 latency after infrastructure faults
- Validate tail latency recovery after chaos injection
- Detect outlier latency spikes during experiments

[View details](../../../../../resilience-testing/chaos-testing/probes/probe-template-library/datadog/datadog-p99-latency-check.md)

### Datadog avg latency checkDirect link to heading(datadog-avg-latency-check)

Validates the average latency of a service using Datadog APM metrics \(`latency_avg`\).

Use cases
- Verify mean latency stays within budget during chaos
- Monitor average response time after fault injection
- Validate latency stability across experiment phases
- Compare baseline and post-chaos average latency

[View details](../../../../../resilience-testing/chaos-testing/probes/probe-template-library/datadog/datadog-avg-latency-check.md)

### Datadog error rate checkDirect link to heading(datadog-error-rate-check)

Validates the error rate of a service using Datadog APM metrics \(`error_rate`\).

Use cases
- Verify error rate stays below threshold during chaos
- Monitor error budget consumption during fault injection
- Validate service recovery after dependency failures
- Detect error spikes during network or pod chaos

[View details](../../../../../resilience-testing/chaos-testing/probes/probe-template-library/datadog/datadog-error-rate-check.md)