---
title: "vault"
path: /harness-ai/use-harness-platform/harness-id/pipeline-identities/vault.md
depth: 4
in_degree: 5
out_degree: 5
images_b64: 0
---
## Before you beginDirect link to heading(before-you-begin)
- Your account is on Harness SaaS. HarnessID for workloads does not support Self-Managed Enterprise Edition.
- Vault can reach `https://id.harness.io/workload` to read the discovery document and keys.
- The step can reach Vault. A Shell Script step runs on the delegate or on the target host. A CI Run step runs in the build infrastructure.
- `curl` and `jq` are installed where the step runs.
- You have a Vault token that can configure auth methods and write policies.

## Step 1: Trust HarnessID in VaultDirect link to heading(step-1-trust-harnessid-in-vault)

Enable a JWT auth method and point it at the HarnessID issuer.

```bash
vault auth enable -path=harness/workload jwt

vault write auth/harness/workload/config \

 oidc_discovery_url="https://id.harness.io/workload" \

 bound_issuer="https://id.harness.io/workload"
```
Use a new mount if your Vault connector uses the per-account issuer on an existing one. A mount trusts one discovery URL, and pipeline identity tokens always come from HarnessID.

## Step 2: Create a roleDirect link to heading(step-2-create-a-role)

The role decides which tokens Vault accepts and which policy they get. The following role accepts tokens only from the `deploy_prod` pipeline in the `payments` project.
- `bound_audiences` must equal the `audience` on the identity in step 3. Any string works. A URL for your Vault keeps it unique.
- `bound_subject` must equal the subject your template produces.
- `bound_claims` with `account_id` is required.

HarnessID uses the same issuer for every Harness account. A role without an account binding accepts tokens from other accounts. Go to .

To allow a single stage or step, add `stage/{stage_id}` or `step/{step_id}` to the subject template and to `bound_subject`. Go to [Token claims](../../../../harness-ai/use-harness-platform/harness-id/reference/token-claims.md) for the other claims you can bind.

## Step 3: Add the identity and the login to your stepDirect link to heading(step-3-add-the-identity-and-the-login-to-your-step)

Declare an identity on the step. Harness puts the token in an environment variable with the identity's name, here `VAULT_JWT`.

Omit `cloudProvider` on the identity. It applies to AWS and GCP only. Go to [Pipeline identities](../../../../harness-ai/use-harness-platform/harness-id/pipeline-identities.md) for every identity field.

If Harness cannot issue the token, it skips the identity and leaves `VAULT_JWT` unset. The first line of the script stops the step in that case.

## Step 4: VerifyDirect link to heading(step-4-verify)
1. Run the pipeline. The step finishes, and the login call returns a Vault token.
2. To see the claims Vault received, add this line to the script after the first line. It prints the claims and leaves out the signature.
3. In the Vault audit log, find the login entry. It shows the role, and `jti` in the token identifies this exact token.

Do not print `$VAULT_JWT` itself. It is valid for one hour.

## TroubleshootDirect link to heading(troubleshoot)

Error from Vault

Cause

Fix

`invalid audience (aud) claim`

The identity's `audience` differs from `bound_audiences`

Make them identical

`invalid subject (sub) claim`

The token's subject differs from `bound_subject`

Decode the token and compare `sub` with the role

`claim "account_id" does not match`

The token is from another account, or the role has a typo in the account ID

Check the account ID in **Account Settings** > **Account Details**

`error verifying token signature`

The mount trusts a different issuer

Check that `oidc_discovery_url` is `https://id.harness.io/workload`

`role "…" could not be found`

The role name or mount path in the script is wrong

Match the role name and mount from steps 1 and 2

Problem in Harness

The step stops with `Harness did not inject an identity token`

Pipeline identities are not enabled for your account, or the identity has a blank `audience`

Request access from the banner at the top of this page, then check the YAML

The step fails on the subject template

The template uses a claim that is not available or not allowed. Templates need `{organization_id}` in the `org` segment

Go to [Subject templates](../../../../harness-ai/use-harness-platform/harness-id/reference/subject-templates.md)

An org-level pipeline fails on `{project_id}`

The pipeline has no project, so the claim is empty

Remove the `project` segment from the template and the role

| [Previous Pipeline identities](../../../../harness-ai/use-harness-platform/harness-id/pipeline-identities.md) | [Next HarnessID for connectors](../../../../harness-ai/use-harness-platform/harness-id/harnessid-for-connectors.md) |

Last updated 5 days ago

Was this helpful?
```
vault write auth/harness/workload/role/deploy-prod - <<'EOF'
{
 "role_type": "jwt",
 "user_claim": "sub",
 "bound_audiences": ["https://vault.example.com"],
 "bound_subject": "account/<ACCOUNT_ID>:org/<ORG_ID>:project/payments:pipeline/deploy_prod",
 "bound_claims": { "account_id": "<ACCOUNT_ID>" },
 "token_policies": ["deploy-prod-read"],
 "token_ttl": "15m"
}
EOF
```
```bash
- step:
  type: ShellScript
  name: Read database password
  identifier: read_db_password
  identities:
   VAULT_JWT:
    audience: https://vault.example.com
    subjectTemplate: account/{account_id}:org/{organization_id}:project/{project_id}:pipeline/{pipeline_id}
  spec:
   shell: Bash
   onDelegate: true
   source:
    type: Inline
    spec:
     script: |-
      : "${VAULT_JWT:?Harness did not inject an identity token}"
      VAULT_ADDR=https://vault.example.com

      VAULT_TOKEN=$(jq -n --arg jwt "$VAULT_JWT" '{role: "deploy-prod", jwt: $jwt}' \

       | curl -sSf --request POST --data @- "$VAULT_ADDR/v1/auth/harness/workload/login" \

       | jq -r .auth.client_token)

      DB_PASSWORD=$(curl -sSf -H "X-Vault-Token: $VAULT_TOKEN" \

       "$VAULT_ADDR/v1/secret/data/prod/db" | jq -r .data.data.password)
  timeout: 10m
```
```php
jq -Rr 'split(".")[1] | gsub("-";"+") | gsub("_";"/") | . + "=" * (3 - (length-1) % 4) | @base64d | fromjson' <<< "$VAULT_JWT"
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This feature is in Limited GA and requires enablement. [View all early access features.](../../../../release-notes/features.md)

This guide sets up a Shell Script or CI Run step to log in to HashiCorp Vault with a HarnessID token and read a secret. Vault allows the login only for the pipeline you name.

To have Harness read secrets for you through a Vault connector, go to .