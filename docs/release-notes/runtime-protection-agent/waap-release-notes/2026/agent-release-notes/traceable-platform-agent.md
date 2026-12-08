---
title: "traceable-platform-agent"
path: /release-notes/runtime-protection-agent/waap-release-notes/2026/agent-release-notes/traceable-platform-agent.md
depth: 5
in_degree: 2
out_degree: 2
images_b64: 0
---
## Subscribe via RSS(../../../../../release-notes/runtime-protection-agent/waap-release-notes/2026/agent-release-notes/traceable-platform-agent/rss.xml)Direct link to heading(undefined)

## 1.74.0 - 3^rd^ NovemberDirect link to heading(id-1.74.0-3rd-november)

### UpdatesDirect link to heading(updates)

#### Coraza WAF sidecar is omitted when disabledDirect link to heading(coraza-waf-sidecar-is-omitted-when-disabled)

Helm deployments that disable the Coraza WAF sidecar now fully omit it: it's no longer deployed, scraped for metrics, or counted toward autoscaling, and its share of resources is available to the Edge Decision Service sidecar instead.

#### AI Firewall per-request timeouts are now honored by the Edge Decision ServiceDirect link to heading(ai-firewall-per-request-timeouts-are-now-honored-by-the-edge-decision-service)

A per-request or per-response timeout set for the AI Firewall is now passed through to the Edge Decision Service and used as the deadline for its risk assessment, falling back to the configured default when no per-request timeout is set.

#### Server-Sent Events are now captured by defaultDirect link to heading(server-sent-events-are-now-captured-by-default)

Response bodies with a `text/event-stream` content type are now captured by default, without any additional configuration.

#### Redaction and classification now apply to streaming span eventsDirect link to heading(redaction-and-classification-now-apply-to-streaming-span-events)

Data parsing, data classification, redaction, and the metadata and ModSecurity processors now run against streaming \(Server-Sent Events\) span events, not just regular request and response spans, so sensitive values inside a stream are redacted the same way they are for non-streaming traffic.

#### Configurable sampling enforcement locationDirect link to heading(configurable-sampling-enforcement-location)

A new tenant-wide setting controls where sampled-out spans are dropped or stripped: at the originating agent \(the default, matching today's behavior\) or at the platform agent's collector. Switching the setting takes effect on running agents without a restart. It currently applies to the Python agent \(2.4.0 and later\), the eBPF Agent \(1.34.0 and later\), and the Mirroring Agent \(1.13.0 and later\); ext\_cap-based integrations, Kong, and Java agents always enforce at the agent regardless of this setting.

#### External capture can call the Edge Decision Service directlyDirect link to heading(external-capture-can-call-the-edge-decision-service-directly)

For Envoy \(ExtAuthz and ext\_proc\), request-capture blocking, and HAProxy integrations, external capture can now call the Edge Decision Service directly as the first step of the blocking pipeline. This is opt-in and off by default; enable it with the `evaluate_eds_first` setting \(`extCapEvaluateEdsFirst` in Helm\). The Edge Decision Service is called once per request either way, and if it's unreachable the request is not blocked solely because of that.

#### Updated OpenTelemetry Collector and OpenTelemetry Go SDKDirect link to heading(updated-opentelemetry-collector-and-opentelemetry-go-sdk)

The embedded OpenTelemetry Collector has been upgraded to v0.163.0, and the OpenTelemetry Go SDK has been upgraded to v1.47.0.

#### Security updatesDirect link to heading(security-updates)

The container image has been rebuilt to pick up updated Ubuntu base packages, and the bundled yq utility has been upgraded to 4.54.1.

### Resolved IssuesDirect link to heading(resolved-issues)

#### Uncompressed gRPC and HTTP bodies are no longer dropped when encoding is "identity"Direct link to heading(uncompressed-grpc-and-http-bodies-are-no-longer-dropped-when-encoding-is-identity)

When a request or response declared its content or gRPC encoding as `identity`, the valid way of saying "no compression," the agent failed to read the body and logged a decompression error, so the body was missing from the exported span. `identity` is now treated the same as no encoding at all, and the body is captured correctly, while genuinely unsupported encodings still produce an error.
* * *

## 1.73.4 - 23^rd^ OctoberDirect link to heading(id-1.73.4-23rd-october)

### UpdatesDirect link to heading(updates-1)

#### Vulnerability fixes in curl and GoDirect link to heading(vulnerability-fixes-in-curl-and-go)

curl has been upgraded to 8.23.0. Go has also been upgraded to fix CVE-2026-111943, an improper certificate-revocation check in the Go standard library's `crypto/x509` package.

### Resolved IssuesDirect link to heading(resolved-issues-1)

#### Excessive error logging with Envoy ext\proc is now suppressedDirect link to heading(excessive-error-logging-with-envoy-extproc-is-now-suppressed)

When integrated with Envoy's `ext_proc` filter on Envoy 1.37.3 or later, the agent could repeatedly log a non-genuine reverse-proxy error caused by a change in how Envoy reports stream closures. These non-genuine errors are now identified and suppressed, while genuine reverse-proxy errors continue to be logged.
* * *

## 1.73.3 - 14^th^ OctoberDirect link to heading(id-1.73.3-14th-october)

### UpdatesDirect link to heading(updates-2)

#### API parameter metadata now reports character classesDirect link to heading(api-parameter-metadata-now-reports-character-classes)

Metadata inspection for API parameters now includes three additional fields: whether the original value contained lowercase letters, uppercase letters, and digits. This applies to both redacted and flattened parameter values, so the information is available without exposing the original value itself. Detection covers ASCII characters only, and no configuration change is needed to turn it on.

#### Go 1.27 and an updated golang.org/x/netDirect link to heading(go-1.27-and-an-updated-golang.org-x-net)

The agent is now built with Go 1.27, and golang.org/x/net has been updated to v0.61.0, addressing CVE-2026-78663.
* * *

## 1.73.2 — 7^th^ OctoberDirect link to heading(id-1.73.2-7th-october)

### Resolved IssuesDirect link to heading(resolved-issues-2)

#### The agent crashes when an exclude rule is filtered only on service or environmentDirect link to heading(the-agent-crashes-when-an-exclude-rule-is-filtered-only-on-service-or-environment)

Creating an exclude span rule whose filter specified only a service name and/or an environment name, with no URL or path condition, could cause the agent to crash when the rule is applied. These rules are now handled correctly: a rule that matches only on service and/or environment is applied as intended, dropping the matching spans, and the agent keeps running.
* * *

## 1.73.1 - 1^st^ OctoberDirect link to heading(id-1.73.1-1st-october)

### Resolved IssuesDirect link to heading(resolved-issues-3)

#### Spurious reverse-proxy errors flooded the agent logsDirect link to heading(spurious-reverse-proxy-errors-flooded-the-agent-logs)

When the agent processed gRPC traffic through its HTTP reverse proxy, normal client-side stream terminations were being recorded as reverse-proxy read errors. This happened, for example, when the agent runs as an external processor \(ext\_proc\) in front of its listener on port 5442. Under sustained traffic the error log could fill with these benign messages, making real problems harder to spot. The benign stream terminations are no longer logged as errors, and reverse-proxy error logging is now sampled to keep logs readable.
* * *

## 1.73.0 - 30^th^ SeptemberDirect link to heading(id-1.73.0-30th-september)

### UpdatesDirect link to heading(updates-3)

#### Observe-only mode for Google Cloud Terraform deploymentsDirect link to heading(observe-only-mode-for-google-cloud-terraform-deployments)

Terraform deployments on Google Cloud now expose a `blocking_enabled` variable \(default `true`\). Set it to `false` to run the agent in observe-only mode, where traffic is captured and analyzed but never blocked. Observe-only mode requires agent version 1.72 or later.

#### Configurable data and persistence volume sizesDirect link to heading(configurable-data-and-persistence-volume-sizes)

You can now set the size limits of the agent's data-directory and persistence volumes through the Helm values `tpaDataVolumeSizeLimit` and `persistenceVolumeSizeLimit`, and the matching Terraform variables `tpa_data_volume_size_limit` and `persistence_volume_size_limit`. The data-directory volume defaults to 128Mi when unset; the persistence volume has no default limit. Raise these limits for high-throughput deployments to prevent pods from being evicted when the volumes fill.

#### AI Firewall honors a per-request timeoutDirect link to heading(ai-firewall-honors-a-per-request-timeout)

AI Firewall evaluations now honor a per-request and per-response timeout when one is supplied, falling back to the configured default otherwise.

#### Richer diagnostics in the on-demand debug captureDirect link to heading(richer-diagnostics-in-the-on-demand-debug-capture)

The on-demand debug-capture action can now collect runtime profiling data, speeding up support investigations.

#### Updated embedded OpenTelemetry CollectorDirect link to heading(updated-embedded-opentelemetry-collector)

The embedded OpenTelemetry Collector was upgraded to version 0.161.0.

### Resolved IssuesDirect link to heading(resolved-issues-4)

#### OTLP/HTTP exporter appended the traces path twiceDirect link to heading(otlp-http-exporter-appended-the-traces-path-twice)

When an OTLP/HTTP exporter endpoint already included the `/v1/traces` path — optionally with a query string — the agent appended `/v1/traces` a second time, producing an invalid URL. Endpoints that already include the path are now left unchanged.

#### Agent pods could be evicted when the data volume filledDirect link to heading(agent-pods-could-be-evicted-when-the-data-volume-filled)

Under a very high request spike, the agent's data-directory volume could exceed its fixed 128Mi limit, causing Kubernetes to evict the pod and interrupt request capture. The volume size limits are now configurable \(see Updates\) and the unbounded crash-log file is now capped \(see below\), so pods stay healthy under sustained load.

#### Crash-log file could grow without boundDirect link to heading(crash-log-file-could-grow-without-bound)

The crash-log file in the agent's data directory, used to capture error output, had no size cap and could fill the data volume over time. It is now capped at 1MB and rotated. **Behavior change for ECS and Docker deployments:** container images no longer set a default data directory. To use the crash-capture \(watchdog\) feature in ECS or Docker, mount a writable volume for the data directory; without it, the agent runs normally but without crash capture.

#### Sensitive identity settings protected from remote overrideDirect link to heading(sensitive-identity-settings-protected-from-remote-override)

Identity settings such as environment and deployment name can no longer be overridden through remote configuration. Previously such an override could change these values, causing data to be reported under the wrong environment.

#### Security updatesDirect link to heading(security-updates-1)

Updated bundled components - the gRPC library and the `curl` utility in the container image - to address known security vulnerabilities.
* * *

## 1.72.0 - 3^rd^ SeptemberDirect link to heading(id-1.72.0-3rd-september)

### UpdatesDirect link to heading(updates-4)

#### Blocking is enabled by defaultDirect link to heading(blocking-is-enabled-by-default)

Blocking is now enabled by default for all deployments, so inline protection is active out of the box without additional configuration.

#### Routing support for agent actionsDirect link to heading(routing-support-for-agent-actions)

Added support for routing traffic to the agent action configuration service, improving how agent actions are resolved and applied.

#### Improved logging and diagnosticsDirect link to heading(improved-logging-and-diagnostics)

Configuration changes are now logged with rule identifiers and content hashes for easier troubleshooting, reverse-proxy error logs now include the backend, request path, and listener type, and noisy diagnostic logs have been quieted to reduce overall log volume.

#### Refreshed bundled components and dependenciesDirect link to heading(refreshed-bundled-components-and-dependencies)

Updated the bundled telemetry collector, language runtime, and several third-party libraries to their latest supported versions for improved stability, performance, and security.

### Resolved IssuesDirect link to heading(resolved-issues-5)

#### Sensitive data is now redacted before reaching upstream applicationsDirect link to heading(sensitive-data-is-now-redacted-before-reaching-upstream-applications)

Resolved an issue where request fields configured for redaction could reach upstream applications unredacted. Configured sensitive data types are now correctly redacted.

#### More resilient handling of invalid configurationDirect link to heading(more-resilient-handling-of-invalid-configuration)

Hardened the agent against invalid or partial configuration updates. It now retains the last valid configuration and keeps running instead of failing to start, so a single faulty rule no longer prevents processing.

#### More accurate loggingDirect link to heading(more-accurate-logging)

Corrected the log levels of certain noisy error logs and fixed inaccurate logging when a configuration entry was removed.

#### Corrected agent action handlingDirect link to heading(corrected-agent-action-handling)

Resolved an issue that caused agent actions to be handled incorrectly.
* * *

## 1.71.1 - 2^nd^ AugustDirect link to heading(id-1.71.1-2nd-august)

### UpdatesDirect link to heading(updates-5)

#### Updated OpenTelemetry Collector to v0.156.0Direct link to heading(updated-opentelemetry-collector-to-v0.156.0)

The embedded OpenTelemetry Collector has been upgraded from v0.154.0 to v0.156.0. This update brings the latest upstream stability improvements, bug fixes, and dependency updates from the OpenTelemetry Collector project.

#### Added Brotli \(br\) and Zstd content-encoding supportDirect link to heading(added-brotli-br-and-zstd-content-encoding-support)

TPA now supports decompressing traffic encoded with Brotli \(`br`\) and Zstandard \(`zstd`\) content-encoding in external capture. This ensures that spans from services using these compression formats are correctly decoded and processed, preventing silent span drops due to unrecognized encoding values.

#### Added GraphQL query parsing supportDirect link to heading(added-graphql-query-parsing-support)

TPA now parses GraphQL request payloads to extract operation names and query structure. This allows the platform to correctly identify and catalog GraphQL APIs, even when request and response body redaction rules are active, ensuring API names are properly resolved in the API Catalog instead of appearing as generic endpoints.

#### Updated percent-limiting sampling to ensure discovery of low-volume APIsDirect link to heading(updated-percent-limiting-sampling-to-ensure-discovery-of-low-volume-apis)

TPA now sends at least one span per minute for URLs that have not been seen in the last minute when percent-limiting sampling is enabled. This ensures low-volume APIs are consistently discovered and visible in the API Catalog even when sampling is active.

### Resolved IssuesDirect link to heading(resolved-issues-6)

#### Resolved the inaccurate threat parameter location in the request bodyDirect link to heading(resolved-the-inaccurate-threat-parameter-location-in-the-request-body)

Resolved an issue where threat evidence incorrectly reported the entire raw request body as the matched parameter, rather than the specific field within the body, ensuring threat parameters point to the exact location \(for example, `http.request.body.deviceInfo.details.dataDynamic.ipAddress`\) in the evidence.

#### Resolved data race in tracesbufferingprocessor, causing GC panicDirect link to heading(resolved-data-race-in-tracesbufferingprocessor-causing-gc-panic)

Resolved an issue where a data race condition in the traces buffering processor could trigger a fatal garbage collection panic, causing TPA to crash. The race condition has been eliminated, ensuring stable memory management under concurrent workloads.

#### Resolved log rotation max\backups configuration not taking effectDirect link to heading(resolved-log-rotation-maxbackups-configuration-not-taking-effect)

Resolved an issue where the `log_rotation.max_backups` configuration was not being applied, causing TPA log files to accumulate without being purged and eventually filling up disk space. The configuration is now correctly wired into the logger, ensuring old log files are properly rotated and removed according to the specified limit.
* * *

## 1.70.0 - 6^th^ JulyDirect link to heading(id-1.70.0-6th-july)

### UpdatesDirect link to heading(updates-6)

#### Updated OpenTelemetry Collector to v0.154.0Direct link to heading(updated-opentelemetry-collector-to-v0.154.0)

The embedded OpenTelemetry Collector has been upgraded from v0.152.0 to v0.154.0.

This update brings the latest upstream stability improvements, bug fixes, and dependency updates from the OpenTelemetry Collector project.

#### Added unhealthyPodEvictionPolicy support to Helm chartDirect link to heading(added-unhealthypodevictionpolicy-support-to-helm-chart)

The Traceable Platform Agent Helm chart now supports configuring `unhealthyPodEvictionPolicy` in the PodDisruptionBudget \(PDB\) specification.

This allows you to control whether unhealthy pods can be evicted during node maintenance operations. Without this setting, a PDB with unhealthy pods could prevent node patching from proceeding. Setting `unhealthyPodEvictionPolicy` to `AlwaysAllow` ensures node maintenance is not blocked by pods that are already in an unhealthy state.

#### ExtProc: Added support for early connection close on long-running requestsDirect link to heading(extproc-added-support-for-early-connection-close-on-long-running-requests)

The ExtProc integration now supports closing the external processing connection early on long-running requests, allowing traffic to complete without waiting for the full request/response lifecycle.

Envoy-based TPA integrations and agents using ExtProc can now benefit from reduced CPU and port pressure when handling a large number of concurrent long-lived connections.

### Resolved IssuesDirect link to heading(resolved-issues-7)

#### Resolved span drops caused by unsupported content-encoding valuesDirect link to heading(resolved-span-drops-caused-by-unsupported-content-encoding-values)

Resolved an issue where spans were silently dropped when captured traffic contained a content-encoding value that was not recognized by TPA.

TPA now handles unsupported content-encoding values gracefully, ensuring spans are retained and forwarded rather than discarded when decompression is not possible.
* * *

## 1.69.1 - 15^th^ JuneDirect link to heading(id-1.69.1-15th-june)

### Resolved IssuesDirect link to heading(resolved-issues-8)

#### Resolved vulnerabilities in Golang packages and yqDirect link to heading(resolved-vulnerabilities-in-golang-packages-and-yq)

Resolved vulnerabilities in the Golang net, sys, and crypto packages. The packaged version of yq has also been updated to address known vulnerabilities.
* * *

## 1.69.0 - 4^th^ JuneDirect link to heading(id-1.69.0-4th-june)

### UpdatesDirect link to heading(updates-7)

#### Evaluate blocking for kgateway using extProcDirect link to heading(evaluate-blocking-for-kgateway-using-extproc)

kgateway now uses the new blocking evaluation endpoint via extProc, with blocking applied only to the request and sampling covering both the request and response. The agent calls the blocking evaluation API in `ext_cap` to retrieve the blocking decision, span attributes, and header injections. Request headers are injected before the response is returned, and response headers and data are sent to `ext_cap` after the response is processed.

#### Configurable blocking response content-type for ext\capDirect link to heading(configurable-blocking-response-content-type-for-extcap)

The content-type returned in blocking responses from `ext_cap` is now configurable. This allows you to align blocking response formatting with the expectations of the client or downstream system, rather than relying on a fixed content-type.

#### TPA token now stored securely in Windows Credential ManagerDirect link to heading(tpa-token-now-stored-securely-in-windows-credential-manager)

In Windows deployments, the TPA token is now stored in the Windows Credential Manager instead of an unencrypted environment variable.

This addresses a security concern where the agent token, used as the sole authorization check for connecting to customer environments, was previously exposed in plain text.

#### eBPF and mirroring support removed from TPADirect link to heading(ebpf-and-mirroring-support-removed-from-tpa)

eBPF and traffic mirroring capabilities have been removed from TPA and are now available as dedicated standalone agents. Users relying on these capabilities should migrate to the Traceable eBPF Agent or the Traceable Mirroring Agent, respectively.

#### Upgraded OpenTelemetry Collector to v0.152.0Direct link to heading(upgraded-opentelemetry-collector-to-v0.152.0)

TPA now uses OpenTelemetry Collector version 0.152.0, which includes stability improvements and bug and vulnerability fixes.

### Resolved IssuesDirect link to heading(resolved-issues-9)

#### Resolved apache-thrift and Prometheus vulnerabilitiesDirect link to heading(resolved-apache-thrift-and-prometheus-vulnerabilities)

Updated Apache Thrift and Prometheus dependencies to address three HIGH severity vulnerabilities: CVE-2026-41602 in Apache Thrift, and CVE-2026-42151 and CVE-2026-42154 in Prometheus.

#### Resolved Helm regcred secret name failure for registries with portsDirect link to heading(resolved-helm-regcred-secret-name-failure-for-registries-with-ports)

Resolved an issue where `helm install` or `helm upgrade` would fail when a private registry URL included a port number \(for example, `nexus.test.com:5000`\).

The colon in the registry URL caused the generated Kubernetes secret name to be invalid under RFC 1123. The Helm chart now sanitizes the registry name by replacing colons with hyphens, producing a compliant secret name such as `nexus.test.com-5000-regcred`.
* * *

## 1.68.0 - 28^th^ AprilDirect link to heading(id-1.68.0-28th-april)

### UpdatesDirect link to heading(updates-8)

#### Evaluate blocking support added for Azure APIMDirect link to heading(evaluate-blocking-support-added-for-azure-apim)

Azure APIM now uses the new blocking evaluation endpoint, enabling TPA to make blocking decisions for API traffic passing through Azure APIM.

The agent calls the blocking evaluation API in `ext_cap` to retrieve the blocking decision, associated span attributes, and header injections. Request and response headers are injected as appropriate, and both request and response data are sent together to `ext_cap` after the response is processed.

#### Added injection support for NGINX Gateway FabricDirect link to heading(added-injection-support-for-nginx-gateway-fabric)

TPA now supports sidecar injection for NGINX Gateway Fabric deployments.

This allows traffic passing through NGINX Gateway Fabric to be instrumented and observed by Traceable, extending coverage to Kubernetes environments that use NGINX Gateway Fabric as the ingress controller.

#### Upgraded OpenTelemetry Collector to v0.150.0Direct link to heading(upgraded-opentelemetry-collector-to-v0.150.0)

TPA now uses OpenTelemetry Collector version 0.150.0, which includes stability improvements and bug and vulnerability fixes.
* * *

## 1.67.1 - 15^th^ AprilDirect link to heading(id-1.67.1-15th-april)

### UpdatesDirect link to heading(updates-9)

#### The detection service in TPA now runs before samplingDirect link to heading(the-detection-service-in-tpa-now-runs-before-sampling)

TPA now includes a detection service that evaluates traffic for security events before the sampling phase.

Previously, sampling could occur before detection, risking the exclusion of security-relevant spans from analysis. With this change, detection runs first, ensuring that spans matching detection rules are evaluated regardless of sampling decisions.

#### Detection configuration support added for ext\capDirect link to heading(detection-configuration-support-added-for-extcap)

Detection configurations are now wired into ext\_cap integrations, bringing detection rule support to ext\_cap deployments.

This allows ext\_cap agents to apply the same detection rules configured in the platform, ensuring consistent security evaluation across TPA and ext\_cap-based integrations.
* * *

## 1.67.0 - 6^th^ AprilDirect link to heading(id-1.67.0-6th-april)

### UpdatesDirect link to heading(updates-10)

#### Enhanced percentage-based sampling support for AppSec data collectionDirect link to heading(enhanced-percentage-based-sampling-support-for-appsec-data-collection)

Percentage-based probabilistic sampling is now supported across TPA, libtraceable, and ext\_cap integrations, with improved behavior when used with rate-limited sampling.

If both percentage-based and rate limit sampling rules are configured, the configured percentage of traffic is allowed until the rate limit is reached. This enables better control over data volume while maintaining predictable limits.

You can define sampling rules based on percentage and apply them using filters such as service, environment, and URL. The sampling rule is applied per URL for the matched conditions, ensuring that each URL follows the configured sampling behavior.

For example, for a given service and environment, a 10% sampling rule is applied independently per URL for the matching traffic.

At least one span per URL per minute is preserved to maintain visibility even at low sampling percentages.

#### Set Helm value setAppProtocolForService to false by defaultDirect link to heading(set-helm-value-setappprotocolforservice-to-false-by-default)

The Helm chart now sets `setAppProtocolForService` to false by default.

This provides better control over whether `appProtocol` is set on the Kubernetes Service and helps improve compatibility across different deployment environments and gateway configurations.

### Resolved IssuesDirect link to heading(resolved-issues-10)

#### Resolved collector crash due to missing port in endpointDirect link to heading(resolved-collector-crash-due-to-missing-port-in-endpoint)

Resolved an issue where the collector could crash when the endpoint configuration did not include a port.

#### Resolved header case sensitivity issue in ext\cap endpointsDirect link to heading(resolved-header-case-sensitivity-issue-in-extcap-endpoints)

Resolved an issue where request or response bodies could fail to parse if the `Content-Type` header was not in lowercase. Header handling is now case-insensitive as expected.

#### Resolved missing Apigee and HSL ports exposure in Kubernetes serviceDirect link to heading(resolved-missing-apigee-and-hsl-ports-exposure-in-kubernetes-service)

Resolved an issue where Apigee and HSL ports were not exposed on the agent Kubernetes service even when enabled.

When `apigeeServer.enabled` or `hslServer.enabled` is set to true, the corresponding ports are now correctly exposed, allowing integrations to connect as expected.
* * *

## 1.66.0 - 3^rd^ MarchDirect link to heading(id-1.66.0-3rd-march)

Traceable Platform Agent 1.66.0 provides the following:

## Traceable Platform Agent Version 1.66.0Direct link to heading(traceable-platform-agent-version-1.66.0)

### UpdatesDirect link to heading(updates-11)

#### Added Kubernetes Service appProtocol for kgateway compatibilityDirect link to heading(added-kubernetes-service-appprotocol-for-kgateway-compatibility)

The TPA Helm chart now sets appProtocol: kubernetes.io/h2c on the Kubernetes Service port to ensure compatibility with kgateway.

This allows kgateway to correctly detect and route HTTP/2 traffic to the TPA service, thereby avoiding protocol-mismatch issues. Existing Kubernetes deployments that do not use kgateway are not impacted.

#### Migrated OpenTelemetry Collector health check to v2Direct link to heading(migrated-opentelemetry-collector-health-check-to-v2)

The TPA health check extension has been migrated from the deprecated OpenTelemetry Collector v1 implementation to the supported v2 extension.

This removes deprecation warnings related to unmaintained components while keeping the health check behavior unchanged. No configuration changes are required.

#### Added support for Argon2Id and Scrypt hashing for data obfuscationDirect link to heading(added-support-for-argon2id-and-scrypt-hashing-for-data-obfuscation)

TPA now supports additional hashing algorithms, including Argon2Id and Scrypt, for obfuscating sensitive data.

This allows you to align obfuscation strategies with your organization's security and compliance requirements while continuing to protect sensitive data.

#### Added probabilistic sampling for AppSec data collectionDirect link to heading(added-probabilistic-sampling-for-appsec-data-collection)

TPA now supports percentage-based probabilistic sampling for traces collected via libtraceable.

This allows you to control the volume of spans sent to the platform using configurable sampling percentages, while still retaining a representative dataset for analysis.

#### Upgraded OpenTelemetry Collector to v0.145.0Direct link to heading(upgraded-opentelemetry-collector-to-v0.145.0)

TPA now uses OpenTelemetry Collector version 0.145.0, which includes stability improvements and bug and vulnerability fixes.

#### Added Terraform support for ECS deploymentsDirect link to heading(added-terraform-support-for-ecs-deployments)

You can now deploy TPA on Amazon ECS using Terraform, in addition to the existing CloudFormation option.

This enables infrastructure-as-code workflows and allows consistent deployment across Fargate and EC2 environments using existing AWS configurations.

### Resolved IssuesDirect link to heading(resolved-issues-11)

#### Resolved data directory ownership and service startup issuesDirect link to heading(resolved-data-directory-ownership-and-service-startup-issues)

Resolved issues where incorrect file ownership and service behavior during installation or upgrade could cause TPA to fail to start, especially when using custom data directories or non-root user and group configurations.

TPA now correctly preserves ownership and ensures a reliable startup across supported environments.

#### Upgraded yq to v4.52.4Direct link to heading(upgraded-yq-to-v4.52.4)

Resolved issues related to older yq versions by upgrading to v4.52.4, addressing known bugs and security vulnerabilities.
* * *

## 1.65.2 - 27^th^ FebruaryDirect link to heading(id-1.65.2-27th-february)

Traceable Platform Agent 1.65.2 provides the following:

### Resolved IssuesDirect link to heading(resolved-issues-12)

#### Resolved Service Startup Failures Related to TADATADIR PermissionsDirect link to heading(resolved-service-startup-failures-related-to-tadatadir-permissions)

Resolved an issue where the Traceable Platform Agent service could fail to start after an upgrade when custom data directories or non-root user and group settings were used. This occurred because file ownership could be incorrectly set to root during installation.

TPA now stops the service during package download and installation when required and correctly preserves ownership for configured user and group settings. As a result, the agent starts reliably after upgrades across supported Debian and RPM environments, including air-gapped deployments.
* * *

## 1.65.1 - 20^th^ FebruaryDirect link to heading(id-1.65.1-20th-february)

Traceable Platform Agent 1.65.1 provides the following:

### Resolved IssuesDirect link to heading(resolved-issues-13)

#### Blocked Spans for Excluded APIs Are Now RetainedDirect link to heading(blocked-spans-for-excluded-apis-are-now-retained)

Resolved an issue where blocked requests that matched API exclusion rules could be dropped by the TPA span remover and not appear in the platform.

TPA now ensures that spans marked as blocked are always retained and sent to the platform, even if they match an exclusion rule. This allows blocked requests, such as excluded OPTIONS calls, to appear correctly in Security Events, Analytics, and span search results while preserving the intended exclusion behavior for non blocked traffic.
* * *

## 1.65.0 - 1^st^ FebruaryDirect link to heading(id-1.65.0-1st-february)

Traceable Platform Agent 1.65.0 provides the following:

### UpdatesDirect link to heading(updates-12)

#### Upgraded yq to v4.50.1Direct link to heading(upgraded-yq-to-v4.50.1)

The bundled version of yq has been upgraded to v4.50.1 to address bugs and security vulnerabilities.

#### Upgraded OpenTelemetry Collector to v0.143.0Direct link to heading(upgraded-opentelemetry-collector-to-v0.143.0)

TPA now uses OpenTelemetry Collector version 0.143.0, which includes bug fixes and security improvements.

#### Added event index to SSE attributesDirect link to heading(added-event-index-to-sse-attributes)

Server Sent Events processing now includes an event index attribute, improving event traceability and downstream analysis.

#### Added TA\DEPLOYMENT\NAME environment variableDirect link to heading(added-tadeploymentname-environment-variable)

A new environment variable, `TA_DEPLOYMENT_NAME`, can now be used to configure the deployment name associated with a TPA instance. This value is used along with the host name for identification.

#### Updated haproxy-init container base image to UbuntuDirect link to heading(updated-haproxy-init-container-base-image-to-ubuntu)

The haproxy-init container now uses an Ubuntu base image instead of Alpine to address outstanding vulnerabilities in the Alpine base image.

#### Added configurable log sampling for collector logsDirect link to heading(added-configurable-log-sampling-for-collector-logs)

A new log sampling configuration is available to reduce repetitive collector log entries while preserving useful diagnostic information. This helps lower log volume, reduce storage usage, and make important messages easier to identify during troubleshooting.

VM deployments using `config.yaml`

Kubernetes deployments using `values.yaml`

Within each `window_ms` interval, the first `threshold_min` occurrences of a repeated log line are always logged. After that, only one out of every `threshold_max` occurrences is logged. This significantly reduces high frequency noisy logs while retaining enough signal for debugging.
* * *

### Resolved IssuesDirect link to heading(resolved-issues-14)

#### Resolved issue where SSE parser added extra newline charactersDirect link to heading(resolved-issue-where-sse-parser-added-extra-newline-characters)

Resolved an issue where the SSE data parser added an extra newline when handling unparsed events.

#### Resolved TPA crash during debug information uploadDirect link to heading(resolved-tpa-crash-during-debug-information-upload)

Resolved an issue where TPA could crash while sending debug information to the platform. TPA now safely handles empty HTTP responses during debug uploads.

#### Resolved issue where sensitive private key material could appear in logsDirect link to heading(resolved-issue-where-sensitive-private-key-material-could-appear-in-logs)

Resolved an issue where private key data could be written to logs under certain conditions.

#### Resolved JSON parser issueDirect link to heading(resolved-json-parser-issue)

Resolved an issue in the JSON parser that could lead to incorrect parsing behavior in specific scenarios.
* * *

## 1.64.2 - 25^th^ JanuaryDirect link to heading(id-1.64.2-25th-january)

### UpdatesDirect link to heading(updates-13)

#### Safeguard Azure APIM policy against misconfigurationDirect link to heading(safeguard-azure-apim-policy-against-misconfiguration)

Improved safeguards have been added to the Azure APIM policy used for data collection. These checks help prevent traffic disruption caused by policy misconfiguration and add resiliency when unexpected responses are received from the TPA endpoint.
* * *

## 1.64.1 - 21^st^ JanuaryDirect link to heading(id-1.64.1-21st-january)

### UpdatesDirect link to heading(updates-14)

#### TA\DATA\DIR is now set by default in all deploymentsDirect link to heading(tadatadir-is-now-set-by-default-in-all-deployments)

TPA now sets `TA_DATA_DIR` by default across all supported deployment methods, including Helm, Terraform, RPM, DEB, Windows, and installer-based deployments.
* * *

#### IP resolution strategy configuration support for blockingDirect link to heading(ip-resolution-strategy-configuration-support-for-blocking)

TPA now supports IP resolution strategy configuration for blocking evaluation.

Default rules are provided to align with existing behavior. Users can modify, enable, disable, or delete these rules using the UI. Rule evaluation supports service-environment matching, and all matching rules are applied to a given service and environment.
* * *

#### Upgrade to opentelemetry-go 1.39Direct link to heading(upgrade-to-opentelemetry-go-1.39)

Upgraded opentelemetry-go dependency to version 1.39.
* * *

#### Support wildcard content type capture in ext\capDirect link to heading(support-wildcard-content-type-capture-in-extcap)

Added support for wildcard content type capture in `ext_cap`.

Users can configure `allowed_content_types` to capture request and response bodies even when the content type is missing or not explicitly listed.
* * *

## 1.64.0 - 6^th^ JanuaryDirect link to heading(id-1.64.0-6th-january)

### UpdatesDirect link to heading(updates-15)

#### Mirroring agent upgraded to version 1.7.2Direct link to heading(mirroring-agent-upgraded-to-version-1.7.2)

The Mirroring Agent has been upgraded to version 1.7.2.

#### Log exporting enabled by defaultDirect link to heading(log-exporting-enabled-by-default)

Log exporting to the platform is now enabled by default.

#### libtraceable gRPC version upgradedDirect link to heading(libtraceable-grpc-version-upgraded)

The gRPC version used by libtraceable has been upgraded.

### Resolved IssuesDirect link to heading(resolved-issues-15)

#### JSON parser fixDirect link to heading(json-parser-fix)

Resolved an issue in the JSON parser.

| [Previous Agent Release Notes](../../../../../release-notes/runtime-protection-agent/waap-release-notes/2026/agent-release-notes.md) | [Next eBPF](../../../../../release-notes/runtime-protection-agent/waap-release-notes/2026/agent-release-notes/ebpfrn26.md) |

Last updated 5 days ago

Was this helpful?
```
collector:
 log_sampling:
  enabled: true
  window_ms: 60000
  threshold_min: 2
  threshold_max: 10
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.