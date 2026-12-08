---
title: "add-servicenow-connector"
path: /harness-platform/new-experience/harness-platform-resources/connectors/ticketing-systems/add-servicenow-connector.md
depth: 5
in_degree: 5
out_degree: 5
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to .
- Which are available: Username and Password, ADFS Client Credentials with Certificate, and OIDC Refresh Token.

## Before you beginDirect link to heading(before-you-begin)
- **Permissions**: Create and edit permissions on connectors at the scope where you add the connector.
- **ServiceNow permissions**: The ServiceNow account needs the `admin` role. At a minimum, it needs the `itil_admin` or `itil` role to create and modify tickets, and the `import_admin` or `import_transformer` role to manage import set transform maps. The `itil` role is enough for read-only use.
- **Credentials**: [Harness secrets](../../../../../harness-platform/new-experience/harness-platform-resources/secrets/add-use-text-secrets.md) for the password, certificates, or tokens.

## Add a ServiceNow connectorDirect link to heading(add-a-servicenow-connector)

1

Go to **General Settings** -> **Connectors**.

2

Click **Create connector**, and then select **ServiceNow**.

3

In **Name**, enter a name for the connector. Harness suggests an **Id** based on the name. To change it, click the pencil icon.

4

In **Endpoint**, enter the base URL of your ServiceNow instance, such as `https://yourcompany.service-now.com`.

5

In **Authentication**, select an option. Go to for the fields of each option.

6

In **Connection**, set the **Delegate selector**. The default is **Any Delegate**. Go to for the fields.

7

Optional: In **Metadata**, enter a **Description** and **Tags**.

8

Click **Create**. Harness tests the connection and saves the connector.

## Authentication optionsDirect link to heading(authentication-options)

Harness authenticates with a ServiceNow user.

Field

Description

**Username**

The ServiceNow username.

**Password**

A Harness secret that holds the account password.

Harness authenticates with Active Directory Federation Services \(ADFS\) client credentials and an X.509 certificate. Harness supports RSA private keys in PKCS8 format.

**Resource ID**

A Harness secret that holds the resource identifier of ServiceNow configured in ADFS.

**Client ID**

A Harness secret that holds the application \(client\) ID assigned by ADFS.

**Private Key**

A Harness file secret that holds the RSA private key of the certificate.

**Certificate**

A Harness file secret that holds the X.509 certificate used to sign JWT tokens.

**ADFS URL**

The base URL of your ADFS server.

Harness authenticates with an OpenID Connect \(OIDC\) refresh token that uses the `refresh_token` grant type. Keep the refresh token valid, and update it when it is revoked.

A Harness secret that holds the application \(client\) ID.

**Client Secret**

Optional. A Harness secret that holds the application client secret.

**Refresh Token**

A Harness secret that holds the refresh token.

**Token URL**

The token URL, such as `https://<YOUR_DOMAIN>.service-now.com/oauth_token.do` for ServiceNow.

**Scope**

Optional. The OAuth scope. Harness fetches it automatically when ServiceNow is the authorization server.

## Next stepsDirect link to heading(next-steps)
- [Create and manage connectors](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/manage.md): Test, edit, and delete connectors.
- [ServiceNow approval step](../../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1/approvals/service-now-approval.md): Use the connector in a pipeline approval.

| [Previous Add a Jira connector](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/ticketing-systems/add-jira-connector.md) | [Next Governance](../../../../../harness-platform/new-experience/harness-platform-resources/governance.md) |

Last updated 6 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

A ServiceNow connector lets Harness access your ServiceNow instance. Use it to create and update tickets and to use them in [approval steps](../../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1/approvals/service-now-approval.md).