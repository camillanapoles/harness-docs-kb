---
title: "token-claims"
path: /harness-ai/use-harness-platform/harness-id/reference/token-claims.md
depth: 4
in_degree: 6
out_degree: 4
images_b64: 0
---
## Standard OIDC claimsDirect link to heading(standard-oidc-claims)

Every token carries the registered claims that the OIDC specification defines. A relying party validates these before it reads any execution context claim.

Claim

Description

`iss`

Issuer. `https://id.harness.io/workload` on Harness SaaS. The same issuer signs tokens for every Harness account, so a relying party also checks `account_id`. Go to [Issuers and discovery URLs](../../../../harness-ai/use-harness-platform/harness-id/reference/issuers-and-discovery.md) to look up the value.

`sub`

Subject. Identifies the workload that requested the token, and is the claim most trust policies match on. Go to [Subject templates](../../../../harness-ai/use-harness-platform/harness-id/reference/subject-templates.md) for more information on controlling its format.

`aud`

Audience. The value you set in the `audience` field on the identity, such as `sts.amazonaws.com`. A relying party rejects a token minted for a different audience.

`iat`

Issued at. The Unix timestamp when Harness issued the token.

`exp`

Expiration. The Unix timestamp after which a relying party rejects the token. Harness issues short-lived tokens, so this value is close to `iat`.

`nbf`

Not before. The Unix timestamp before which the token is not valid. A relying party rejects the token if it is presented earlier.

`jti`

JWT ID. A unique identifier for the individual token. A relying party uses it to detect a replayed token, and you use it to correlate a token with an entry in an audit log.

Harness signs tokens with `RS256`. The token header carries a `kid` value that identifies which JWKS key verifies the signature.

## Execution context claimsDirect link to heading(execution-context-claims)

These claims describe the pipeline execution that requested the token. Harness generates every value from the server-side execution context, so a workload cannot set or override them.

When it is present

`account_id`

The Harness account that owns the pipeline.

Always.

`organization_id`

The organization that owns the pipeline.

When the pipeline is at organization or project scope.

`project_id`

The project that owns the pipeline.

When the pipeline is at project scope.

`pipeline_id`

The identifier of the pipeline that is running.

`stage_id`

The identifier of the stage that contains the step.

`stage_type`

The type of the stage that contains the step, such as a deployment stage.

`step_id`

The identifier of the step that requested the token, which is the workload itself.

`step_type`

The type of the step that requested the token, such as a Shell Script step.

`environment_id`

The Continuous Delivery environment being deployed to.

Only for a step in a CD stage.

`environment_type`

The type of the environment, such as production or pre-production. Use this claim to write one trust policy that separates production access from non-production access.

`service_id`

The Continuous Delivery service being deployed.

`connector_id`

The connector in context for the step.

Only when the step runs with a connector in context.

`connector_type`

The type of the connector in context, such as an AWS or GCP connector.

`triggered_by`

The identity that started the execution, such as the user or the trigger. Use this claim to separate access for scheduled or webhook-driven runs from manual runs.

## Cloud context claimsDirect link to heading(cloud-context-claims)

These claims describe the cloud resource the workload acts against. A relying party can scope a trust policy to one cloud account, project, or region.

`cloud_provider`

The cloud provider in context, such as AWS, GCP, or Azure.

Only when the workload runs with cloud context.

`cloud_account`

The cloud provider account in context, such as an AWS account.

`cloud_project`

The cloud project in context, such as a GCP project.

`cloud_subscription`

The cloud subscription in context, such as an Azure subscription.

`cloud_region`

The cloud region in context.

`cloud_resource_type`

The type of cloud resource in context.

A token carries only the claims that its execution context supplies. For example, a step in a CD stage carries the deployment claims for environment and service, while a workload that runs outside a deployment omits them entirely.

Scope your relying party trust policy to the claims the workload actually carries. A policy that requires an absent claim, such as a condition on `environment_id` for a step that runs outside a CD stage, rejects every token that workload presents.

## Custom claimsDirect link to heading(custom-claims)

You can add your own claims to a token with the `customClaims` field on the identity. Harness flattens these into top-level claims, so a relying party reads them in the same way it reads an execution context claim, and a subject template references them as placeholders.

Custom claim values support Harness expressions, which Harness resolves before it generates the token. Go to for more information.

Do not use a custom claim as the sole basis for a trust decision when the value comes from an expression a pipeline author controls. Trust the execution context claims for identity, and treat custom claims as additional context.

| [Previous Reference](../../../../harness-ai/use-harness-platform/harness-id/reference.md) | [Next Subject templates](../../../../harness-ai/use-harness-platform/harness-id/reference/subject-templates.md) |

Last updated 5 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This feature is in Limited GA and requires enablement. [View all early access features.](../../../../release-notes/features.md)

Tokens carry execution context claims that identify precisely which workload requested the token. This allows a relying party to scope permissions narrowly. For example, granting access only to a specific environment or step rather than to all Harness workloads in an account.