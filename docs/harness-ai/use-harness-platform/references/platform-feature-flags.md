---
title: "platform-feature-flags"
path: /harness-ai/use-harness-platform/references/platform-feature-flags.md
depth: 3
in_degree: 3
out_degree: 3
images_b64: 0
---
## Next stepsDirect link to heading(next-steps)

This reference covers commonly requested flags based on support interactions. It is not a complete list of all feature flags in the platform. If you are looking for a specific feature that you believe is behind a flag, contact [Harness Support](mailto:support@harness.io) to confirm availability and request enablement.

| [Previous Permissions and ports for Harness connections](../../../harness-ai/use-harness-platform/references/permissions-and-ports-for-harness-connections.md) | [Next Harness Cloud Byoi](../../../harness-ai/use-harness-platform/references/harness-cloud-byoi.md) |

Last updated 26 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Some Harness features are gated behind feature flags during beta or early access periods. These flags are not self-serve; you need to contact Harness Support to enable them on your account.

This page lists commonly requested feature flags across modules. It is not an exhaustive list. If you need a flag that is not listed here, contact [Harness Support](mailto:support@harness.io) with your account ID and the flag name.

### Feature flags by moduleDirect link to heading(feature-flags-by-module)

Flag

Module

Description

Prerequisites

`CI_ENABLE_OUTPUT_SECRETS`

CI

Enables output secret support for plugin steps, required for OIDC plugin credential passthrough.

`CI_ENABLE_PLUGIN_OUTPUT_SECRETS`

`PL_ENABLE_MULTIPLE_IDP_SUPPORT`

Platform

Enables multiple SAML identity provider support for SSO configurations.

None

`PL_PROJECT_MOVEMENT_ENABLED`

Enables moving projects between organizations within an account.

`OPA_IMPORT_FROM_GIT`

Enables importing OPA policies from Git repositories instead of inline-only definitions.

`CDS_AZURE_OIDC_AUTHENTICATION`

CD

Enables Azure OIDC authentication for CD connectors, allowing passwordless auth with Azure services. Go to for setup steps.

`PL_ENABLE_DELEGATE_EXECUTIONS_API`

Enables the [delegate executions API](../../../harness-ai/use-harness-platform/delegates/delegate-3x-closed-beta/delegate-executions-api.md), which returns delegate assignment status and metadata for Delegate 3.x stage executions.

`CDS_AZURE_OIDC_ENHANCED_SUB_CLAIM`

Enables the Enhanced Subject Identifier field for Azure OIDC connectors, letting you select which Harness identifiers \(account, organization, project, pipeline\) Harness embeds in the OIDC token's subject claim.

`CDS_ECS_CLOUDWATCH_ALARMS`

Enables declaring a CloudWatch Alarm manifest on an ECS service so Harness creates, links, and manages the alarm through deploy, rollback, and drift reconciliation.

`CDS_ECS_BG_MULTIPLE_LISTENER_RULES`

Enables configuring multiple ALB production listener rule and stage target group pairs in the ECS Blue Green Create Service step, so Harness shifts traffic across all of them in a single pipeline run.

### How to request feature flag enablementDirect link to heading(how-to-request-feature-flag-enablement)

To enable a feature flag on your account:
1. Open a ticket with [Harness Support](mailto:support@harness.io).
2. Include your **Harness Account ID** \(found in **Account Settings > Overview**\).
3. Specify the **exact flag name** you want enabled.
4. If the flag has prerequisites \(see the table above\), request all prerequisite flags at the same time.

Harness Support typically enables feature flags within one business day. Some flags may require additional review or approval.