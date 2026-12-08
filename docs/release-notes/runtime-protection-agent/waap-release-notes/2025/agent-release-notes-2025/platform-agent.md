---
title: "platform-agent"
path: /release-notes/runtime-protection-agent/waap-release-notes/2025/agent-release-notes-2025/platform-agent.md
depth: 5
in_degree: 3
out_degree: 4
images_b64: 0
---
## 1.63.1 — 15^th^ DecemberDirect link to heading(id-1.63.1-15th-december)

### UpdatesDirect link to heading(updates)

#### Pod Security Policies removed from TerraformDirect link to heading(pod-security-policies-removed-from-terraform)

Terraform removed support for Pod Security Policies in the latest Kubernetes provider version. To prevent deployment failures, Pod Security Policies have been removed from the TPA Terraform modules.

Users should now apply Kubernetes Pod Security Admission labels directly on the namespace according to their deployment:
- TPA without injector
`kubectl label ns traceableai pod-security.kubernetes.io/enforce=restricted`
- TPA with injector
`kubectl label ns traceableai pod-security.kubernetes.io/enforce=baseline`
- TPA with eBPF
`kubectl label ns traceableai pod-security.kubernetes.io/enforce=privileged`

This change aligns Terraform behavior with upstream Kubernetes deprecations.
* * *

#### Config option added for setting exporter queue\size when persistence queue is enabledDirect link to heading(config-option-added-for-setting-exporter-queuesize-when-persistence-queue-is-enabled)

A new Helm and Terraform configuration is now available to set the `queue_size` for the OTLP exporter’s sending queue when persistence queue is enabled. This allows users to tune the queue size without modifying ConfigMaps directly.

**Helm example:**

**Terraform example:**

The value is now correctly applied to the generated configuration.
* * *

#### New feature to extract IP from configurable locations for blocking evaluationDirect link to heading(new-feature-to-extract-ip-from-configurable-locations-for-blocking-evaluation)

A new capability enables the TPA to extract the client IP from configurable locations during blocking evaluation.

Users can now define rules in the configuration service to specify:
- Whether to evaluate all extracted IPs
- A custom header to extract the IP from
- Preferred order of extraction sources
- Keyword, index, regex, or delimiter-based extraction strategies

This gives users more control over how client IPs are resolved before policy evaluation.
* * *

#### Upgraded libtraceable to use gRPC version 1.74.0Direct link to heading(upgraded-libtraceable-to-use-grpc-version-1.74.0)

The gRPC version used by libtraceable has been upgraded to 1.74.0. This brings compatibility improvements and aligns with the latest upstream updates.
* * *

## 1.63.0 — 1^st^ DecemberDirect link to heading(id-1.63.0-1st-december)

Traceable’s Platform agent 1.63.0 provides the following:

### UpdatesDirect link to heading(updates-1)

#### Support for exporting libtraceable logs to the platformDirect link to heading(support-for-exporting-libtraceable-logs-to-the-platform)

TPA can now export libtraceable logs directly to the platform. This enhances visibility, enabling teams to access runtime logs alongside traces and spans.

#### Removal of logs as spansDirect link to heading(removal-of-logs-as-spans)

Log messages are no longer converted into spans. These are now sent through the logs stream, which provides cleaner data and reduces noise in the trace pipeline.

#### Updated yq to v4.49.2Direct link to heading(updated-yq-to-v4.49.2)

The bundled yq version has been updated to v4.49.2. This update brings the latest bug fixes and vulnerability patches.

#### Upgraded Go crypto module to v0.45.0Direct link to heading(upgraded-go-crypto-module-to-v0.45.0)

The Go crypto module has been upgraded to v0.45.0 to address the `GHSA-j5w8-q4qc-rx2x` vulnerability.

#### Terraform support for GCP Load Balancer with backend TLS re-encryptionDirect link to heading(terraform-support-for-gcp-load-balancer-with-backend-tls-re-encryption)

The Terraform module now supports configuring a Google Cloud Load Balancer to re-encrypt traffic between the load balancer and the TPA backend instances. This allows teams to run TLS from the load balancer to TPA, enabling secure end-to-end deployments even when the backend instances are managed by an autoscaling group.

#### Ability to customize Kubernetes ingress rules and TLS setupDirect link to heading(ability-to-customize-kubernetes-ingress-rules-and-tls-setup)

You can now configure your own ingress rules and TLS settings in the Helm and Terraform charts. This allows full control over routing and certificate configuration around the TPA service. The previous ingress behavior is retained when using the legacy setting.

#### Empty span attribute values are not obfuscatedDirect link to heading(empty-span-attribute-values-are-not-obfuscated)

Span attributes that are empty strings or contain the literal string value "null" are no longer obfuscated or redacted.
* * *

## 1.62.1 — 11^th^ NovDirect link to heading(id-1.62.1-11th-nov)

Traceable’s Platform agent 1.62.1 provides the following:

### UpdatesDirect link to heading(updates-2)

#### Enable FIPS Compliance by Default in the TPA Docker ContainerDirect link to heading(enable-fips-compliance-by-default-in-the-tpa-docker-container)

FIPS compliance is now enabled by default for the TPA Docker image. The container has been updated to use Go 1.25 and sets `GODEBUG=fips140=on` in the Dockerfile to meet FIPS requirements.
* * *

## 1.62.0 — 30^th^ OctoberDirect link to heading(id-1.62.0-30th-october)

Traceable’s Platform agent 1.62.0 provides the following:

### UpdatesDirect link to heading(updates-3)

#### Use KeyValue Parser as DefaultDirect link to heading(use-keyvalue-parser-as-default)

TPA now uses the KeyValue parser as the default mode for data parsing.

#### OpenTelemetry Collector UpgradeDirect link to heading(opentelemetry-collector-upgrade)

Upgraded the OpenTelemetry Collector to version `v0.136.0`.

#### Optimized libtraceable Instance HandlingDirect link to heading(optimized-libtraceable-instance-handling)

Improved performance by using a single `libtraceable` instance for multi-tenant, multi-environment, or multi-service setups. This ensures a single gRPC client pool is used instead of multiple pools.

#### install.sh: Directory Ownership FixDirect link to heading(install.sh-directory-ownership-fix)

When installing using the `install.sh` script with `--otlp-file-storage-dir` and specifying `--user` and/or `--group`, TPA now assigns the specified user and group as the directory owner if the directory is created during installation.

Example command:

If the directory `/var/lib/traceable/otlp` does not exist, it will be created automatically, and ownership will be assigned to the specified user and group.

#### Mirroring Agent UpdateDirect link to heading(mirroring-agent-update)

Updated Mirroring Agent version to `v1.7.1`.

#### yq UpgradeDirect link to heading(yq-upgrade)

Upgraded `yq` version to `v4.48.1`.

#### Java Agent UpdateDirect link to heading(java-agent-update)

Upgraded Java Agent version to `v1.1.23`. Environment configuration is now supported by the Java Agent.
* * *

## 1.61.1 — 24^th^ OctoberDirect link to heading(id-1.61.1-24th-october)

Traceable’s Platform agent 1.61.1 provides the following:

### UpdatesDirect link to heading(updates-4)

#### APIM — Support for Service, Environment, and Token InputsDirect link to heading(apim-support-for-service-environment-and-token-inputs)

The APIM integration now supports three new configuration inputs:
- `ta-service-name`
- `ta-environment-name`
- `ta-reporting-token`

These string parameters allow you to specify the service name, environment name, and token for APIM integrations.

#### APIM — Use API Name as Service NameDirect link to heading(apim-use-api-name-as-service-name)

A new option lets APIM automatically use the API name as the service name. This helps group endpoints by service, simplifying configuration in Azure API Management environments.
* * *

## 1.61.0 — 30^th^ SeptemberDirect link to heading(id-1.61.0-30th-september)

Traceable’s Platform agent 1.61.0 provides the following:

### UpdatesDirect link to heading(updates-5)

#### OpenTelemetry Logs Pipeline AddedDirect link to heading(opentelemetry-logs-pipeline-added)

Introduced support for an OpenTelemetry logs pipeline. This enables TPA and tracing agent logs to be sent to the Traceable Platform. The next step will make these logs available in the Traceable UI.

#### Helm and Terraform: eBPF Service Naming SupportDirect link to heading(helm-and-terraform-ebpf-service-naming-support)

Added service naming configuration support for eBPF in both Helm and Terraform deployments. This allows users to define how service names are determined for applications using labels, ECS metadata, AWS tags, or environment variables.

#### Helm and Terraform: Expose eBPF perfmap\queue\sizeDirect link to heading(helm-and-terraform-expose-ebpf-perfmapqueuesize)

Added support for configuring the `perfmap_queue_size` value for the eBPF tracer in Helm and Terraform.

#### Systemd VM Installations: Run TPA as Non-Root UserDirect link to heading(systemd-vm-installations-run-tpa-as-non-root-user)

The TPA process can now run as a non-root user during systemd-based VM installations using the [install.sh](http://install.sh/) script, improving system security and compatibility.

#### Helm and Terraform: Configurable Kubernetes ProbesDirect link to heading(helm-and-terraform-configurable-kubernetes-probes)

Liveness and readiness probes for Kubernetes are now configurable via Helm and Terraform. The probes now default to using `tcpSocket` checks instead of `httpGet`.

#### Upgraded yq to v4.47.2Direct link to heading(upgraded-yq-to-v4.47.2)

TPA now uses `yq` version 4.47.2, which includes the latest vulnerability fixes and dependency updates.

#### libtraceable: Initialize Metrics Client ConditionallyDirect link to heading(libtraceable-initialize-metrics-client-conditionally)

The metrics client in `libtraceable` is now initialized only when metrics are enabled, reducing unnecessary resource usage.

### Resolved IssuesDirect link to heading(resolved-issues)

#### Fixed Vulnerability GHSA-2464-8j7c-4cjmDirect link to heading(fixed-vulnerability-ghsa-2464-8j7c-4cjm)

Resolved the security vulnerability identified as GHSA-2464-8j7c-4cjm.

#### Fixed Istio Crash When Using TMEDirect link to heading(fixed-istio-crash-when-using-tme)

Resolved a crash issue in Istio environments when using TME. The fix involves dropping WebSocket requests if the handler is not enabled, ensuring stable operation.

#### AWS API Gateway: Duration Fix for SpansDirect link to heading(aws-api-gateway-duration-fix-for-spans)

Fixed an issue where spans in AWS API Gateway occasionally showed incorrect durations \(sometimes over 10 minutes\). Durations are now correctly set to zero when not explicitly defined.

#### Fixed Regression in OpenShift SCC ConfigurationDirect link to heading(fixed-regression-in-openshift-scc-configuration)

Addressed a regression where OpenShift SCC incorrectly set `securityContext.runAsUser` to 0 when not defined in values.yaml. The behavior now aligns with expected configuration handling.
* * *

## 1.60.1 — 12^th^ SeptemberDirect link to heading(id-1.60.1-12th-september)

Traceable Platform agent version 1.60.1 provides the following:

### UpdatesDirect link to heading(updates-6)

#### Configurable Kubernetes Liveness and Readiness ProbesDirect link to heading(configurable-kubernetes-liveness-and-readiness-probes)

Kubernetes liveness and readiness probes for TPA are now configurable. The probes have also been updated to use `httpGet` checks instead of `tcpCheck`. This provides more accurate health monitoring and flexibility to tune probe parameters for different environments.
* * *

## 1.60.0 — 1^st^ SeptemberDirect link to heading(id-1.60.0-1st-september)

Traceable Platform agent version 1.60.0 provides the following:

### UpdatesDirect link to heading(updates-7)

#### Support for Server-Sent Events Parsing on MCP ServersDirect link to heading(support-for-server-sent-events-parsing-on-mcp-servers)

Added support for parsing Server-Sent Events \(SSE\) stream bodies on MCP servers. This enables the classification of streaming data formatted as `data: value`, enhancing visibility into SSE-based event streams.

#### Envoy ext\proc: Drop Spans for Rate-Limited RequestsDirect link to heading(envoy-extproc-drop-spans-for-rate-limited-requests)

Requests resulting in HTTP 408 or 429 due to rate limiting are now excluded from span creation. This prevents noisy spans and reduces processing overhead during DDoS scenarios.

#### Configure Extra Volumes and Volume Mounts in KubernetesDirect link to heading(configure-extra-volumes-and-volume-mounts-in-kubernetes)

You can now specify additional `volumes` and `volumeMounts` for the TPA deployment in Kubernetes using Helm. This allows users to mount custom data or configuration paths as needed.

**Example**:

### Resolved IssuesDirect link to heading(resolved-issues-1)

#### Fixed gRPC Body Capture for ext\proc Filter in IstioDirect link to heading(fixed-grpc-body-capture-for-extproc-filter-in-istio)

Fixed a bug where request and response bodies for gRPC traffic routed through Envoy in Istio environments were not being captured due to missing support in the ext\_proc filter. This issue has been resolved.

#### Fixed Binding Bug When HTTP Reverse Proxy is DisabledDirect link to heading(fixed-binding-bug-when-http-reverse-proxy-is-disabled)

Fixed a configuration issue where the OTLP receivers were incorrectly binding to 127.0.0.1 instead of 0.0.0.0 when the HTTP reverse proxy was disabled. This caused connectivity issues with the eBPF tracer during upgrades.
* * *

## 1.59.0 — 29^th^ JulyDirect link to heading(id-1.59.0-29th-july)

Traceable Platform agent version 1.59.0 provides the following:

### UpdatesDirect link to heading(updates-8)

#### Upgraded OpenTelemetry Collector to v0.128.0Direct link to heading(upgraded-opentelemetry-collector-to-v0.128.0)

TPA now uses OpenTelemetry Collector version 0.128.0, bringing improvements, bug fixes, and enhanced compatibility with the latest OpenTelemetry ecosystem.

#### Tracing Agent Authentication SupportDirect link to heading(tracing-agent-authentication-support)

Added support for authenticating Tracing Agents when sending data to TPA, improving security in multi-agent and multi-tenant environments.

#### HSL Enhancements: API Token Authentication and Sender IP CaptureDirect link to heading(hsl-enhancements-api-token-authentication-and-sender-ip-capture)

HSL now supports API token-based authentication. Additionally, the sender's IP address is captured and added as an attribute to the HSL message, enhancing trace context and auditability.

#### Upgraded yq to v4.47.1Direct link to heading(upgraded-yq-to-v4.47.1)

The bundled version of `yq` has been upgraded to v4.47.1, which includes important bug and security fixes.
* * *

### Resolved IssuesDirect link to heading(resolved-issues-2)

#### Fixed Vulnerability: GHSA-fv92-fjc5-jj9hDirect link to heading(fixed-vulnerability-ghsa-fv92-fjc5-jj9h)

Resolved a high-severity vulnerability identified as GHSA-fv92-fjc5-jj9h.

#### Protected Spans Now Retained by Span Remover ProcessorDirect link to heading(protected-spans-now-retained-by-span-remover-processor)

Fixed an issue where protected spans were incorrectly dropped by TPA. Protected spans are now retained as expected.
* * *

## 1.58.0 — 2^nd^ JulyDirect link to heading(id-1.58.0-2nd-july)

### UpdatesDirect link to heading(updates-9)

Traceable Platform agent version 1.58.0 provides the following:

#### Collector Servers Now Bind to 127.0.0.1 by DefaultDirect link to heading(collector-servers-now-bind-to-127.0.0.1-by-default)

All collector endpoint servers \(e.g., OTLP receiver, Prometheus metrics\) now default to binding on `127.0.0.1` \(IPv4 [localhost](http://localhost/)\). This enhances security by restricting external exposure.

If you are using ports `4317`, `4318`, `5441`, or `9411` to send traffic to TPA, update your Traceable Agents to use ports `5442` \(non-TLS\) or `5443` \(TLS\). This update applies to cases where traffic can be routed through the reverse proxy.

#### Upgraded Go Runtime to v1.24Direct link to heading(upgraded-go-runtime-to-v1.24)

TPA now uses Go 1.24, benefiting from the latest performance optimizations and runtime improvements.

#### Centralized TPA Deployment via Terraform \(EC2-backed\)Direct link to heading(centralized-tpa-deployment-via-terraform-ec2-backed)

Introduced a new Terraform-based deployment model for centralized TPA installations. This setup supports DNS resolution, auto-scaling, and is backed by EC2 instances, providing a scalable and robust deployment option.

#### Helm and Terraform Support for extCapTimeoutMsDirect link to heading(helm-and-terraform-support-for-extcaptimeoutms)

You can now configure `extCapTimeoutMs` to set a timeout \(in milliseconds\) for `ext_cap` service calls. A value of `0` disables the timeout. This provides a latency cap for blocking integrations.

#### Configuration Option to Skip Blocking on Client SpansDirect link to heading(configuration-option-to-skip-blocking-on-client-spans)

Added `ext_cap.blocking_config.skip_client_spans` configuration. When set to `true` \(default\), blocking is not executed on client spans.

#### Improved Performance with re2-based Coraza IntegrationDirect link to heading(improved-performance-with-re2-based-coraza-integration)

TPA now uses Traceable's custom implementation of the RE2 engine within Coraza. This significantly enhances CPU efficiency.

#### ModSecurity Processor Enabled for WindowsDirect link to heading(modsecurity-processor-enabled-for-windows)

The ModSecurity processor is now enabled for TPA running on Windows.

#### Improved Error Handling in APIM TemplatesDirect link to heading(improved-error-handling-in-apim-templates)

Enhanced the error handling logic in APIM templates to ensure failures do not impact existing APIs.
* * *

### Resolved IssuesDirect link to heading(resolved-issues-3)

#### Fixed Authorization Bug for otlphttp Header Case SensitivityDirect link to heading(fixed-authorization-bug-for-otlphttp-header-case-sensitivity)

Corrected a case sensitivity issue where requests with a capitalized `Traceableai-Agent-Token` header were rejected. TPA now accepts headers regardless of casing.

#### Fixed Uninitialized Blocking Flag in Go AgentDirect link to heading(fixed-uninitialized-blocking-flag-in-go-agent)

In the Go agent, the blocking flag is now correctly initialized to `false` within `libtraceable`, preventing potential unexpected behavior.

#### Fixed CloudFormation Deployment Failure on Specific AMIsDirect link to heading(fixed-cloudformation-deployment-failure-on-specific-amis)

The AWS CloudFormation deployment script for traffic mirroring has been updated to install the `aws-cfn-bootstrap` package outside of a virtual environment. This resolves install failures on Amazon Linux 2023 and Ubuntu ARM64 AMIs.
* * *

## 1.57.2 — 11^th^ JuneDirect link to heading(id-1.57.2-11th-june)

### UpdatesDirect link to heading(updates-10)

#### Mirroring Agent UpdateDirect link to heading(mirroring-agent-update-1)

Improved body capture and service name reporting in the Mirroring Agent to enhance traffic observability across VM, GCP, and AWS environments.

These fixes improve observability and attribution for mirrored traffic across all supported environments \(VM, GCP, AWS\).
* * *

## 1.57.1 — 6^th^ JuneDirect link to heading(id-1.57.1-6th-june)

### UpdatesDirect link to heading(updates-11)

#### Helm and Terraform Support for Custom Environment VariablesDirect link to heading(helm-and-terraform-support-for-custom-environment-variables)

You can now define custom environment variables for the **TPA** and **eBPF** containers using Helm or Terraform. This provides greater flexibility in advanced deployment scenarios, including debugging, feature toggling, or integrating with external systems.
- **Helm configuration:**
- **Terraform configuration:**
* * *

## 1.57.0 — 30^th^ MayDirect link to heading(id-1.57.0-30th-may)

Traceable Platform agent 1.57.0 provides the following:

### UpdatesDirect link to heading(updates-12)

#### Restricted Kubernetes Cluster Roles for InjectorDirect link to heading(restricted-kubernetes-cluster-roles-for-injector)

Reduced the permissions required by the injector to only the necessary Kubernetes resources and actions. This enhances security by following the principle of least privilege, ensuring the injector has access only to the resources it needs.

#### Configurable Timeout for extcap Service CallsDirect link to heading(configurable-timeout-for-extcap-service-calls)

Introduced a configurable timeout for external capability \(`ext_cap`\) service calls, allowing users to set a maximum time \(in milliseconds\) for responses. If the timeout is exceeded, the decision-making process bypasses the `ext_cap` call, improving system resilience and preventing delays from propagating through the system.

#### Configurable Content Type Capture in Ingress NGINX ControllerDirect link to heading(configurable-content-type-capture-in-ingress-nginx-controller)

Added support to configure the content types \(such as JSON, gRPC, and XML\) that the Ingress NGINX controller captures for analysis. This can be modified using:
- `injector.nginxCpp.config.captureContentTypes` \(Helm\)
- `njector.nginx_cpp.config.capture_content_types` \(Terraform\)

#### Install Script: Added Cleanup for Envoy Proxy During UninstallationDirect link to heading(install-script-added-cleanup-for-envoy-proxy-during-uninstallation)

The `install.sh` script now includes cleanup for the Envoy proxy component when uninstalling TPA, ensuring no leftover processes or files remain.

#### Install Script: Preserve Custom packageurl When Installing HTTP ProxyDirect link to heading(install-script-preserve-custom-packageurl-when-installing-http-proxy)

The `install.sh` script has been enhanced to retain an existing `package_url` value when installing the HTTP proxy, ensuring user-defined configurations are not overwritten.

#### AWS Traffic Mirroring CloudFormation Template: Added Tag Prefix OptionDirect link to heading(aws-traffic-mirroring-cloudformation-template-added-tag-prefix-option)

Introduced a `TagPrefix` parameter in the AWS CloudFormation template. When provided, this value will be added as a prefix to all AWS tags generated during deployment.

#### Helm: Added loadBalancerIP ConfigurationDirect link to heading(helm-added-loadbalancerip-configuration)

Users can now specify the `loadBalancerIP` in the Helm configuration when deploying TPA as a LoadBalancer service, providing better control over load balancer provisioning.

#### Helm: Support for Different port and targetPort When Using LoadBalancer Service TypeDirect link to heading(helm-support-for-different-port-and-targetport-when-using-loadbalancer-service-type)

Added support for configuring different values for `port` and `targetPort` in Kubernetes LoadBalancer services. This allows scenarios where the external TLS port differs from the internal agent port \(e.g., `port: 5443` with `targetPort: 5442`\).

#### Helm: Support for Base64-Encoded TLS CertificatesDirect link to heading(helm-support-for-base64-encoded-tls-certificates)

Introduced new Helm values to configure base64-encoded TLS certificates directly in the chart:
- `tlsPrivateCertificatesAsString.rootCAB64`
- `tlsPrivateCertificatesAsString.certB64`
- `tlsPrivateCertificatesAsString.keyB64`
This enables dynamic TLS certificate injection during deployments \(e.g., via pipelines\), complementing existing support for TLS secrets and files.

#### Updated Traffic Mirroring for VM, GCP, and AWS to Use Mirroring AgentDirect link to heading(updated-traffic-mirroring-for-vm-gcp-and-aws-to-use-mirroring-agent)

The Mirroring Agent has entirely replaced the Suricata-based agent for traffic mirroring in VM, GCP, and AWS environments. This ensures a consistent, streamlined approach for all mirroring use cases.

#### Do Not Run ModSecurity on Response Headers and BodyDirect link to heading(do-not-run-modsecurity-on-response-headers-and-body)

To improve performance, ModSecurity will now skip processing response headers and body, focusing analysis solely on request data.
* * *

### Resolved IssuesDirect link to heading(resolved-issues-4)

#### Race Condition in AWS VPC Mirroring Provisioning ScriptDirect link to heading(race-condition-in-aws-vpc-mirroring-provisioning-script)

Resolved a race condition in the AWS VPC Mirroring provisioning script that caused package management locks and installation failures.

#### Incorrect Example Configurations for Deleting in GCP MirroringDirect link to heading(incorrect-example-configurations-for-deleting-in-gcp-mirroring)

Corrected the example configurations for deleting resources in GCP Mirroring to prevent user errors during cleanup.

#### Removed imageCredentials.envoyRegistrySuffix Helm ValueDirect link to heading(removed-imagecredentials.envoyregistrysuffix-helm-value)

The `imageCredentials.envoyRegistrySuffix` Helm value has been removed. The `grpcToHttp.image` value should now be used to specify the Envoy image.
* * *

## 1.56.0 — 29^th^ AprilDirect link to heading(id-1.56.0-29th-april)

Traceable’s Platform Agent 1.56.0 release provides the following:

### UpdatesDirect link to heading(updates-13)

#### Configurable Injector Webhook DomainDirect link to heading(configurable-injector-webhook-domain)

You can now set a custom domain name for the injector's `MutatingWebhookConfiguration` using the new `injectorWebhookDomain` Helm parameter.
This enhancement helps users who deploy TPA with private TLS certificates avoid certificate validation errors caused by Kubernetes service DNS resolution.
It removes the need to modify private certificates, making secure deployments easier and more flexible.

#### Updated NGINX C\+\+ Agent Version to v0.1.91Direct link to heading(updated-nginx-c-agent-version-to-v0.1.91)

The NGINX agent has been updated to version 0.1.91, incorporating the latest improvements and stability enhancements.

#### Updated eBPF Tracer Version to v1.22.0Direct link to heading(updated-ebpf-tracer-version-to-v1.22.0)

The eBPF tracer component has been upgraded to version 1.22.0, improving performance and internal fixes.

#### Added ebpfCustomSpanAttributes Helm ValueDirect link to heading(added-ebpfcustomspanattributes-helm-value)

You can now configure `ebpfCustomSpanAttributes` in Helm to define key-value pairs that will be added as span attributes to all spans captured by the eBPF tracer.
This allows for enhanced observability and context tagging in your tracing data.

#### Kubernetes Compatibility for eBPF Tracer PodsDirect link to heading(kubernetes-compatibility-for-ebpf-tracer-pods)

The `node-role.kubernetes.io/master` label is now added only for Kubernetes versions earlier than 1.20.
This prevents deprecation warnings and ensures smoother Helm deployments on newer Kubernetes clusters.

#### Override eBPF Environment with ebpfEnvironment Helm ValueDirect link to heading(override-ebpf-environment-with-ebpfenvironment-helm-value)

Introduced a new Helm value `ebpfEnvironment` that allows you to set an environment different from the main TPA instance for the eBPF tracer.
Useful when the tracer should be logically separated or reported under a distinct environment.

#### Systemd Task Limits Configuration in install.shDirect link to heading(systemd-task-limits-configuration-in-install.sh)

The install script now supports additional flags:
- `--set-tasks-accounting`: Enables systemd's `TasksAccounting` for TPA.
- `--tpa-max-tasks <MAX_TASKS>`: Sets a custom maximum task limit for TPA.
These options provide greater control over process limits and are especially helpful in resource-constrained VM environments.

#### Expanded Environment Variable-Based Configuration OverrideDirect link to heading(expanded-environment-variable-based-configuration-override)

You can now override **boolean** and **array-type** configuration values using environment variables prefixed with `TA_OVERRIDE_CONFIG`.
This extends the existing support for overriding scalar values and allows for more dynamic deployments.

#### CloudFormation Support for Base64-Encoded Configuration OverrideDirect link to heading(cloudformation-support-for-base64-encoded-configuration-override)

Added a new parameter `TraceableConfigOverrideBase64` in the AWS CloudFormation template.
This allows users to supply a base64-encoded YAML string to override the TPA configuration during stack creation.

#### Custom Installation Paths in Windows Install ScriptDirect link to heading(custom-installation-paths-in-windows-install-script)

The Windows installation script now supports three new options:
- `InstallDir`
- `DataDir`
- `TempDir`
These allow full control over where the agent is installed and where its data is stored.

#### Custom Envoy Registry Support for gRPC to HTTP ProxyDirect link to heading(custom-envoy-registry-support-for-grpc-to-http-proxy)

Added a new Helm value `envoyRegistrySuffix` to support pulling the `envoy` image from a custom registry path.
This enables seamless integration with private or mirrored registries by aligning with enterprise image-pull policies.
* * *

### Resolved IssuesDirect link to heading(resolved-issues-5)

#### Fixed TPA Crash Due to Coraza WAF WASM ErrorDirect link to heading(fixed-tpa-crash-due-to-coraza-waf-wasm-error)

Resolved an issue causing TPA to crash with the error `wasm error: invalid table access`, seen primarily on RHEL 9.5 and Fedora systems.

#### TME Containers Now Properly Terminate on Pod DeletionDirect link to heading(tme-containers-now-properly-terminate-on-pod-deletion)

Fixed an issue where TME containers injected into ingress gateway pods were not being terminated when the gateway pod was deleted.

#### Terraform Provisioner: Reload Script Now Created ConditionallyDirect link to heading(terraform-provisioner-reload-script-now-created-conditionally)

Fixed a bug in the AWS traffic mirroring Terraform provisioner where the `reload-refresh-token.sh` script was being created unconditionally due to a faulty boolean check.
* * *

## 1.55.1 — 2^nd^ AprilDirect link to heading(id-1.55.1-2nd-april)

Traceable’s Platform Agent 1.55.1 release provides the following:

### UpdateDirect link to heading(update)

#### Removed deprecated Kubernetes label beta.kubernetes.io/os for compatibility with GKEDirect link to heading(removed-deprecated-kubernetes-label-beta.kubernetes.io-os-for-compatibility-with-gke)

To ensure successful Helm deployments on Kubernetes versions 1.14 and above \(including GKE\), support for the deprecated `beta.kubernetes.io/os` label has been removed.
* * *

## 1.55.0 — 31^st^ MarchDirect link to heading(id-1.55.0-31st-march)

Traceable’s Platform Agent 1.55.0 release provides the following:

### UpdatesDirect link to heading(updates-14)

#### Upgraded OpenTelemetry Collector to v0.120.0Direct link to heading(upgraded-opentelemetry-collector-to-v0.120.0)

Ensures compatibility with the latest OpenTelemetry features and improvements.

#### Multi-environment support for Apigee Syslog ServerDirect link to heading(multi-environment-support-for-apigee-syslog-server)

You can now configure the Apigee Syslog integration to support multiple environments.

#### New Helm configuration options for Kubernetes service customizationDirect link to heading(new-helm-configuration-options-for-kubernetes-service-customization)
- Added support to set service labels and annotations.
- Added support to set `externalTrafficPolicy: Local`.
These enhancements make it easier to configure TPA services when using a `LoadBalancer` service type in cloud environments like EKS or AKS.

#### Freeze apt and yum upgrades for Traceable packages installed via install.shDirect link to heading(freeze-apt-and-yum-upgrades-for-traceable-packages-installed-via-install.sh)

Marking packages on hold prevents accidental overwriting of configurations. Traceable packages will now only update through the install script.

#### Upgraded Java agent version in injector to v1.1.15Direct link to heading(upgraded-java-agent-version-in-injector-to-v1.1.15)

#### Restart logic optimized for Kubernetes deploymentsDirect link to heading(restart-logic-optimized-for-kubernetes-deployments)

The agent and tracer deployments will now only restart if:
- The config map changes, or
- TLS or injector is enabled and self-signed certificates are generated during Helm install or upgrade.

#### Enhanced User Attribution RulesDirect link to heading(enhanced-user-attribution-rules)
- Added support for projecting entire JWT claims using `UrlProjector`.
- Introduced `AttributeStringAppend`, similar to `AttributeArrayAppend`, for rule building.

#### HAProxy improvementDirect link to heading(haproxy-improvement)

Blocked users will receive an event ID in the response for easier tracking.

### Resolved IssuesDirect link to heading(resolved-issues-6)

#### Fixed: Span ID not shown in response body for blocked requestsDirect link to heading(fixed-span-id-not-shown-in-response-body-for-blocked-requests)

Blocked responses now correctly include the trace's `spanID`.

#### Security FixesDirect link to heading(security-fixes)
- Upgraded `expr-lang/expr` to v1.17.0 to resolve a high-severity vulnerability \(GHSA-93mq-9ffx-83m2\).
- Upgraded `golang.org/x/net` to v0.37.0 to fix a medium-severity vulnerability \(GHSA-qxp5-gwg8-xv66\).
- Addressed high-severity vulnerabilities in `golang-jwt/jwt/v4` and `jwt/v5` by upgrading to the latest versions.
- Resolved a medium-severity vulnerability in `coraza-waf` by upgrading to v3.3.3.
- Fixed OAuth2 library vulnerability \(CVE-2025-22868\).
* * *

## 1.54.0 — 26^th^ FebruaryDirect link to heading(id-1.54.0-26th-february)

Traceable’s Platform Agent 1.54.0 release provides the following:

### UpdatesDirect link to heading(updates-15)

#### Agent token authentication for TME-based agentsDirect link to heading(agent-token-authentication-for-tme-based-agents)
- Introduced the ability to enable authentication using an agent token for TME-based agents.
- The Traceable Platform Agent \(TPA\) now performs agent token-based authorization, rejecting incoming requests with an invalid `traceableai-agent-token` header.
- Initial requests may be dropped as authentication occurs asynchronously, a behavior currently implemented only in ext\_cap.

**Configuration Parameters**

**Config File**

**Helm**

**Terraform**

**Value**

`global.remote.max_tokens`

`remote_max_tokens`

Maximum number of tokens tracked by TPA

`ext_cap.auth.enabled`

`true` \(Enable agent token authentication\)

#### Use OpenTelemetry connector for processor pipeline managementDirect link to heading(use-opentelemetry-connector-for-processor-pipeline-management)
- Updated the processing pipeline to use the OpenTelemetry \(OTel\) connector for managing multiple environments.

#### Put libtraceable logs under the log directoryDirect link to heading(put-libtraceable-logs-under-the-log-directory)
- `libtraceable` logs are now correctly placed under the designated log directory when a custom log path is specified.
- Previously, logs were not being created under the configured directory, leading to issues in environments using mounted log directories for scalability.

**Example of the custom install command**

The `--log-dir` flag ensures that logs are stored correctly in the designated directory.

#### Update Agent Attributes ProcessorDirect link to heading(update-agent-attributes-processor)
- Implemented new features in the agent attributes processor, enhancing attribute management and processing capabilities.

#### Security UpdatesDirect link to heading(security-updates)
- Updated dependencies to address Go vulnerabilities \(`GHSA-29wx-vh33-7x7r`\), improving the security of the platform agent.

#### Networking and Load Balancer ImprovementsDirect link to heading(networking-and-load-balancer-improvements)

**Single Kubernetes Service Mode on Port 5442**
- Introduced a single service mode in Kubernetes, allowing Cloud Environments to expose TPA through a single service, reducing excessive port exposure and minimizing the number of listeners on load balancers.
- This setup creates a single listener on the load balancer instead of exposing multiple ports.

**Configurable Service Definitions**
- The service definition is now configurable, allowing users to specify additional properties like NodePort.

#### Ability to populate SpanID in blocked messages for req\cap Endpoint in ext\capDirect link to heading(ability-to-populate-spanid-in-blocked-messages-for-reqcap-endpoint-in-extcap)
- Added the SpanID in the blocked message for requests blocked by `req_cap` in ext\_cap.

#### Configuration Update ConsiderationsDirect link to heading(configuration-update-considerations)
- As part of this release, the configuration structure has changed due to the new OTel connector.
- This update is automatically handled when upgrading via Helm, Terraform, or the install script, ensuring a seamless transition.
- Users upgrading manually with an old configuration file may need to adjust their settings to align with the updated structure.
- Direct upgrades using RPM/DPKG packages are discouraged, as they require manual configuration updates to reflect these changes.
* * *

## 1.53.1 — 21^st^ FebruaryDirect link to heading(id-1.53.1-21st-february)

Traceable’s Platform Agent 1.53.1 release provides the following:

### UpdateDirect link to heading(update-1)
- **Cluster-wide TPA Naming Enhancement**:
 - Introduced a new `clusterName` value in Helm and a `cluster_name` variable in Terraform.
 - This configuration ensures that TPA is named as `clustername.namespace.deployment`, resulting in a unified TPA representation in the UI.
 - Only a single TPA will be shown in the UI for all pods within the same deployment.

This update simplifies the visibility and management of TPAs across deployments.
* * *

## 1.53.0 — 31^st^ JanuaryDirect link to heading(id-1.53.0-31st-january)

Traceable’s Platform Agent 1.53.0 release provides the following:

### UpdatesDirect link to heading(updates-16)
- **Increased MaxLength for TraceableRefreshToken in CloudFormation Template**
The maximum length for `TraceableRefreshToken` is now 4096 characters, resolving issues with longer tokens in on-prem installations.
- **Pod and Container Security Context Support**
Security context configurations are now supported for both pods and containers, enhancing the security of TPA and sidecar deployments. For more information, see [Security Context for Platform agent](../../../../../web-application-and-api-protection/installation/platform-agent/security-contexts-for-tpa-and-sidecar-containers.md).
- **Topology Spread Constraints, Pod Disruption Budget, and Affinity Enhancements**
New options for pod affinity, anti-affinity, topology spread constraints, and pod disruption budgets provide greater flexibility for Kubernetes deployments. For more information, see [Helm and Terraform values](../../../../../web-application-and-api-protection/installation/platform-agent/kubernetes/helm-and-terraform-values.md).
- **Kubernetes Resource Definitions for grpc-to-http Envoy Container**
Added Kubernetes resource configurations for the grpc-to-http envoy container, now available in Helm and Terraform. For more information, see [Helm and Terraform values](../../../../../web-application-and-api-protection/installation/platform-agent/kubernetes/helm-and-terraform-values.md)
- **Blocked Spans in span\_remover Processor**
Blocked spans are no longer sampled, ensuring more efficient span processing.
- **Removal of Deprecated Processors**
Simplified the codebase by removing the `piifilter` and `user attribution` processors.
- **ECS CloudFormation Templates: Configurable Service Discovery**
Made service discovery configurable in ECS CloudFormation templates to prevent conflicts with hosted zones in Route53 during multiple deployments in the same account.

| [Previous NGINX](../../../../../release-notes/runtime-protection-agent/waap-release-notes/2025/agent-release-notes-2025/nginx.md) | [Next Istio agent](../../../../../release-notes/runtime-protection-agent/waap-release-notes/2025/agent-release-notes-2025/istio-agent.md) |

Last updated 5 days ago

Was this helpful?
```
collector = {
  exporters = {
    otlp = {
      sending_queue = {
        queue_size = 2000
      }
    }
  }
}
```
```bash
sudo ./install.sh \

        --otlp-file-storage-dir /var/lib/traceable/otlp \

        --user traceable \

        --group traceable
```
```
ebpf_service_naming = {
        enabled = true
        k8s = {
        labels = ["label1", "label2"]
        }
        }
    
```
```
ebpf_perf_map_queue_size = 1024
    
```
```
tpaVolumes:
        - name: tpa-data-volume
        emptyDir: {}
        tpaVolumeMounts:
        - name: tpa-data-volume
        mountPath: /data
```
```
tpa_environment_variables = [
                {
                name = "MY_ENV_VAR"
                value = "value1"
                },
                {
                name = "ANOTHER_ENV_VAR"
                value = "value2"
                }
                ]

                ebpf_environment_variables = [
                {
                name = "MY_ENV_VAR"
                value = "value1"
                },
                {
                name = "ANOTHER_ENV_VAR"
                value = "value2"
                }
                ]
```
```bash
./install.sh tpa-only -e ${var.environmentname} -s ${var.servicename} \

        --raw-token ${var.token} --no-download --install-dir /tpa/install \

        --log-dir /tpa/log --data-dir /tpa/data --otlp-file-storage-dir /tpa/otlp
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.