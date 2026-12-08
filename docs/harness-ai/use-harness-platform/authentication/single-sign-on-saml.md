---
title: "single-sign-on-saml"
path: /harness-ai/use-harness-platform/authentication/single-sign-on-saml.md
depth: 3
in_degree: 10
out_degree: 5
images_b64: 0
---
### What you will learn in this topicDirect link to heading(what-you-will-learn-in-this-topic)

By the end of this topic, you will be able to understand:
- How Harness supports SAML-based single sign-on and how to enable it as the default authentication method.
- XML SAML file format requirements used with Harness.
- How to use the System for Cross-domain Identity Management \(SCIM\) protocol with Harness to keep user group memberships continuously up to date.
- Key integration components required to integrate SAML SSO.
* * *

### Before you beginDirect link to heading(before-you-begin)

Before you begin working with SAML-based single sign-on \(SSO\) in Harness, ensure you have the following:
- **A Harness account with admin permissions:** Required to manage Authentication Settings. Go to Authentication overview for details.
- **A SAML identity provider \(IdP\):** Such as Okta, Microsoft Entra ID, OneLogin, or Keycloak, with admin access to configure a new application integration.
- **Matching user accounts:** Users must exist in both Harness and the SAML provider with the same email address before SSO can be enabled.
- **At least two user accounts for testing:** One Harness Administrator account to configure SSO and one regular user account to test the login flow.
* * *

### Supported formatsDirect link to heading(supported-formats)

The XML SAML file used with Harness must use UTF-8.

UTF-8 BOM is not supported. Some text editors like Notepad\+\+ save in UTF-8 BOM by default.

When integrating users through any SAML provider, users added to an external SAML provider are not automatically synchronized with Harness user groups. Synchronization occurs upon the first login by the user belonging to a specific provider's user group into Harness. Only at this point will the newly added user, having logged in through SAML, inherit all permissions and access rights associated with the Harness group linked to the SAML-provider's user group.
* * *

### Use System for Cross-domain Identity Management \(SCIM\) protocolDirect link to heading(use-system-for-cross-domain-identity-management-scim-protocol)

To ensure continuous and real-time synchronization of user group bindings and access controls, Harness recommends that you utilize the System for Cross-domain Identity Management \(SCIM\) protocol. SCIM enables real-time syncing of user additions with Harness user groups, ensuring that user permissions and access rights are consistently applied and maintained.

For implementation details on provisioning users with SCIM, go to Okta SCIM, Microsoft Entra SCIM, or OneLogin SCIM based on your SAML provider.

#### SCIM API integration settingsDirect link to heading(scim-api-integration-settings)

If you provision users and groups via SCIM API, use the following settings for your SAML integration.
- **SCIM connector base URL:** `https://app.harness.io/gateway/ng/api/scim/account/[YOUR_ACCOUNT_ID]`. enter the appropriate URL for your cluster:

The base URL format will follow the following base format: `https://app.harness.io/gateway/ng/api/scim/account/[YOUR_ACCOUNT_ID]`, \(e.g `https://app.harness.io/gateway/ng/api/scim/account/9999aaaa9999AA`\)

However, this will need to be modified depending on which cluster your account exists within. You can verify this by going to your Account Settings -> Account Details, in the Harness Cluster Field.

Cluster

URL Format

Prod1

`https://app.harness.io/gateway/ng/api/scim/account/[YOUR_ACCOUNT_ID]`

Prod2

`https://app.harness.io/gateway/gratis/ng/api/scim/account/[YOUR_ACCOUNT_ID]`

Prod3

`https://app3.harness.io/gateway/ng/api/scim/account/[YOUR_ACCOUNT_ID]`

Prod0/Prod4

`https://accounts.harness.io/gateway/ng/api/scim/account/[YOUR_ACCOUNT_ID]`

EU clusters

`https://accounts.eu.harness.io/ng/api/scim/account/[YOUR_ACCOUNT_ID]`

If customers select the incorrect cluster, the changes will not show up within their environment, even if there is a successful response from Harness.

If you environment is On-Prem \(SMP\) the URL will use your custom domain name and omits `gateway`. For example, if your On-Prem domain name is `harness.mycompany.com`, then your SCIM base URL would become `https://harness.mycompany.com/ng/api/scim/account/[YOUR_ACCOUNT_ID]`.
- **Unique identifier:** `userName`
- **Authentication Mode:** HTTP Header
- **Authorization:** `<YOUR_SERVICE_ACCOUNT_TOKEN>`

You must also do the following:
- Enable provisioning to Harness.
- Assign your user groups.
- Push your groups to Harness.
* * *

### SAML SSO with HarnessDirect link to heading(saml-sso-with-harness)

To set up SAML SSO with Harness, you add a SAML SSO provider to your Harness account and enable it as the default authentication method.

The following elements are required to successfully connect Harness to your SAML provider:
- **Harness User email addresses:** Users are invited to Harness using their email addresses. Once they log into Harness, their email addresses are registered with Harness as Harness Users. To use SAML SSO, Harness Users must use the same email addresses to register in Harness and the SAML provider.

Ensure that you have at least two corresponding user accounts when setting up and testing SAML SSO in Harness. This allows you to set up the account with a Harness Administrator account and test it with a Harness user account.
- **SAML provider user email addresses:** To use the SAML provider to verify Harness Users, the email addresses used in the SAML provider must match the email addresses for the registered Harness Users you want to verify.
- **Harness SAML Endpoint URL:** This URL is where the SAML provider will post the SAML authentication response to your Harness account. This URL is provided by Harness in the **Single Sign-On \(SSO\) Provider** dialog. You enter this URL in your SAML SSO provider app to integrate it with Harness.
- **SAML metadata file:** This file is provided by your SAML provider app. You upload this file into the Harness **Single Sign-On \(SSO\) Provider** dialog to integrate the app with Harness.
* * *

### Just-in-time \(JIT\) provisioningDirect link to heading(just-in-time-jit-provisioning)

Harness supports SAML configuration with or without JIT user provisioning. JIT provisioning automatically creates user accounts in Harness on first successful SAML login, eliminating the need to manually invite users before they can log in.

Go to [Just-In-Time \(JIT\) provisioning](../../../harness-platform/new-experience/harness-platform-resources/platform-access-control/provision-use-jit.md) to understand how Harness creates users on first SAML login when JIT is enabled.

**Without JIT**, follow the steps below to add new users:
1. In Harness, add the users you want to set up for SAML SSO by inviting them to Harness using the same email addresses that they use in your SAML provider.
2. In the SAML provider \(such as Okta, Microsoft Entra ID, OneLogin, and so on\), add the users and make sure they are in scope for the client you create in the configuration steps below.

**With JIT**, when you add users to different SAML providers \(such as Okta, Microsoft Entra ID, OneLogin, and so on\), they are automatically added to Harness on first successful SAML login.
* * *

### Next stepsDirect link to heading(next-steps)

Continue with the following related topics:
- SAML SSO with Microsoft Entra ID - Configure Microsoft Entra ID as a SAML SSO provider in Harness.
- SAML SSO with Okta - Create an SAML integration in Okta for Harness.
- [SAML SSO with Okta \(OIN app\)](../../../harness-ai/use-harness-platform/authentication/single-sign-on-saml/okta-oin-app.md) - Add the Harness app from the Okta Integration Network catalog instead of creating a custom SAML app.
- SAML SSO with Keycloak - Configure Harness to use Keycloak SAML client as an SSO provider.
- SAML SSO with OneLogin - Configure OneLogin as a SAML SSO provider in Harness.

| [Previous Authentication](../../../harness-ai/use-harness-platform/authentication.md) | [Next Okta](../../../harness-ai/use-harness-platform/authentication/single-sign-on-saml/okta.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Harness supports Single Sign-On \(SSO\) with SAML by integrating with your SAML SSO provider to enable you to log your users into Harness as part of your SSO infrastructure. This section explains how to set up SAML authentication.

**NOTE**

If you use [Harness Self-Managed Enterprise Edition](../../../self-managed-enterprise-edition/new-to-self-managed-enterprise-edition/smp-overview.md), your instance must be accessed via an HTTPS load balancer. SAML authentication will fail over HTTP.