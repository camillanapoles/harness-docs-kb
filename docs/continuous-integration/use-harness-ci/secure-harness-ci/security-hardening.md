---
title: "security-hardening"
path: /continuous-integration/use-harness-ci/secure-harness-ci/security-hardening.md
depth: 3
in_degree: 1
out_degree: 18
images_b64: 0
---
### Access controlDirect link to heading(access-control)

[Harness RBAC](../../../harness-platform/use-harness-platform/platform-access-control.md) helps you control access to your Harness account, organizations, and projects. For [authentication](../../../harness-platform/use-harness-platform/authentication.md), Harness supports SSO and 2FA log-in methods, as well as SAML authentication through various IDPs.

### Branch protection and PR checksDirect link to heading(branch-protection-and-pr-checks)

Failed CI pipelines do not inherently block PR merges. Harness can [send pipeline statuses to your PRs](../../../continuous-integration/use-harness-ci/use-harness-ci/codebase-configuration/scm-status-checks.md), but you must configure branch protections and checks \(such as protection rules, CODEOWNERS, linting, and other checks or restrictions\) *in your source control provider*.

### SLSADirect link to heading(slsa)

With Harness CI, you can use the [Harness Supply Chain Security \(SCS\) module](https://app.gitbook.com/s/SN2B2M5cFWy0hhD0xTuE/README) to generate, manage, store, and enforce SBOM and SLSA Provenance.

You can also [run scripts in Run steps](../../../continuous-integration/use-harness-ci/use-harness-ci/run-step-settings.md) to generate SBOM and SLSA Provenance, and then .

### SecretsDirect link to heading(secrets)

Store tokens, passwords, and other sensitive data as [secrets](../../../harness-platform/use-harness-platform/secrets.md) and then in your pipelines. For example, you can use an expression as the value for a variable:

```
APP_STORE_PASSWORD=<+secrets.getValue("my_app_store_password_secret")>
```
When you use secrets and variables in your CI pipelines, it is important to understand how those secrets appear in build logs. For example, secrets in are exposed in logs. Go to the following for secrets masking and sanitization:
- [Secrets and log sanitization](../../../harness-platform/use-harness-platform/secrets/secrets-management/secrets-and-log-sanitization.md)

Go to the following for managing secrets in Harness:
- [Secrets documentation](../../../harness-platform/use-harness-platform/secrets.md)
- [Authenticate GCP secrets in scripts](../../../continuous-integration/use-harness-ci/secure-harness-ci/authenticate-gcp-key-in-run-step.md)
- [Override secrets in settings.xml at runtime](../../../continuous-integration/troubleshooting-and-resources/ci-articles-and-faqs/articles/maven-settings-xml.md)

### Tokens and keysDirect link to heading(tokens-and-keys)

Harness APIs use Harness API keys and tokens to authenticate requests. Make sure to create tokens with the appropriate permission scopes. Tokens inherit permissions from the account used to create them. Go to [Manage API keys](../../../harness-platform/use-harness-platform/automation/api/add-and-manage-api-keys.md) for more information.

You can store tokens and keys from non-Harness providers as . Harness provides information about required permissions for third-party tokens and keys when relevant, such as authentication credentials for ; however, this is limited to the permissions necessary for successful integration with Harness.

Refer to the documentation for that provider or tool for creating keys/tokens for a specific provider or tool.

### Network securityDirect link to heading(network-security)

For network security and private networking, Harness offers features such as:
- [IP allowlists](../../../harness-platform/use-harness-platform/security/add-manage-ip-allowlist.md)
- [IP allowlisting](../../../harness-platform/use-harness-platform/references/network-and-security/ip-allowlisting.md)
### OIDCDirect link to heading(oidc)

You can use OpenID Connect \(OIDC\) with Harness CI.

With Harness Cloud, you can leverage the in your [GCP connectors](../../../harness-platform/use-harness-platform/connectors/cloud-providers/connect-to-google-cloud-platform-gcp.md). You can then use OIDC-enabled GCP connectors in GCP-related steps, such as the [Build and Push to GAR step](../../../continuous-integration/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-and-push/build-and-push-to-gar.md). You can also [Configure OIDC with GCP WIF for builds on Harness Cloud](../../../continuous-integration/use-harness-ci/secure-harness-ci/configure-oidc-gcp-wif-ci-hosted.md).

Not all step types support GCP connectors. However, you might need to perform operations with OIDC in steps that do not support GCP connectors. For example, if you use a Run step to pull artifacts from GAR with OIDC, you need the OIDC token in the Run step to successfully pull the artifact. In these cases, you can [use the GCP OIDC plugin to generate a GCP access token from an OIDC token](../../../continuous-integration/use-harness-ci/secure-harness-ci/gcp-oidc-token-plugin.md). Similarly, you can [use the Azure OIDC plugin to generate an Azure access token from an OIDC token](../../../continuous-integration/use-harness-ci/secure-harness-ci/azure-oidc-token-plugin.md) for authenticating with Azure services.

OIDC is also available in other areas of Harness, such as in the and in other Harness modules.

### FAQ and troubleshootingDirect link to heading(faq-and-troubleshooting)
| [Previous Secure Harness CI](../../../continuous-integration/use-harness-ci/secure-harness-ci.md) | [Next Using GitHub App Tokens Securely in Harness CI Pipelines](../../../continuous-integration/use-harness-ci/secure-harness-ci/github-app-token-in-harness.md) |

Last updated 15 hours ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Harness offers features that help you build securely with Harness CI. Combine these features with known industry best practices.

The information is targeted at Harness CI. It is not a comprehensive explanation of all security features and capabilities throughout all Harness products, such as [Harness STO](https://app.gitbook.com/s/na57sNwixrWxOX8cOMRg/README).