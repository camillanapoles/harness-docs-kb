---
title: "harnessid-for-connectors"
path: /harness-ai/use-harness-platform/harness-id/harnessid-for-connectors.md
depth: 3
in_degree: 4
out_degree: 4
images_b64: 0
---
## Connectors onboarded to HarnessIDDirect link to heading(connectors-onboarded-to-harnessid)

Harness onboards connectors to HarnessID one type at a time. When your account moves to HarnessID, every connector of the following types gets its tokens from HarnessID:

Connector

Authentication

Setup

HashiCorp Vault

JWT/OIDC

Connectors of any other type keep using the per-account issuer.

## Before you beginDirect link to heading(before-you-begin)
- Your account is on Harness SaaS. HarnessID for workloads does not support Self-Managed Enterprise Edition.
- Each external system can reach `https://id.harness.io/workload` to read the discovery document and keys.
- Request access only after each external system trusts HarnessID. Go to for the order of steps.

**Minimum delegate version**

HarnessID for Vault connectors requires Harness Delegate version 26.11.90402 or later. Upgrade the delegates your Vault connectors use before your account moves to HarnessID.

## What changes in the tokenDirect link to heading(what-changes-in-the-token)

Per-account issuer

HarnessID

`iss`

`https://<HOSTNAME>/ng/api/oidc/account/<ACCOUNT_ID>`

`https://id.harness.io/workload`

`sub`

Your account ID

`account/<id>:org/<id>:project/<id>`, with segments for missing scopes left out

`aud`

Set by the connector

Unchanged

Lifetime

One hour

Claims

Fixed set

New claims added and some removed. Each connector page lists them

Go to [Choose an approach](../../../harness-ai/use-harness-platform/harness-id/choose-an-approach.md) to see what HarnessID adds.

## Move your accountDirect link to heading(move-your-account)

Moving has two parts. Harness enables HarnessID for your account, and you update each external system to trust it.
- **The move covers the whole account.** Every Vault connector in the account moves at once. You cannot move one connector at a time.
- **The move takes effect immediately.** The next token any of those connectors requests comes from HarnessID.
- **You can move back.** Ask Harness Support to turn HarnessID off for your account. Connectors return to the per-account issuer on their next token.

Avoid an outage by preparing each external system first:
1. Make it trust both issuers and accept both subject forms. The connector page shows how.
2. Ask Harness Support to move your account.
3. Test each connector, and run a pipeline that reads a secret through it.
4. Once everything passes, and you no longer need a way back, remove the per-account issuer from the external system.

| [Previous Read a HashiCorp Vault secret from a script](../../../harness-ai/use-harness-platform/harness-id/pipeline-identities/vault.md) | [Next Reference](../../../harness-ai/use-harness-platform/harness-id/reference.md) |

Last updated 14 hours ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This feature is in Limited GA and requires enablement. [View all early access features.](../../../release-notes/features.md)

A connector of an onboarded type can get its tokens from HarnessID instead of the per-account issuer. Harness still requests the token and presents it for you. The token comes from a different issuer and carries a different subject and claims, so the external system needs updating before you move.