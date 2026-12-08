---
title: "harness-id"
path: /harness-ai/use-harness-platform/harness-id.md
depth: 2
in_degree: 6
out_degree: 8
images_b64: 0
---
## HarnessID for workloadsDirect link to heading(harnessid-for-workloads)

A workload is work that Harness runs on your behalf and that needs access to an external system. Two kinds are supported:
- **A pipeline step** that runs your script, such as a Shell Script step that reads a secret from HashiCorp Vault.
- **A connector** that Harness uses to reach the external system, such as a Vault connector that fetches secrets.

When a workload needs access, HarnessID issues it a token that describes the workload: its account, organization, project, and, in a pipeline, the pipeline, stage and step. The external system verifies the token with the public keys HarnessID publishes, then grants access based on those claims. You store no credential for that system in Harness.

## What it gives youDirect link to heading(what-it-gives-you)
- **No stored credential.** The external system trusts HarnessID. There is no Vault token, AppRole secret or cloud key in Harness to leak or rotate.
- **Short-lived tokens.** A token expires one hour after Harness issues it.
- **Access scoped to the work.** Claims identify the project, pipeline, stage and step, so a Vault role can allow one pipeline and refuse the rest.
- **Keys that never leave a key management service.** HarnessID signs inside a cloud KMS. The private key is never exported.
- **Claims a workload cannot forge.** Harness sets every identity claim from the execution context it controls.
- **Tokens bound to one audience.** Each token names the system it is for, and other systems reject it.

Go to [Choose an approach](../../harness-ai/use-harness-platform/harness-id/choose-an-approach.md) for a comparison with the connector OIDC flow you may use today.

## How it worksDirect link to heading(how-it-works)
1. A pipeline step starts, or a connector needs a secret.
2. Harness asks HarnessID for a token for that workload.
3. HarnessID builds the claims from the execution context, signs the token, and returns it. A step receives it in an environment variable. A connector sends it to the external system itself.
4. The external system checks the signature against the HarnessID public keys and checks the claims against its own rules, then grants access.



A workload receives a signed token from HarnessID. The external system verifies it through the HarnessID discovery and JWKS endpoints.

## Two ways to use itDirect link to heading(two-ways-to-use-it)

Pipeline identities

HarnessID for connectors

Who calls the external system

Your script

Harness, through the connector

Where you set it up

`identities` in pipeline YAML

The connector page

Who controls the subject and audience

You

Harness. The subject is the connector's scope, and the audience is set by the connector

Available for

Shell Script and CI Run steps \(Bash\)

HashiCorp Vault. Go to for details

Start here

[Pipeline identities](../../harness-ai/use-harness-platform/harness-id/pipeline-identities.md)

[HarnessID for connectors](../../harness-ai/use-harness-platform/harness-id/harnessid-for-connectors.md)

## AvailabilityDirect link to heading(availability)

HarnessID for workloads is available on Harness SaaS. It does not support Self-Managed Enterprise Edition, for pipeline identities or for connectors.

## Where to go nextDirect link to heading(where-to-go-next)

You want to

Go to

Compare the options and pick one

[Choose an approach](../../harness-ai/use-harness-platform/harness-id/choose-an-approach.md)

Read a Vault secret from a script

[HashiCorp Vault guide](../../harness-ai/use-harness-platform/harness-id/pipeline-identities/vault.md)

Use HarnessID with a Vault connector

Declare identities in YAML

Look up issuer and JWKS URLs

[Issuers and discovery URLs](../../harness-ai/use-harness-platform/harness-id/reference/issuers-and-discovery.md)

See every claim a token can carry

[Token claims](../../harness-ai/use-harness-platform/harness-id/reference/token-claims.md)

| [Previous Add a Sumo Logic connector](../../harness-ai/use-harness-platform/connectors/monitoring-and-logging-systems/add-a-sumo-logic-connector.md) | [Next Choose an approach](../../harness-ai/use-harness-platform/harness-id/choose-an-approach.md) |

Last updated 14 hours ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This feature is in Limited GA and requires enablement. [View all early access features.](../../release-notes/features.md)

HarnessID is the Harness identity provider. It issues short-lived, signed OpenID Connect \(OIDC\) tokens that external systems verify. HarnessID also supports identity flows that this section does not cover. This section covers HarnessID for workloads.