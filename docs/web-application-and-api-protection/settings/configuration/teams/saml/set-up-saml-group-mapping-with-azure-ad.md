---
title: "set-up-saml-group-mapping-with-azure-ad"
path: /web-application-and-api-protection/settings/configuration/teams/saml/set-up-saml-group-mapping-with-azure-ad.md
depth: 5
in_degree: 5
out_degree: 2
images_b64: 0
---
## Before you beginDirect link to heading(before-you-begin)

Ensure you have the following:
- Admin access to Microsoft Entra ID/Azure AD.
- The Traceable enterprise application has already been added and configured for SAML.
- Azure groups have already been created, and users have been assigned to them.
- Admin access to the Traceable UI.
* * *

## Step 1: Configure group claims in Azure ADDirect link to heading(step-1-configure-group-claims-in-azure-a-d)
1. Sign in to the **Microsoft Entra admin center**
2. Go to **Enterprise applications → \[Your Traceable App\]**
3. Under **Manage**, click **Single sign-on**
4. In the **Attributes & Claims** section, click **Edit**
5. Click **\+ Add a group claim**
6. Choose one of the following options:
  - All groups, includes all groups assigned to the user
  - Security groups, includes only security groups
7. Choose ID as the group identifier format \(or use Group Names if supported\)
8. \(Optional\) Filter groups using advanced filters
9. Click **Save**

This ensures that Azure AD includes the group information in the SAML response.
* * *

## Step 2: Test and extract the Group Attribute NameDirect link to heading(step-2-test-and-extract-the-group-attribute-name)
1. In the **Single sign-on** section of your Traceable app, click **Test**
2. Use the built-in test user or sign in with a real user to complete a test login
3. Download or inspect the SAML response
4. Look for entries like:

Depending on how group claims are configured, the attribute name may vary \(you may also see `groups`, `roles`, etc.\). Note the exact name and group values.
* * *

## Step 3: Map groups to roles in TraceableDirect link to heading(step-3-map-groups-to-roles-in-traceable)
1. In the Traceable UI, go to **Configuration → Team**
2. Click the **SAML Config** tab
3. Enter the exact group attribute name from the Azure SAML assertion
4. Click **\+ Add Group** to define mappings:
  - SAML Group: Enter the Object ID or group name received from Azure
  - Role: Choose the corresponding Traceable role
  - Scope: Define whether the role applies globally or to specific apps
5. Click **Add Role**, then **Save**
* * *

## Next stepsDirect link to heading(next-steps)

After setup:
- Users signing in through Azure AD will be assigned roles based on group membership
- You can update or remove group-role mappings at any time

Return to the SAML Configuration topic to continue with the rest of the SAML configuration process.

| [Previous Set Up SAML Group Mapping with Okta](../../../../../web-application-and-api-protection/settings/configuration/teams/saml/set-up-saml-group-mapping-with-okta.md) | [Next Set Up SAML Group Mapping with OneLogin](../../../../../web-application-and-api-protection/settings/configuration/teams/saml/set-up-saml-group-mapping-with-onelogin.md) |

Last updated 1 month ago

Was this helpful?
```
<Attribute Name="http://schemas.microsoft.com/ws/2008/06/identity/claims/groups">
 <AttributeValue>GroupObjectID</AttributeValue>
</Attribute>
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This topic explains how to configure SAML-based Single Sign-On \(SSO\) using Microsoft Entra ID \(formerly Azure Active Directory\) and enable group mapping so Traceable can automatically assign user roles based on Azure group membership.

This guide is intended for Azure AD administrators.