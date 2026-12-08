---
title: "choose-an-approach"
path: /harness-ai/use-harness-platform/harness-id/choose-an-approach.md
depth: 3
in_degree: 4
out_degree: 7
images_b64: 0
---
## If you use a stored credential todayDirect link to heading(if-you-use-a-stored-credential-today)

Any of the three paths is a step up from a Vault token or AppRole secret stored in Harness:
- Harness keeps no Vault credential, so none can leak from Harness or need rotating.
- Each token expires one hour after it is issued.
- Vault decides access from claims it can check, such as the account and project.

## HarnessID compared with the per-account issuerDirect link to heading(harnessid-compared-with-the-per-account-issuer)

Both issuers produce standard OIDC tokens that expire after one hour, and Vault verifies both the same way. The per-account issuer stays supported. HarnessID adds the following.

Per-account issuer

HarnessID

Signing key

An RSA key for your account. Harness stores it encrypted and loads it into the signing service to sign

A key held in a cloud key management service \(KMS\). Signing happens inside KMS, and the private key is never exported

Your account ID. A scoped `account/…:org/…:project/…` form needs enablement by Harness Support

Scoped to the account, organization and project by default

Pipeline context

`pipeline_id`, `stage_type` and `step_type`, when granular claims are on

Adds `stage_id` and `step_id`, so a Vault role can allow a single step

Token ID

None

Every token carries `jti` and `nbf`. A Vault audit entry traces back to one token

Custom claims

Not available

Up to 10, validated by Harness. Pipeline identities only

Token formats

OIDC ID token

Also `CLIENT_ASSERTION` for identity providers such as AD FS. Pipeline identities only. Go to

Registration

One issuer for each Harness account

One issuer for the whole Harness environment

**Bind every Vault role to your account**

The per-account issuer signs with a key that belongs to your account, so a mount that trusts it accepts only your tokens. HarnessID signs tokens for every Harness account with the same issuer and keys. GitHub Actions OIDC tokens work the same way.

With HarnessID, the Vault role decides which account it accepts. Every role must bind `account_id`, or bind `sub` with your account prefix \(`account/<ACCOUNT_ID>`\). A role that binds only `aud` or `connector_id` accepts tokens from other Harness accounts.

## When the per-account issuer is enoughDirect link to heading(when-the-per-account-issuer-is-enough)

Stay on the per-account issuer if all of the following are true:
- Your Vault roles are already scoped, either with the enhanced subject or with an `account_id` binding.
- Nobody needs a Vault role that allows only one stage or step.
- Harness reads your secrets only through the connector.

You can move later. Both issuers stay available, and Harness Support can move your account back if you need to.

## DecideDirect link to heading(decide)

Your situation

Use

Harness reads secrets through a Vault connector, and your roles meet your needs

Connector OIDC on the per-account issuer. No change

Harness reads secrets through a Vault connector, and you want KMS-held keys, step-level roles or per-token IDs

[HarnessID for connectors](../../../harness-ai/use-harness-platform/harness-id/harnessid-for-connectors.md)

Your script calls Vault or another OIDC system directly

[Pipeline identities](../../../harness-ai/use-harness-platform/harness-id/pipeline-identities.md). Go to the [Vault guide](../../../harness-ai/use-harness-platform/harness-id/pipeline-identities/vault.md)

Both happen in one pipeline

Both. Pipeline identity tokens always come from HarnessID. If your connector stays on the per-account issuer, give the script its own Vault mount

| [Previous HarnessID](../../../harness-ai/use-harness-platform/harness-id.md) | [Next Pipeline identities](../../../harness-ai/use-harness-platform/harness-id/pipeline-identities.md) |

Last updated 5 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This feature is in Limited GA and requires enablement. [View all early access features.](../../../release-notes/features.md)

A Harness workload can authenticate to HashiCorp Vault or another OIDC-compatible system in three ways. All three replace a stored credential with a signed token. They differ in who issues the token, what the token says, and who presents it.

Connector OIDC \(per-account issuer\)

HarnessID for connectors

Pipeline identities

Who presents the token

Harness, through the connector

Your script

Issuer

`https://<HOSTNAME>/ng/api/oidc/account/<ACCOUNT_ID>`

`https://id.harness.io/workload`

Default subject

Your account ID

`account/<id>:org/<id>:project/<id>`, with segments for missing scopes left out

Same as HarnessID for connectors, or your own [subject template](../../../harness-ai/use-harness-platform/harness-id/reference/subject-templates.md)

Audience

The connector's JWT auth mount path

The `audience` you declare

Set up in

The [Vault connector page](../../../harness-ai/use-harness-platform/secrets/secrets-management/add-hashicorp-vault.md)

The

[Pipeline identities](../../../harness-ai/use-harness-platform/harness-id/pipeline-identities.md)

Both HarnessID paths are available on Harness SaaS only. HarnessID for workloads does not support Self-Managed Enterprise Edition.