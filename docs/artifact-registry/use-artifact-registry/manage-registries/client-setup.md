---
title: "client-setup"
path: /artifact-registry/use-artifact-registry/manage-registries/client-setup.md
depth: 3
in_degree: 0
out_degree: 4
images_b64: 0
---
### Client setupDirect link to heading(client-setup)

To configure your client to use Harness Artifact Registry, perform the following steps:
1. On the **Registries** tab, select a registry of type `ARTIFACT REGISTRY`, such as Docker or Maven.
2. Select **Set up client**.
3. Follow the on-screen instructions.

#### Configuration stepsDirect link to heading(configuration-steps)

The Client Setup process provides step-by-step guidance, including:
- Logging in to the registry.
- Generating a password token.
- Pulling an image or package.
- Pushing an image or package.

The artifact appears in your Docker registry and on the **Artifacts** tab.
* * *

### Authentication modelDirect link to heading(authentication-model)

Harness Artifact Registry uses token-based authentication \(PAT or service account tokens\). The pipeline identity model determines which permissions apply:
- **Manual triggers:** The pipeline uses the triggering user's RBAC permissions.
- **Webhook, IDP \(Internal Developer Portal\), or schedule triggers:** The pipeline runs as a service/bot principal and uses that bot's RBAC permissions.

This applies to both image pulls \(requires read access\) and the **Upload Artifacts to HAR** CI step \(requires write access\). Replacing a file that already exists also requires **Overwrite Artifact** on that same principal. If the triggering principal lacks the appropriate permission, the operation returns a 403 error. To grant the permission, go to .

**SUPPORTED AUTHENTICATION METHODS**

Harness Artifact Registry supports PAT \(Personal Access Token\) and service account tokens for authentication. These work across all deployment environments including EKS, GKE, and AKS.
* * *

### Token expiry and managementDirect link to heading(token-expiry-and-management)

Tokens generated from the **Setup Client** page are scoped tokens with a **30-day expiry**. For longer-lived tokens, generate them at the project or account level from your account settings.
- **Independent expiry:** Each token expires based on its own creation time. Generating a new token has no effect on existing tokens.
- **Secure by design:** The token value is shown only once at creation time. Copy and store it securely before closing the dialog.
- **Manage tokens:** Go to [Add and manage API keys](../../../harness-platform/use-harness-platform/automation/api/add-and-manage-api-keys.md) to view token names, check expiration dates, or delete tokens. You can also access this from **Profile Overview** \(bottom-left icon in the Harness UI\).
* * *

### TroubleshootingDirect link to heading(troubleshooting)

What username do I use with a Setup Client token?

For clients that ask for a username, such as Docker, Maven, and Python, the username is your Harness account email. The password is the token that you generate in the Set up client dialog. Some clients, such as npm, use only the token. The token expires after 30 days by default.

| [Previous Create an upstream proxy](../../../artifact-registry/use-artifact-registry/manage-registries/upstream-proxy.md) | [Next Configure Registries](../../../artifact-registry/use-artifact-registry/manage-registries/configure-registry.md) |

Last updated 11 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

**CREATE A REGISTRY**

If you have not created a registry, go to [Create an artifact registry](../../../artifact-registry/use-artifact-registry/manage-registries/create-registry.md) to create one.

Client Setup simplifies authentication and ensures proper configuration for different artifact types \(e.g., container images, Helm charts\). It also helps prevent common misconfigurations when pulling or pushing artifacts.