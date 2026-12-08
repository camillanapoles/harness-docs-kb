---
title: "ebpfrn26"
path: /release-notes/runtime-protection-agent/waap-release-notes/2026/agent-release-notes/ebpfrn26.md
depth: 5
in_degree: 2
out_degree: 2
images_b64: 0
---
## 1.34.0 - 18^th^ NovemberDirect link to heading(id-1.34.0-18th-november)

### Resolved IssuesDirect link to heading(resolved-issues)

#### Invalid process exclusion filters are now rejected at startupDirect link to heading(invalid-process-exclusion-filters-are-now-rejected-at-startup)

An invalid `exclude_processes` regular expression previously caused the agent to crash. The agent now validates the filter at configuration parse time and rejects an invalid value with a clear configuration error instead of crashing.

#### perfmap queue size is now validatedDirect link to heading(perfmap-queue-size-is-now-validated)

The `perfmap_queue_size` setting previously accepted values that could cause the agent to crash, including `0` or very large numbers. The agent now rejects `0` and caps the maximum at 1,000,000, preventing crashes caused by misconfiguration.

#### gRPC responses using identity content-encoding are no longer droppedDirect link to heading(grpc-responses-using-identity-content-encoding-are-no-longer-dropped)

Resolved a regression where gRPC responses sent with `identity` content-encoding were silently dropped during capture. The agent now treats `identity` as a pass-through encoding, so these responses are captured correctly.
* * *

## 1.33.1 - 31^st^ OctoberDirect link to heading(id-1.33.1-31st-october)

### Resolved IssuesDirect link to heading(resolved-issues-1)

#### Security and dependency updatesDirect link to heading(security-and-dependency-updates)

This release addresses known vulnerabilities by updating several bundled dependencies, including curl and the Go runtime, and by removing a compromised certificate authority from the agent's trusted certificate store.
* * *

## 1.33.0 - 16^th^ OctoberDirect link to heading(id-1.33.0-16th-october)

### UpdatesDirect link to heading(updates)

#### Updated bundled OpenTelemetry Go libraryDirect link to heading(updated-bundled-opentelemetry-go-library)

Updated the bundled OpenTelemetry Go library to v1.46.0.

#### Server-Sent Events \(SSE\) capture is now enabled by defaultDirect link to heading(server-sent-events-sse-capture-is-now-enabled-by-default)

SSE traffic capture, introduced in a previous release, is now enabled by default. No configuration change is required to start capturing SSE event data.

### Resolved IssuesDirect link to heading(resolved-issues-2)

#### Fixed vulnerabilities in the bundled curlDirect link to heading(fixed-vulnerabilities-in-the-bundled-curl)

Resolved CVE-2026-1824 and CVE-2026-19931 by replacing the distro-installed curl with a statically-linked curl 8.22.0 build.

#### Upgraded crypto dependency to address known vulnerabilitiesDirect link to heading(upgraded-crypto-dependency-to-address-known-vulnerabilities)

Upgraded the bundled crypto dependency to v1.56.0 to address known vulnerabilities.

#### Invalid proc\fs\scan\period\in\sec value no longer crashes the tracerDirect link to heading(invalid-procfsscanperiodinsec-value-no-longer-crashes-the-tracer)

Setting `proc_fs_scan_period_in_sec` to `0` previously caused the tracer to panic and span export to fail. The agent now rejects a value of `0` at configuration parse time, preventing the crash.

#### Agent actions now poll correctly after package installsDirect link to heading(agent-actions-now-poll-correctly-after-package-installs)

Installing the eBPF tracer via the apt or rpm package could leave `TA_DATA_DIR` unset, which caused agent-action polling to fail with a missing service instance ID. Traffic capture itself was unaffected, but remote agent actions did not work. Package installs now set `TA_DATA_DIR` correctly, matching the other install methods \(Helm, Docker, ECS, and the tarball installer\).
* * *

## 1.32.0 - 16^th^ SeptemberDirect link to heading(id-1.32.0-16th-september)

### UpdatesDirect link to heading(updates-1)

#### Capture server certificate metadata as span attributesDirect link to heading(capture-server-certificate-metadata-as-span-attributes)

The agent can now optionally capture server certificate metadata for inspected connections and expose it as span attributes, allowing you to build policies based on the certificates presented on those connections. The capture is opt-in.

#### Profiling data capture in debug actionsDirect link to heading(profiling-data-capture-in-debug-actions)

Debug actions can now collect runtime profiling \(`pprof`\) data, providing richer diagnostics when troubleshooting agent behavior.

#### Refreshed bundled components and dependenciesDirect link to heading(refreshed-bundled-components-and-dependencies)

Updated bundled third-party components, including the `gRPC` library, to current releases.

### Resolved IssuesDirect link to heading(resolved-issues-3)

#### Debug information now uploads to the correct destinationDirect link to heading(debug-information-now-uploads-to-the-correct-destination)

Resolved an issue where the fetch-debug-information action uploaded its diagnostics bundle to the local host instead of the configured platform endpoint, so collected debug data now reaches its intended destination.
* * *

## 1.31.1 - 3^rd^ SeptemberDirect link to heading(id-1.31.1-3rd-september)

### Resolved IssuesDirect link to heading(resolved-issues-4)

#### Security fixesDirect link to heading(security-fixes)

Addressed known security vulnerabilities by updating affected components and dependencies. Upgrading to this release is recommended to keep deployments current with the latest security fixes.
* * *

## 1.31.0 - 14^th^ AugustDirect link to heading(id-1.31.0-14th-august)

### UpdatesDirect link to heading(updates-2)

#### Added Brotli and Zstandard compression supportDirect link to heading(added-brotli-and-zstandard-compression-support)

The eBPF agent now supports traffic encoded with Brotli \(`br`\) and Zstandard \(`zstd`\) content encoding. This enables the agent to correctly decode and process traffic that uses these compression formats.

#### Updated native Go packagesDirect link to heading(updated-native-go-packages)

Updated native Go packages to address known vulnerabilities and improve the overall security posture of the eBPF agent.

#### Updated github.com/klauspost/compressDirect link to heading(updated-github.com-klauspost-compress)

Updated github.com/klauspost/compress to version 1.19.1 to address a known vulnerability.

#### Updated github.com/gopacket/gopacketDirect link to heading(updated-github.com-gopacket-gopacket)

Updated github.com/gopacket/gopacket from version v1.3.1 to a patched version to resolve known vulnerabilities.

### Vulnerability fixesDirect link to heading(vulnerability-fixes)

Vulnerability

Severity

Affected Package

CVE-2026-11850

Medium

`libgssapi-krb5-2`

CVE-2026-40355

High

CVE-2026-40356

CVE-2026-4046

`libc-bin`

CVE-2026-46600 Alias: GO-2026-5942

`golang.org/x/net`

CVE-2026-5435

CVE-2026-54411

`libpam-modules`

CVE-2026-5450

Critical

CVE-2026-56852 Alias: GO-2026-5970

`golang.org/x/text`

### Resolved issuesDirect link to heading(resolved-issues-5)

#### Fixed the Fetch Debug Information agent actionDirect link to heading(fixed-the-fetch-debug-information-agent-action)

The Fetch Debug Information agent action was incorrectly uploading the debug zip to [localhost](http://localhost/) rather than to the actual TPA. This was caused by the wrapper's init config not being overridden correctly, defaulting to [localhost](http://localhost/). This issue has been resolved. The agent now correctly uploads debug information to the configured TPA endpoint.
* * *

## 1.30.0 - 21^st^ JulyDirect link to heading(id-1.30.0-21st-july)

### UpdatesDirect link to heading(updates-3)

#### Configurable DNS policy in HelmDirect link to heading(configurable-dns-policy-in-helm)

You can now set the Kubernetes DNS policy for the eBPF agent through a Helm value, giving you control over how the agent's pods resolve DNS in your cluster.

### Resolved IssuesDirect link to heading(resolved-issues-6)

#### Security updates for bundled system packagesDirect link to heading(security-updates-for-bundled-system-packages)

This release resolves multiple high- and medium-severity vulnerabilities \(CVEs\) in third-party system packages included in the agent image, including curl, ncurses, perl, gzip, and nghttp2, by updating them to their patched versions.
* * *

## 1.29.2 - 11^th^ JuneDirect link to heading(id-1.29.2-11th-june)

### Resolved IssuesDirect link to heading(resolved-issues-7)

#### Resolved process filter for Kubernetes not taking effectDirect link to heading(resolved-process-filter-for-kubernetes-not-taking-effect)

Resolved an issue where the `include_processes` filter was not taking effect for Kubernetes deployments. Process filtering now applies correctly in Kubernetes environments, ensuring traffic capture is restricted to the configured processes as expected.
* * *

## 1.29.1 - 8^th^ JuneDirect link to heading(id-1.29.1-8th-june)

### UpdatesDirect link to heading(updates-4)

#### Added configuration to force use of shared probeDirect link to heading(added-configuration-to-force-use-of-shared-probe)

A new configuration option is available to force the eBPF agent to use a shared probe, addressing scenarios in which DaemonSet pods may take an extended time to terminate during Helm upgrades.

This option is useful in deployments where probe-sharing reduces pod lifecycle delays, particularly when `capture_all_namespaces` is enabled.

#### Process filtering using include\processes is now supported in KubernetesDirect link to heading(process-filtering-using-includeprocesses-is-now-supported-in-kubernetes)

The `include_processes` filter, previously available only for non-Kubernetes deployments, now also works for Kubernetes deployments. This allows you to restrict traffic capture to specific processes in Kubernetes environments, consistent with the behavior already available in VM and bare-metal deployments.

### Resolved IssuesDirect link to heading(resolved-issues-8)

#### Resolved static attach failure when installing via tarballDirect link to heading(resolved-static-attach-failure-when-installing-via-tarball)

Resolved an issue where static attach would fail when the eBPF agent was installed using the tarball-based install script.

The install script was not correctly substituting the `/etc` path for all configuration entries, leaving one path unrewritten. The script has been corrected, and static attachment now works as expected for tarball installations.

#### Resolved UTF-8 errors caused by unknown decompressionDirect link to heading(resolved-utf-8-errors-caused-by-unknown-decompression)

Resolved an issue where unknown or unsupported decompression formats in captured traffic could result in UTF-8 encoding errors. The agent now gracefully handles unrecognized decompression types, preventing malformed data from causing downstream parsing failures.
* * *

## 1.29.0 - 22^nd^ MayDirect link to heading(id-1.29.0-22nd-may)

### UpdatesDirect link to heading(updates-5)

#### Updated container entrypoint scriptDirect link to heading(updated-container-entrypoint-script)

The eBPF agent container entrypoint script has been updated to improve startup behavior and compatibility across supported deployment environments.

### Resolved IssuesDirect link to heading(resolved-issues-9)

#### Resolved memory leak in Kubernetes watchers, causing high CPU usageDirect link to heading(resolved-memory-leak-in-kubernetes-watchers-causing-high-cpu-usage)

Resolved a memory leak in the Kubernetes watcher components that caused unbounded memory growth over time. As memory accumulated, the Go runtime spent increasing CPU time on garbage collection, resulting in high CPU usage even on nodes with minimal traffic.

The leak has been fixed, reducing both memory consumption and CPU overhead for Kubernetes deployments.

#### Resolved eBPF environment being overridden by agent actions configurationDirect link to heading(resolved-ebpf-environment-being-overridden-by-agent-actions-configuration)

Resolved an issue where certain configuration fields, such as the environment name, could be unintentionally overridden when agent actions applied a configuration update via `EBPF_CONFIG_OVERRIDE_BASE64`.

The eBPF agent now correctly excludes protected configuration fields from being overridden by agent actions, ensuring the originally configured environment and other installation-time settings are preserved.
* * *

## 1.28.6 - 25^th^ AprilDirect link to heading(id-1.28.6-25th-april)

### UpdatesDirect link to heading(updates-6)

#### Detection configuration support added to the eBPF agentDirect link to heading(detection-configuration-support-added-to-the-ebpf-agent)

The eBPF agent now includes an updated Go Agent that supports detection configuration. This enables the eBPF agent to apply detection rules configured in the platform, ensuring consistent security evaluation across eBPF-based deployments alongside other agent types.

#### Host network support added to Helm chartsDirect link to heading(host-network-support-added-to-helm-charts)

The eBPF agent Helm charts now support host network mode. This allows the agent to be deployed with`hostNetwork: true`, enabling traffic capture in environments where pods must share the host network namespace.
* * *

## 1.28.2 - 8^th^ AprilDirect link to heading(id-1.28.2-8th-april)

### Resolved IssuesDirect link to heading(resolved-issues-10)

#### Resolved libtraceable metrics exporter connection errorsDirect link to heading(resolved-libtraceable-metrics-exporter-connection-errors)

Resolved an issue where the `libtraceable` metrics exporter would fail with connection refused errors after metrics were enabled by default in 1.28.0. The metrics configuration wiring has been corrected, ensuring that the OTLP gRPC metrics exporter connects successfully and exports metrics as expected.

#### Improved handling of gaps in TLS streamDirect link to heading(improved-handling-of-gaps-in-tls-stream)

Resolved an issue where gaps in a TLS stream could cause incorrect behavior during traffic capture. The eBPF agent now handles TLS stream gaps more gracefully, improving the reliability of data collection for TLS-encrypted traffic.
* * *

## 1.28.1 - 21^st^ MarchDirect link to heading(id-1.28.1-21st-march)

### Resolved IssuesDirect link to heading(resolved-issues-11)

#### Resolved Helm deployment failure when updateStrategy is enabledDirect link to heading(resolved-helm-deployment-failure-when-updatestrategy-is-enabled)

Resolved an issue where deploying the eBPF agent via Helm would fail with a YAML parse error when `deploymentStrategy.updateStrategy.enabled` was set to `true` in `values.yaml`.

The error occurred due to a YAML formatting issue in the DaemonSet template. The template has been corrected, and Helm deployments with `updateStrategy` enabled now complete successfully.
* * *

## 1.28.0 - 10^th^ MarchDirect link to heading(id-1.28.0-10th-march)

### UpdatesDirect link to heading(updates-7)

#### Image ID added to spans for Kubernetes deploymentsDirect link to heading(image-id-added-to-spans-for-kubernetes-deployments)

The eBPF agent now includes the container image ID as an attribute on spans for Kubernetes deployments. This provides additional context for identifying the exact image version running in a pod, which is useful for correlating security events and API activity with specific container images.

#### Server-Sent Events \(SSE\) traffic data collection supportDirect link to heading(server-sent-events-sse-traffic-data-collection-support)

The eBPF agent now supports collecting Server-Sent Events \(SSE\) traffic, capturing SSE event data within spans. This extends observability to APIs that use SSE for streaming responses, enabling analysis of SSE-based traffic alongside standard request-response traffic.

#### libtraceable metrics enabled by defaultDirect link to heading(libtraceable-metrics-enabled-by-default)

`libtraceable` metrics are now enabled by default in the eBPF agent, providing out-of-the-box visibility into agent performance without requiring additional configuration.

### Resolved IssuesDirect link to heading(resolved-issues-12)

#### Resolved incorrect mTLS flag population in TLS 1.2 connectionsDirect link to heading(resolved-incorrect-mtls-flag-population-in-tls-1.2-connections)

Resolved an issue where the mTLS flag was not being correctly populated for TLS 1.2 connections. The flag is now set accurately, ensuring that mutual TLS connections are correctly identified in span data.
* * *

## 1.27.3 - 8^th^ FebruaryDirect link to heading(id-1.27.3-8th-february)

### UpdatesDirect link to heading(updates-8)

#### Downgrade Cilium eBPF Version for GKE Autopilot CompatibilityDirect link to heading(downgrade-cilium-ebpf-version-for-gke-autopilot-compatibility)

Downgraded the bundled Cilium eBPF version to resolve a compatibility issue introduced after the upgrade in **eBPF agent version 1.26**, which affected GKE Autopilot 1.34 and later.
* * *

## 1.27.2 - 8^th^ FebruaryDirect link to heading(id-1.27.2-8th-february)

### UpdatesDirect link to heading(updates-9)

#### Add 6.12.\+ BTF in eBPF Package and ImagesDirect link to heading(add-6.12.-btf-in-ebpf-package-and-images)

Added support for Linux kernel 6.12 and later BTF files in the eBPF package and container images to improve compatibility with newer kernel versions.
* * *

## 1.27.1 - 16^th^ JanuaryDirect link to heading(id-1.27.1-16th-january)

## UpdatesDirect link to heading(updates-10)

#### Add Compression for Span ExportDirect link to heading(add-compression-for-span-export)

Added support for compressing spans during export to reduce network bandwidth usage and improve export efficiency.

#### Switch Sampling Engine Order to Prioritize Protection Span RulesDirect link to heading(switch-sampling-engine-order-to-prioritize-protection-span-rules)

Updated the sampling engine order so that protection span rules are evaluated with higher priority, ensuring more accurate enforcement of protection policies.

#### Set TA\DATA\DIR by Default Across DeploymentsDirect link to heading(set-tadatadir-by-default-across-deployments)

Set `TA_DATA_DIR` by default across all deployment methods, including `rpm`, `deb`, install script, Helm, Terraform, and ECS, to ensure consistent data directory configuration.
* * *

## 1.27.0 - 6^th^ JanuaryDirect link to heading(id-1.27.0-6th-january)

### UpdatesDirect link to heading(updates-11)

#### Token-Based Auth Support for TPA ConnectionDirect link to heading(token-based-auth-support-for-tpa-connection)

Added support for reporting token-based authentication between the eBPF tracer and the platform. When tracer authentication is enabled in TPA, and a valid reporting token is configured in the eBPF settings, spans are successfully exported to the platform.

### Resolved IssuesDirect link to heading(resolved-issues-13)

#### Upgrade crypto and rardecode to Fix VulnerabilitiesDirect link to heading(upgrade-crypto-and-rardecode-to-fix-vulnerabilities)

Upgraded crypto and rardecode dependencies to address known security vulnerabilities.

#### ECS CloudFormation Template FixDirect link to heading(ecs-cloudformation-template-fix)

Resolved issues in the ECS CloudFormation template to improve deployment reliability.

| [Previous Traceable Platform Agent](../../../../../release-notes/runtime-protection-agent/waap-release-notes/2026/agent-release-notes/traceable-platform-agent.md) | [Next Traceable Mirroring Agent](../../../../../release-notes/runtime-protection-agent/waap-release-notes/2026/agent-release-notes/traceable-mirroring-agent.md) |

Last updated 5 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.