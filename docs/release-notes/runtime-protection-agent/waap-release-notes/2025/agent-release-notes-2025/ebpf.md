---
title: "ebpf"
path: /release-notes/runtime-protection-agent/waap-release-notes/2025/agent-release-notes-2025/ebpf.md
depth: 5
in_degree: 2
out_degree: 2
images_b64: 0
---
## 1.26.0 — 17^th^ NovemberDirect link to heading(id-1.26.0-17th-november)

Traceable’s eBPF agent’s 1.26.0 release provides the following:

### UpdatesDirect link to heading(updates)

#### Add Support for Remote Config ReloadsDirect link to heading(add-support-for-remote-config-reloads)

Added support for remotely triggering configuration reloads, restarts, and fetching debug-related information from the tracer.

#### Add Support for Streaming Logs to PlatformDirect link to heading(add-support-for-streaming-logs-to-platform)

Introduced support for streaming eBPF and libtraceable logs to the platform. Log streaming follows the telemetry log level defined in the configuration. It can be enabled through the following settings:

```
logging:
  telemetry:
    enabled: true
    level: LOG_LEVEL_INFO
```
Supported log levels:
- `TRACE`
- `DEBUG`
- `INFO`
- `WARN`
- `ERROR`
- `CRITICAL`

#### Support for SSL Keylog Based CaptureDirect link to heading(support-for-ssl-keylog-based-capture)

Added support for SSL keylog based capture across all available OpenSSL versions. A configuration option is available to prefer keylog capture over `SSL_read` and `SSL_write` probes.
* * *

## 1.25.5 — 11^th^ NovemberDirect link to heading(id-1.25.5-11th-november)

Traceable’s eBPF agent’s 1.25.5 release provides the following:

### UpdatesDirect link to heading(updates-1)

#### Enable FIPS Compliance by DefaultDirect link to heading(enable-fips-compliance-by-default)

Enable FIPS compliance by default in the ebpf-tracer Docker container. This includes upgrading to Go 1.25 and setting GODEBUG=fips140=on in the Dockerfile.

### Resolved IssuesDirect link to heading(resolved-issues)

#### Fix Custom SSL Address Probe for Mounted procfsDirect link to heading(fix-custom-ssl-address-probe-for-mounted-procfs)

Resolved an issue where the custom SSL address probe did not work correctly when procfs was mounted. This affected SSL address detection for certain workloads.

#### Fix Pod Object MarshalingDirect link to heading(fix-pod-object-marshaling)

Resolved an issue where pod logging included container IDs as JSON keys, resulting in very high cardinality and performance degradation in log indexing systems. Pod logs now use a stable structure with container details nested under a single container object.

#### Fix for ECS Service Name FetchingDirect link to heading(fix-for-ecs-service-name-fetching)

Resolved an issue where ECS service name fetching caused initialization errors due to duplicate service keys during tracer creation.
* * *

## 1.25.4 — 21^st^ OctoberDirect link to heading(id-1.25.4-21st-october)

Traceable’s eBPF agent’s 1.25.4 release provides the following:

### UpdatesDirect link to heading(updates-2)

#### CVE FixesDirect link to heading(cve-fixes)

Addressed security vulnerabilities CVE-2023-44487 and CVE-2025-58058 to enhance overall system security and stability.

### Resolved IssuesDirect link to heading(resolved-issues-1)

#### Helm/Terraform Fix for OpenShiftDirect link to heading(helm-terraform-fix-for-openshift)

Resolved an issue where deploying eBPF through Helm or Terraform on OpenShift environments failed due to an unpopulated `hostPID` variable. The fix ensures that this variable is properly populated based on the configuration, allowing for a successful deployment.
* * *

## 1.25.3 — 9^th^ OctoberDirect link to heading(id-1.25.3-9th-october)

eBPF’s 1.25.3 release provides the following:

### Resolved issueDirect link to heading(resolved-issue)

#### eBPF Crash Fix Due to Bad AttributesDirect link to heading(ebpf-crash-fix-due-to-bad-attributes)

Fixed a crash that occurred when the eBPF tracer encountered invalid or malformed attributes during processing.
* * *

## 1.25.2 — 1^st^ SeptemberDirect link to heading(id-1.25.2-1st-september)

eBPF’s 1.25.2 release provides the following:

### UpdatesDirect link to heading(updates-3)

#### Service Naming Based on AWS TagsDirect link to heading(service-naming-based-on-aws-tags)

eBPF can now be configured to derive service names from AWS tags. Previously, only Kubernetes labels or ECS were supported. With this release, environment variables and AWS tags are also supported. Only one service naming method can be configured at a time.

#### Generic Environment Variable Support for ConfigurationDirect link to heading(generic-environment-variable-support-for-configuration)

Introduced support for setting eBPF configuration values through generic environment variables. This follows a consistent naming pattern beginning with `EBPF_OVERRIDE_CONFIG__`. Subconfigurations are added in uppercase and separated by double underscores \(`__`\). This enables flexible overrides without editing configuration files.

#### Tarball Packaging for eBPF TracerDirect link to heading(tarball-packaging-for-ebpf-tracer)

eBPF tracer is now available as a tarball package in addition to deb and rpm. This provides compatibility across systems where apt, rpm, or yum may face installation issues. Installation and management are handled via the included `install.sh` script, with support for configuration overrides, CPU and memory limits, and proxy settings.

#### Helm and Terraform for eBPFDirect link to heading(helm-and-terraform-for-ebpf)

Starting with this release, separate Helm charts and Terraform modules are published for eBPF, simplifying Kubernetes deployments.

#### Streaming Data Capture Support for SSE MessagesDirect link to heading(streaming-data-capture-support-for-sse-messages)

Added support for capturing Server-Sent Events \(SSE\) with `text/event-stream` content type. This feature improves GenAI security monitoring by handling large response bodies while maintaining traceability. Payload size caps and allowed content types can be tuned for deployment needs.

#### Separate ECS Templates for eBPFDirect link to heading(separate-ecs-templates-for-ebpf)

Separate ECS templates are now available for eBPF deployments.

#### Separate PCF Tiles for eBPFDirect link to heading(separate-pcf-tiles-for-ebpf)

Separate PCF \(Pivotal Cloud Foundry\) tiles are now available for eBPF deployments.

#### Support for GKE AutopilotDirect link to heading(support-for-gke-autopilot)

Added support for deploying eBPF on GKE Autopilot clusters.

### Resolved IssuesDirect link to heading(resolved-issues-2)

#### HTTP/2 FixesDirect link to heading(http-2-fixes)

Fixed issues related to HTTP/2 handling in the eBPF tracer.
* * *

## 1.24.1 — 7^th^ AugustDirect link to heading(id-1.24.1-7th-august)

#### Send span metadata and resource attributes for filter evaluationDirect link to heading(send-span-metadata-and-resource-attributes-for-filter-evaluation)

Added support for including span metadata and additional resource attributes in filter evaluations. This enables more precise sampling and filtering configurations.
* * *

## 1.24.0 — 19^th^ JuneDirect link to heading(id-1.24.0-19th-june)

eBPF’s 1.24.0 release provides the following updates:

### UpdatesDirect link to heading(updates-4)

#### Support for Sampling Using spanFiltersDirect link to heading(support-for-sampling-using-spanfilters)

Added support for controlling sampling behavior through `spanFilters`, allowing more granular filtering at the source of trace data.
* * *

## 1.23.0 — 19^th^ MayDirect link to heading(id-1.23.0-19th-may)

eBPF’s 1.23.0 release provides the following updates:

### UpdatesDirect link to heading(updates-5)

#### Support for OpenSSL 3.3\+Direct link to heading(support-for-openssl-3.3)

Added compatibility for OpenSSL version 3.3 and above, ensuring continued TLS key capture capabilities with the latest OpenSSL releases.

### Resolved IssuesDirect link to heading(resolved-issues-3)

#### Stat Count MismatchDirect link to heading(stat-count-mismatch)

Resolved an issue where statistical counters could show mismatched values under certain conditions.
* * *

## 1.22.0 — 30^th^ AprilDirect link to heading(id-1.22.0-30th-april)

eBPF’s 1.22.0 release provides the following updates:

### Resolved issueDirect link to heading(resolved-issue-1)

#### Security fix for eBPF vulnerabilitiesDirect link to heading(security-fix-for-ebpf-vulnerabilities)

Addressed eBPF-related vulnerabilities to improve the agent's overall security and stability.
* * *

## 1.21.0 — 31^st^ JanuaryDirect link to heading(id-1.21.0-31st-january)

eBPF’s 1.21.0 release provides the following updates

### UpdateDirect link to heading(update)
- **Optimized TLS Probing for Reduced CPU Usage**
The eBPF tracer now includes an option to optimize CPU usage for OpenSSL/BoringSSL-based processes. Instead of placing uprobes on the frequently called `SSL_read` and `SSL_write` functions, which can lead to high CPU overhead for some processes like Ruby, the tracer can now place probes on the TLS handshake function. This ensures uprobes are executed only once per new TLS connection, significantly reducing performance impact for applications with frequent SSL function calls.
**Example Configuration:**
- **Uprobes per monitored Process**
Introduced support for attaching uprobes on a per-process basis, offering lesser overhead to unmonitored process using shared libraries.

| [Previous Agent Release Notes 2025](../../../../../release-notes/runtime-protection-agent/waap-release-notes/2025/agent-release-notes-2025.md) | [Next Apigee](../../../../../release-notes/runtime-protection-agent/waap-release-notes/2025/agent-release-notes-2025/apigee.md) |

Last updated 5 days ago

Was this helpful?
```
ssl_keylog_include_rules:
  - exec_name: ruby
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.