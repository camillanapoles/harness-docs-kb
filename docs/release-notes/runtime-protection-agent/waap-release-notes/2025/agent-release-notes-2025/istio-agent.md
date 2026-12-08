---
title: "istio-agent"
path: /release-notes/runtime-protection-agent/waap-release-notes/2025/agent-release-notes-2025/istio-agent.md
depth: 5
in_degree: 3
out_degree: 2
images_b64: 0
---
## 2.2.0 — 16^th^ JulyDirect link to heading(id-2.2.0-16th-july)

Traceable’s Istio agent 2.2.0 provides the following updates:

### UpdatesDirect link to heading(updates)

#### Add support for configuring grpcservice to be one of envoygrpc / googlegrpcDirect link to heading(add-support-for-configuring-grpcservice-to-be-one-of-envoygrpc-googlegrpc)

This update introduces configurability for the `grpc_service` parameter, allowing users to choose between `envoy_grpc` and `google_grpc` implementations tailored to their environment and preferences.

#### Add agent token support in metadata of filter to support multi-tenancyDirect link to heading(add-agent-token-support-in-metadata-of-filter-to-support-multi-tenancy)

The filter metadata now supports including agent tokens, enabling better multi-tenant isolation and secure identification of tenants within Istio deployments.

| [Previous Platform agent](../../../../../release-notes/runtime-protection-agent/waap-release-notes/2025/agent-release-notes-2025/platform-agent.md) | [Next Product Release Note](../../../../../release-notes/runtime-protection-agent/waap-release-notes/2025/product-release-note.md) |

Last updated 5 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.