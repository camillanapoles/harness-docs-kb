---
title: "reference-secrets-in-custom-sm"
path: /harness-ai/use-harness-platform/secrets/secrets-management/reference-secrets-in-custom-sm.md
depth: 4
in_degree: 3
out_degree: 3
images_b64: 0
---
## Before you beginDirect link to heading(before-you-begin)

Go to [Add a custom secret manager](../../../../harness-ai/use-harness-platform/secrets/secrets-management/custom-secret-manager.md) to set up a Custom Secret Manager connector.

## Scopes in HarnessDirect link to heading(scopes-in-harness)

Currently, we have three scopes: Account, Organization, and Project. These scopes are arranged in a hierarchical order:
- Account is the parent scope for Organization.
- Organization is the parent scope for Project.

This means that an Account can contain multiple Organizations, and each Organization can contain multiple Projects.

## Reference secretsDirect link to heading(reference-secrets)

When referencing secrets in Harness, the following rules apply:
- **Account Scope**: Can reference secrets from its own scope.
- **Organization Scope**: Can reference secrets from both its own scope and its parent Account scope.
- **Project Scope**: Can reference secrets from its own scope, its parent Organization scope, and the Account scope.

## Reference format by scopeDirect link to heading(reference-secrets-in-custom-secret-manager)

When using the Custom Secret Manager, you need to specify the identifier of the secret along with the scope where it is available:
- **Account-Level Secret**: `account.secretIdentifier`
- **Organization-Level Secret**: `org.secretIdentifier`
- **Project-Level Secret**: `secretIdentifier` \(No prefix is required for project-level secrets\)

**Key Rule:**

Secrets from a child scope cannot be accessed from a parent scope. For example, a Project-level secret cannot be referenced from an Organization or Account-level entity.

| [Previous Reference existing secret manager secrets](../../../../harness-ai/use-harness-platform/secrets/secrets-management/reference-existing-secret-manager-secrets.md) | [Next Secrets and log sanitization](../../../../harness-ai/use-harness-platform/secrets/secrets-management/secrets-and-log-sanitization.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This topic provides a detailed explanation of guidelines on how to reference secrets within the Custom Secret Manager, including specific examples and constraints.