---
title: "platform-agent-health-check"
path: /web-application-and-api-protection/installation/optional-installation-topics/platform-agent-health-check.md
depth: 3
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Traceable does not support [TCP probes](https://kubernetes.io/docs/tasks/configure-pod-container/configure-liveness-readiness-startup-probes/#define-a-tcp-liveness-probe). Since Traceable redirects all incoming traffic to its sidecar, TCP ports appear open, leading the kubelet to incorrectly assume the application is running, even if it is still initializing. It’s similar to a four-way stoplight showing all green lights in your cluster.

If your organization uses TCP probes for liveness, switch to `httpGet` probes for accurate checks.
- **HTTP Health Check:**
 - Endpoint: `/health`
 - Non-TLS port: 5442
 - TLS port: 5443
- **gRPC Health Check:**
 - Non-TLS port: 5441
 - TLS port: 5443

These HTTP and gRPC checks ensure proper service availability and operational status monitoring.

| [Previous Generate self-signed certificate](../../../web-application-and-api-protection/installation/optional-installation-topics/generate-self-signed-certificate.md) | [Next Data Collection](../../../web-application-and-api-protection/data-collection/data-collection.md) |

Last updated 1 month ago

Was this helpful?