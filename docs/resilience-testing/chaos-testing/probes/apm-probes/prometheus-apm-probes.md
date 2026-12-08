---
title: "prometheus-apm-probes"
path: /resilience-testing/chaos-testing/probes/apm-probes/prometheus-apm-probes.md
depth: 4
in_degree: 2
out_degree: 0
images_b64: 0
---
## When to useDirect link to heading(when-to-use)

Use this probe in scenarios such as the following:
- Track response latency or error rates via PromQL while injecting faults \(e.g., verify p99 latency stays below a threshold during pod-delete\)
- Validate custom application metrics exposed to Prometheus as steady-state indicators
- Define metrics-based SLOs declaratively and use them as experiment pass/fail criteria

## Before you beginDirect link to heading(before-you-begin)
- A running Prometheus server
- Access to the Prometheus API endpoint from the Kubernetes execution plane
- Proper configuration of your application to expose metrics to Prometheus

## Steps to configureDirect link to heading(steps-to-configure)

Perform the following steps:
1. Navigate to **Project Settings** > **Chaos Probes** and click **\+ New Probe**
2. Select **APM Probe**, provide a name, and select **Prometheus** under APM Type
3. Under **Variables**, define any reusable values you want to reference in probe properties or run properties. For each variable, specify the type \(`String` or `Number`\), name, value \(fixed or runtime input\), and whether it is required at runtime.
4. Under **Prometheus Connector**, select an existing connector or click **\+ New Connector** to create one. Provide the Prometheus server URL, configure the delegate, verify the connection, and click **Finish**.
5. Under **Probe Properties**, configure:
Field
Description
**Query**
PromQL query to retrieve the desired metrics. All double quotes must be escaped.
Example: `avg_over_time(probe_duration_seconds{job="prometheus-blackbox-exporter"}[60s:1s])*1000`. See [PromQL documentation](https://prometheus.io/docs/prometheus/latest/querying/basics/)
**TLS Config** \(optional\)
TLS certificate validation for the Prometheus server. Go to [Prometheus TLS configuration](https://prometheus.io/docs/prometheus/latest/configuration/configuration/#tls_config)
**CA File** \(optional\)
File path of the CA certificates for server TLS verification
**Cert File** \(optional\)
File path of the client certificates for TLS verification
**Key File** \(optional\)
File path of the client key for TLS verification
**Insecure Skip Verify** \(optional\)
Toggle to skip TLS certificate checks
Under **Prometheus Data Comparison**, provide:
Field
Description
**Type**
Data type for comparison: `Float` or `Int`
**Comparison Criteria**
Comparison operator: `>=`, `<=`, `==`, `!=`, `>`, `<`, `oneOf`, `between`
**Value**
The expected value to compare against the query result
6. Provide the **Run Properties**:
Field
Description
**Timeout**
Maximum time for probe execution \(e.g., `10s`\)
**Interval**
Time between successive executions \(e.g., `2s`\)
**Attempt**
Number of retry attempts \(e.g., `1`\)
**Polling Interval**
Time between retries \(e.g., `30s`\)
**Initial Delay**
Delay before first execution \(e.g., `5s`\)
**Verbosity**
Log detail level
**Stop On Failure** \(optional\)
Stop the experiment if the probe fails
7. Click **Create Probe**

## TroubleshootingDirect link to heading(troubleshooting)

The PromQL query fails when it contains label matchers in double quotes

All double quotes in the **Query** field must be escaped. For example, write `avg_over_time(probe_duration_seconds{job=\"prometheus-blackbox-exporter\"}[60s:1s])*1000` instead of using unescaped quotes around the label value.

The probe cannot verify the TLS certificate of the Prometheus server

Provide the **CA File** path for the certificate authority that signed the server certificate, and the **Cert File** and **Key File** paths if the server requires a client certificate. Enable **Insecure Skip Verify** only when you intend to skip certificate checks.

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Prometheus probe allows you to run Prometheus queries and match the resulting output against specific conditions. The probe runs the query on a Prometheus server and checks whether the output satisfies the specified criteria.