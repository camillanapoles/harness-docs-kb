---
title: "saml"
path: /sast-and-sca/prezero/integrations/saml.md
depth: 3
in_degree: 4
out_degree: 2
images_b64: 0
---
## RequirementsDirect link to heading(requirements)
- You must be an org owner or a super admin.
- You must have the following information: `SHIFTLEFT_ACCESS_TOKEN` and `SHIFTLEFT_ORG_ID`. These values are [available in the Qwiet Dashboard](https://app.shiftleft.io/organization/overview).

## NotesDirect link to heading(notes)
- Qwiet acts as the service provider \(SP\); you must bring your own identity provider \(IdP\).
- Configuring a SAML integration is a process that can only be done via API; we recommend some familiarity with working with APIs before proceeding.
> We [offer a Postman Collection](https://www.postman.com/qwietai/workspace/qwiet-docs/collection/9829310-a411d1c3-c232-4843-a89d-b302df399d99?action=share&creator=9829310) that includes the endpoints necessary for the integration; the relevant section of the Collection is called **SAML**. You may also need to work with the [endpoints that allow you to manage your organization](https://www.postman.com/qwietai/workspace/qwiet-docs/collection/9829310-f0ae38d5-6c27-41a9-a1c3-9721d39f5df0?action=share&creator=9829310).
>
>
>
> We suggest [creating an environment](https://learning.postman.com/docs/sending-requests/managing-environments/#creating-environments) to store frequently used variables \(including your Qwiet access token and org ID values\).

## The SAML integrationDirect link to heading(the-saml-integration)

To create a SAML integration, you'll need to:
1. Create a SAML configuration for Qwiet AI by Harness
2. Configure the identity provider \(IdP\) to use Qwiet as the service provider \(SP\)
3. Provide Qwiet with the metadata provided to you by your IdP
4. Test your configuration

## Step 1: Create a SAML configuration in QwietDirect link to heading(step-1-create-a-saml-configuration-in-qwiet)

Create a SAML configuration for Qwiet via its API:

Payload parameters:

**Parameters**

**Description**

`name`

The name that will be used to refer to this configuration; Qwiet accepts alphanumeric characters, single dashes, and underscores

`allow_implicit_invites`

Whether any successfully identified SAML user can join; if `true`, they can join, otherwise new users can only join via invitation issued by Qwiet at the request of an admin

`allow_idp_initiated_logins`

Whether the IdP should be allowed to initiate the login process by submitting a `SAMLRequest` to Qwiet. If true, Qwiet includes `idp_default_relay_state` in the response. Default: `false`

Your response will look something like the following \(be sure to make a note of the following response parameters since you'll need them at a later step: `idp_default_relay_state`, `sp_metadata_url`, and `sp_login_url`\):

## Step 2: Configure the identity provider \(IdP\) to use Qwiet as the service providerDirect link to heading(step-2-configure-the-identity-provider-idp-to-use-qwiet-as-the-service-provider)

Follow the instructions provided by your identity provider \(IdP\) for setting up an integration that uses Qwiet as the service provider \(SP\). The following is a list of commonly used IdPs and their setup instructions:
- Okta - see the section below
- [Azure Active Directory](https://docs.microsoft.com/en-us/azure/active-directory/manage-apps/add-application-portal)
- [OneLogin](https://onelogin.service-now.com/support?id=kb_article&sys_id=143e6c13dbfd0450ca1c400e0b9619d6&kb_category=e9866930db185340d5505eea4b9619b7#add)

Retrieve the service provider \(SP\) SAML metadata using the following API call:

The SP metadata file Qwiet provides includes the **entity ID** and the **ACS URL** \(the ACS URL will always be `https://app.shiftleft.io/api/v2/public/auth/saml/acs`\) values; make a note of these values, since the IdP will prompt you to provide these values during the setup process. The IdP may also ask you to upload this file.

At the end of the IdP configuration process, you'll be provided the Identity Provider metadata; get the URL used to retrieve this information since you'll need to provide it to Qwiet.

### Okta users:Direct link to heading(okta-users)
1. In the Qwiet AI application, copy the Metadata URL from the Okta Admin Console, SAML 2.0 Sign on methods section.
2. Contact Qwiet AI Support to enable SAML 2.0 for your org. Include the "Metadata URL" value from the previous step.
3. In your Okta Admin Console, select the Sign on tab for the Qwiet AI SAML app, then click "Edit" and follow the steps below:
  - Application username format: Select "email".
  - Click "Save".
4. In the "General" tab, ensure that the "Organization ID" and "SAML Configuration Name" are populated as shown in the step "Create a SAML configuration in Qwiet" above.

## Step 3: Provide Qwiet with the metadata provided to you by your IdPDirect link to heading(step-3-provide-qwiet-with-the-metadata-provided-to-you-by-your-idp)

Update the SAML configuration you created in **step 1** by making the following call to the Qwiet API:

The name of your SAML config

`idp_metadata_url`

The URL to retrieve the IdP metadata

`idp_metadata`

The raw XML metadata that can be provided instead of the URL indicated by `idp_metadata_url`; use either `idp_metadata_url` or `idp_metadata`, not both. Ensure that you've escaped all quotation marks with `\` and remove all newline `\n` characters in your XML

`default_org_role`

The default role that new users in the org are given when joining via SAML. If not specified, this defaults to `TEAM_DEFINED`. Use the endpoint to get information about the accepted roles.

> If you're using **Okta** as your IdP, [assign users to your Qwiet app](https://help.okta.com/en-us/Content/Topics/Provisioning/lcm/lcm-assign-app-user.htm). Otherwise, they will not be able to log in via SSO.

## Step 4: Test the SAML configurationDirect link to heading(step-4-test-the-saml-configuration)

Once you've completed the three steps above, you can test your configuration by logging in using one of the following methods:
- The IdP landing page;
- The service provider login URL \(`sp_login_url`\) that you saved in the first step of this tutorial

## Step 5: Service provider-initiated single sign-onDirect link to heading(step-5-service-provider-initiated-single-sign-on)

The following steps show you how to implement service-provider-initiated single sign-on once you have a valid SAML configuration.

> You must be an admin of Qwiet and your identity provider \(IdP\).
1. Get a copy of your current Qwiet SAML configuration:
1. Get a copy of your org's current configuration. In the following steps, you'll update your org config, but first, you should save a copy of the initial config just in case you overwrite a value and need to roll back:
1. Update your org's config to provide:
- The desired SSO name
- The SAML configuration that SSO name should be associated with

`sso_name`

The desired SSO name

`default_saml_config`

The name of the SAML config to use as the default for this organization

`allowed_non_admin_auth_providers`

The types of login methods that can be used by the org's non-admin users. Accepted values: `google`, `github`, `username-password`, `sl-saml2`, `gitlab`, `bitbucket`, `microsoft`

## Logging inDirect link to heading(logging-in)

Users should be able to log in by:
1. Visiting `app.shiftleft.io/login`, clicking **Login with SSO**, and entering their credentials
2. Visiting `app.shiftleft.io/sso/{sso_name}` and providing their credentials

| [Previous MCP server](../../../sast-and-sca/prezero/integrations/mcp.md) | [Next SCIM integration](../../../sast-and-sca/prezero/integrations/scim.md) |

Last updated 2 months ago

Was this helpful?
```bash
curl --location 'https://app.shiftleft.io/api/v4/orgs/{orgId}/saml_configs' \
--header 'Authorization: Bearer {AccessToken}' \
--header 'Content-Type: application/json' \
--data-raw '{
  "name": "testConfig",
  "allow_implicit_invites": true,
  "allow_idp_initiated_logins": true
}'
```
```
{
 "ok": true,
 "response": {
  "name": "testConfig",
  "idp_default_relay_state": "eyJ...In0=",
  "sp_metadata_url": "https://app.shiftleft.io/api/v2/organizations/{orgId}/saml/your_saml_config/metadata",
  "sp_login_url": "https://app.shiftleft.io/login/saml/{orgId}}/your_saml_config",
  "allow_implicit_invites": false,
  "sign_authn_requests": true,
  "allow_idp_initiated_logins": false
 }
}
```
```bash
curl --location 'https://app.shiftleft.io/api/v4/orgs/{orgId}/saml_configs' \
--header 'Authorization: Bearer {accessToken}'
```
```bash
curl --location --request PUT 'https://app.shiftleft.io/api/v4/orgs/{orgId}/saml_configs/{your_saml_config}' \
--header 'Authorization: Bearer {accessToken}' \
--header 'Content-Type: application/json' \
--data-raw '{
  "idp_metadata_url": "https://<yourIdpUrl>/.../metadata",
  "idp_metadata": "<Optionally, insert the full XML metadata. Choose the idp_metadata_url or this XML input, not both>"
}'
```
```bash
curl --location 'https://app.shiftleft.io/api/v4/orgs/{orgId}/configuration' \
--header 'Authorization: Bearer {accessToken}'
```
```bash
curl --location --request PUT 'https://app.shiftleft.io/api/v4/orgs/{orgId}/configuration' \
--header 'Content-Type: application/json' \
--header 'Authorization: Bearer {accessToken}' \
--data-raw '{
  "sso_name": "ssoName",
  "default_saml_config": "your_saml_config",
  "allowed_non_admin_auth_providers": [
    "{providerName}",
    "{providerName}",
    "{providerName}"
  ]
}'
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This article walks you through configuring a SAML 2.0 integration so that users can leverage single sign-on into Qwiet.

SAML integration is a premium feature; please contact your customer success or sales representative if you'd like to enable this feature.