---
title: "issuers-and-discovery"
path: /harness-ai/use-harness-platform/harness-id/reference/issuers-and-discovery.md
depth: 4
in_degree: 6
out_degree: 6
images_b64: 0
---
## HarnessID issuer and URLsDirect link to heading(harnessid-issuer-and-urls)

The Pipeline identities feature is in Limited GA and requires enablement. [View all early access features.](../../../../release-notes/features.md)

The HarnessID for connectors feature is in Limited GA and requires enablement. [View all early access features.](../../../../release-notes/features.md)

Each Harness environment has one HarnessID issuer. Every region in the environment shares it, so you register one URL, and tokens are valid whichever region ran the pipeline.

Deployment type

Discovery document

JWKS

Harness SaaS \(production\)

`https://id.harness.io/workload`

`https://id.harness.io/workload/.well-known/openid-configuration`

`https://id.harness.io/workload/.well-known/jwks`

Harness FedRAMP

`https://fedramp.harness.io/workload`

`https://fedramp.harness.io/workload/.well-known/openid-configuration`

`https://fedramp.harness.io/workload/.well-known/jwks`

## Which discovery and JWKS URL to registerDirect link to heading(which-discovery-and-jwks-url-to-register)

Harness publishes two separate OIDC discovery documents and key sets. They are not interchangeable, and a relying party validates tokens only from the issuer it is configured with. Register the URL that matches the token your workload presents:
- **HarnessID**: Pipeline identities, and connectors that get their tokens from HarnessID.
- **Per-account issuer**: Every other connector that uses OIDC.

URL

HarnessID

Per-account issuer

`https://<HOSTNAME>/ng/api/oidc/account/<YOUR_HARNESS_ACCOUNT_ID>`

`https://<HOSTNAME>/ng/api/oidc/account/<YOUR_HARNESS_ACCOUNT_ID>/.well-known/openid-configuration`

`https://<HOSTNAME>/ng/api/oidc/account/<YOUR_HARNESS_ACCOUNT_ID>/.well-known/jwks`

The HarnessID URLs above are for Harness SaaS \(production\). For FedRAMP, use the issuer from the previous table.

## Why there are two issuersDirect link to heading(why-there-are-two-issuers)

The per-account issuer came first. Each account got its own issuer with the account ID in the URL, so a relying party could identify the account from the issuer alone.

HarnessID uses one issuer for every account in a Harness environment. The `account_id` claim in the token identifies the account. You register one URL, and Harness manages the signing keys centrally.

Both issuers are active:
- Pipeline identities always use HarnessID.
- A connector of an onboarded type uses HarnessID once your account moves to HarnessID. Go to for the list.
- Every other connector uses the per-account issuer.

Two consequences follow:
- **A trust relationship built for the per-account issuer does not accept HarnessID tokens**: A cloud role or Vault mount that trusts the per-account issuer rejects HarnessID tokens. Register the HarnessID issuer too before a script authenticates with a pipeline identity.
- **Both issuers can be registered at the same time**: A cloud provider accepts more than one OIDC identity provider. Connector-based and script-based steps can then authenticate into the same cloud account.

Both endpoints under an issuer must be reachable from the relying party. Most providers only need the issuer URL and resolve the discovery and JWKS paths themselves.

## Find the hostname for the per-account issuerDirect link to heading(find-the-hostname-for-the-per-account-issuer)

Per-account issuer URLs use a hostname that depends on the Harness cluster your account resides in, not on your login URL. HarnessID does not need this lookup. To find your cluster, navigate to **Account Settings** > **Account Details**. Use the following hostname even when a vanity URL is configured for your account.

Cluster

Hostname

Prod1 or Prod2

`app.harness.io`

Prod3

`app3.harness.io`

Prod0 or Prod4

`prod0.harness.io` or `prod4.harness.io`

EU clusters

`accounts.eu.harness.io`

## Verify the endpointDirect link to heading(verify-the-endpoint)

Confirm the discovery document resolves before you configure your provider:

The response describes how a relying party validates your tokens:

Field

Description

`issuer`

The shared issuer URL that appears in the `iss` claim of every HarnessID token. It is the same URL for all Harness accounts, so register it once and check the `account_id` claim in every trust policy.

`jwks_uri`

The endpoint that publishes the public keys used to verify token signatures.

`id_token_signing_alg_values_supported`

The signing algorithm Harness uses, which is `RS256`.

`subject_types_supported`

The subject types the endpoint supports, which is `public`.

`response_types_supported`

The response types the endpoint supports, which is `id_token`.

`scopes_supported`

The scopes the endpoint supports, which is `openid`.

`claims_supported`

The claims the endpoint advertises.

To inspect the signing keys, request the `jwks_uri` value:

The JWKS can hold more than one key. This is expected. Your provider picks the key whose `kid` matches the token, so do not hard-code a single key or certificate.

## Where each provider expects the URLDirect link to heading(where-each-provider-expects-the-url)

Each provider names this setting differently, and providers differ on whether they want the issuer URL or the full discovery URL.

Provider

Setting

Value to supply

AWS IAM

Provider URL on an OpenID Connect identity provider

The issuer URL. AWS appends the discovery path itself.

GCP Workload Identity Federation

Issuer URI on an OIDC workload identity pool provider

The issuer URL.

Microsoft Entra ID

Issuer on a federated identity credential

The issuer URL, together with the `sub` value your template produces.

HashiCorp Vault

`oidc_discovery_url` on the JWT auth method

The issuer URL. Vault appends `/.well-known/openid-configuration` when it fetches metadata.

The following example configures the Vault JWT auth method to trust HarnessID:

You then bind a Vault role to the claims a token carries, so only the intended workload authenticates:

Go to the [HashiCorp Vault guide](../../../../harness-ai/use-harness-platform/harness-id/pipeline-identities/vault.md) to read a secret from a script step by step.

## Next stepsDirect link to heading(next-steps)
- [HarnessID](../../../../harness-ai/use-harness-platform/harness-id.md): Understand how HarnessID issues and secures tokens.
- [Subject templates](../../../../harness-ai/use-harness-platform/harness-id/reference/subject-templates.md): Customize the subject claim in your tokens.
- [Token claims](../../../../harness-ai/use-harness-platform/harness-id/reference/token-claims.md): The claims a trust policy can check.

| [Previous Subject templates](../../../../harness-ai/use-harness-platform/harness-id/reference/subject-templates.md) | [Next Governance](../../../../harness-ai/use-harness-platform/governance.md) |

Last updated 5 days ago

Was this helpful?
```
curl https://id.harness.io/workload/.well-known/openid-configuration
```
```
curl https://id.harness.io/workload/.well-known/jwks
```
```
vault write auth/jwt/config \

 oidc_discovery_url="https://id.harness.io/workload" \

 default_role="harness-workload"
```
```
vault write auth/jwt/role/harness-workload \

 role_type="jwt" \

 bound_audiences="https://vault.example.com" \

 user_claim="sub" \

 bound_claims_type="glob" \

 bound_claims='{"account_id":"my_account","project_id":"my_project","pipeline_id":"deploy_prod"}' \

 policies="deploy" \

 ttl="15m"
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Before a relying party accepts a Harness token, you register Harness as an OIDC identity provider in that system. The provider then reads the Harness OIDC discovery document to learn the issuer, the supported signing algorithm, and the JWKS endpoint that holds the public keys.

HarnessID for workloads is available on Harness SaaS. It does not support Self-Managed Enterprise Edition.