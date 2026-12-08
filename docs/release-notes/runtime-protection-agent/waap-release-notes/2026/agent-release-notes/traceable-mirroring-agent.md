---
title: "traceable-mirroring-agent"
path: /release-notes/runtime-protection-agent/waap-release-notes/2026/agent-release-notes/traceable-mirroring-agent.md
depth: 5
in_degree: 2
out_degree: 2
images_b64: 0
---
## 1.12.3 - 31^st^ OctoberDirect link to heading(id-1.12.3-31st-october)

### Resolved IssuesDirect link to heading(resolved-issues)

#### Security updatesDirect link to heading(security-updates)

Updated bundled components, including the `curl` utility and the `klauspost/compress` library, to address known security vulnerabilities.
* * *

## 1.12.2 - 16^th^ OctoberDirect link to heading(id-1.12.2-16th-october)

### Resolved IssuesDirect link to heading(resolved-issues-1)

#### Security updatesDirect link to heading(security-updates-1)

Updated the embedded OpenTelemetry Go library to address known vulnerabilities.
* * *

## 1.12.0 - 16^th^ SeptemberDirect link to heading(id-1.12.0-16th-september)

### Resolved IssuesDirect link to heading(resolved-issues-2)

#### Security fixes in bundled dependenciesDirect link to heading(security-fixes-in-bundled-dependencies)

Upgraded gRPC \(google.golang.org/grpc\) to 1.83.2 and the golang.org/x/crypto, net, sys, and text packages to their latest versions to address known security vulnerabilities.

#### Updated curl in the container imageDirect link to heading(updated-curl-in-the-container-image)

Upgraded curl in the container image to 8.22.0 to address known security vulnerabilities.
* * *

## 1.11.0 - 18^th^ AugustDirect link to heading(id-1.11.0-18th-august)

### UpdatesDirect link to heading(updates)

#### Support for Brotli and Zstandard compressionDirect link to heading(support-for-brotli-and-zstandard-compression)

Added support for the `Brotli` and `Zstandard` compression formats, so traffic using these encodings is now captured and processed correctly.

### Security UpdateDirect link to heading(security-update)

Applied security updates to bundled components and dependencies to keep deployments current with the latest fixes.
* * *

## 1.10.0 - 22^nd^ JulyDirect link to heading(id-1.10.0-22nd-july)

### Resolved IssuesDirect link to heading(resolved-issues-3)

#### Truncated JSON payloads are no longer droppedDirect link to heading(truncated-json-payloads-are-no-longer-dropped)

Previously, when a captured payload contained truncated JSON, either because the payload itself was truncated or because the agent truncated it for exceeding the allowed payload size limit, the agent treated it as invalid JSON and dropped it. The agent now recognizes truncated JSON and processes it, so these requests are captured rather than discarded.

#### Spans are no longer dropped when body decompression failsDirect link to heading(spans-are-no-longer-dropped-when-body-decompression-fails)

Resolved an issue where a span could be dropped when a request or response body could not be decompressed, for example, when the body used an unsupported compression encoding. Such spans are now exported correctly rather than lost; only the body that could not be decompressed is dropped.
* * *

## 1.9.5 - 25^th^ JuneDirect link to heading(id-1.9.5-25th-june)

### Resolved IssuesDirect link to heading(resolved-issues-4)

#### Updated Go dependencies to address security vulnerabilitiesDirect link to heading(updated-go-dependencies-to-address-security-vulnerabilities)

Updated the Mirroring Agent's system, networking, and cryptography libraries to newer versions that resolve several known security vulnerabilities.
* * *

## 1.9.4 - 24th AprilDirect link to heading(id-1.9.4-24th-april)

### UpdatesDirect link to heading(updates-1)

#### Detection configuration support added to the mirroring agentDirect link to heading(detection-configuration-support-added-to-the-mirroring-agent)

The mirroring agent now includes an updated Go Agent that supports detection configuration. This enables the mirroring agent to apply detection rules configured in the Traceable platform, ensuring consistent security evaluation across mirroring-based deployments alongside other agent types.
* * *

## 1.9.2 - 25^th^ MarchDirect link to heading(id-1.9.2-25th-march)

### Resolved IssuesDirect link to heading(resolved-issues-5)

#### Improved handling of missing packets in TLS stream with configurable recoveryDirect link to heading(improved-handling-of-missing-packets-in-tls-stream-with-configurable-recovery)

Improved how the mirroring agent handles gaps caused by missing packets in TLS streams. A new configuration option is also available to enable faster recovery when packets are missed. Previously, missing packets in a TLS stream could cause decryption to stall or fail. The agent now handles these gaps more gracefully, and the faster recovery option allows deployments with frequent packet loss to recover TLS decryption state more quickly.

#### Resolved the incorrect configuration for the libtraceable metrics exporterDirect link to heading(resolved-the-incorrect-configuration-for-the-libtraceable-metrics-exporter)

Resolved an issue where the libtraceable metrics exporter was not correctly wired to the reporting configuration in the mirroring agent. The metrics exporter configuration is now correctly applied, ensuring that metrics are exported as expected when libtraceable metrics are enabled.
* * *

## 1.9.1 - 21^st^ MarchDirect link to heading(id-1.9.1-21st-march)

### UpdatesDirect link to heading(updates-2)

#### Added environment configuration supportDirect link to heading(added-environment-configuration-support)

The mirroring agent now supports configuring the environment name as part of the agent configuration. This allows you to associate captured traffic with a specific environment in the Traceable platform, consistent with how other Traceable agents identify environments.

#### Added support for installation as a user-level systemd serviceDirect link to heading(added-support-for-installation-as-a-user-level-systemd-service)

The mirroring agent can now be installed and run as a user-level systemd service, enabling deployment on Linux machines without requiring root privileges. This makes it possible to run the mirroring agent under a non-root user account, improving security posture for deployments where root access is restricted.

#### Added CloudFormation templates and Terraform scriptsDirect link to heading(added-cloudformation-templates-and-terraform-scripts)

CloudFormation \(CF\) templates and Terraform scripts are now available for deploying the mirroring agent. These templates simplify infrastructure-as-code deployments, allowing you to provision and configure the mirroring agent as part of your existing cloud automation workflows.

#### TLS key server now uses TCP4-only listenerDirect link to heading(tls-key-server-now-uses-tcp4-only-listener)

The TLS key server in the mirroring agent now listens exclusively on TCP4 \(IPv4\), replacing the previous behavior that could bind to both IPv4 and IPv6. This provides more predictable network binding behavior and avoids connectivity issues in environments where dual-stack networking is not required or desired.

#### Updated Terraform scripts to use aws\lambda\invocation resourceDirect link to heading(updated-terraform-scripts-to-use-awslambdainvocation-resource)

The Terraform scripts for the mirroring agent now use the native `aws_lambda_invocation` resource instead of a custom Terraform provider for invoking AWS Lambda functions. This removes the dependency on a custom provider, improving compatibility with standard Terraform tooling and reducing maintenance overhead for infrastructure deployments.

#### Added cloud host metadata to spansDirect link to heading(added-cloud-host-metadata-to-spans)

The mirroring agent now captures and includes cloud host metadata in spans for deployments running on AWS, ECS, GCP, and Azure. This enriches span data with cloud context such as instance identifiers and resource attributes, making it easier to correlate captured traffic with specific cloud resources in the Traceable platform.

#### Libtraceable metrics now enabled by defaultDirect link to heading(libtraceable-metrics-now-enabled-by-default)

Libtraceable metrics are now enabled by default in the mirroring agent. This allows operational metrics from the agent to be exported automatically without additional configuration, improving observability for mirroring agent deployments out of the box.

#### Added Server-Sent Events \(SSE\) supportDirect link to heading(added-server-sent-events-sse-support)

The mirroring agent now supports collecting traffic data via Server-Sent Events \(SSE\). This enables the mirroring agent to capture and forward SSE-based API traffic to the Traceable platform, thereby extending coverage to applications that use SSE to stream data to clients.
* * *

## 1.8.1 - 22^nd^ JanuaryDirect link to heading(id-1.8.1-22nd-january)

Traceable's Mirroring Agent 1.8.1 provides the following:

## UpdatesDirect link to heading(updates-3)

#### Set TA\DATA\DIR for All Deployment MethodsDirect link to heading(set-tadatadir-for-all-deployment-methods)

Set the TA\_DATA\_DIR environment variable by default across `rpm`, `deb`, install script, and Terraform deployments for consistent data directory handling.

| [Previous eBPF](../../../../../release-notes/runtime-protection-agent/waap-release-notes/2026/agent-release-notes/ebpfrn26.md) | [Next Apigee Agent](../../../../../release-notes/runtime-protection-agent/waap-release-notes/2026/agent-release-notes/apigee-agent.md) |

Last updated 5 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.