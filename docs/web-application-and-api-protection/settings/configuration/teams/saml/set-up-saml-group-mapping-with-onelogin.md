---
title: "set-up-saml-group-mapping-with-onelogin"
path: /web-application-and-api-protection/settings/configuration/teams/saml/set-up-saml-group-mapping-with-onelogin.md
depth: 5
in_degree: 5
out_degree: 2
images_b64: 0
---
## Before you beginDirect link to heading(before-you-begin)

Ensure you have the following:
- Admin access to your OneLogin account.
- The Traceable app has already been created and assigned in OneLogin.
- User groups are configured, and users are assigned to those groups.
- Admin access to the Traceable UI.
* * *

## Step 1: Add group attribute in OneLoginDirect link to heading(step-1-add-group-attribute-in-onelogin)
1. Log in to your OneLogin Admin portal
2. Navigate to **Applications → Applications**
3. Click the **Traceable** app
4. Go to the **Parameters** tab
5. Click **\+** to add a new field
6. Set:
  - Field name: `groups`
  - Value: Select **Macro** and choose `User Roles` or another field that maps to user group membership
  - Check **Include in SAML assertion**
7. Click **Save**

This ensures the SAML assertion sent to Traceable includes the user's group or role information.
* * *

## Step 2: Test and verify the assertionDirect link to heading(step-2-test-and-verify-the-assertion)
1. Assign users to the Traceable app in OneLogin
2. Use a test user to sign in via OneLogin SSO
3. Use **SAML-tracer** or a SAML debugging tool to inspect the login response
4. Look for:

Note the attribute name and group value for use in Traceable.
* * *

## Step 3: Map groups to roles in TraceableDirect link to heading(step-3-map-groups-to-roles-in-traceable)
1. In the Traceable UI, go to **Configuration > Team**
2. Click the **SAML Config** tab
3. Enter `groups` in the Group Attribute Name field
4. Click **\+ Add Group** and define mappings:
  - SAML Group: Enter values such as `Security Admins` or `Developer`
  - Role: Select the appropriate Traceable role
  - Scope: Define whether the role applies globally or to specific apps
5. Click **Add Role**, then **Save**
* * *

## Next stepsDirect link to heading(next-steps)

After setup:
- Users signing in via OneLogin will receive the correct roles based on their group
- You can update or remove mappings from the Traceable UI at any time

Return to the SAML Configuration topic to continue with the rest of the SAML configuration process.

| [Previous Set up SAML Group Mapping with Azure AD](../../../../../web-application-and-api-protection/settings/configuration/teams/saml/set-up-saml-group-mapping-with-azure-ad.md) | [Next Configure OIDC group mapping](../../../../../web-application-and-api-protection/settings/configuration/teams/oidc-group-mapping.md) |

Last updated 1 month ago

Was this helpful?
```
<Attribute Name="groups">
 <AttributeValue>Security Admins</AttributeValue>
</Attribute>
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This topic explains how to configure SAML-based Single Sign-On \(SSO\) with OneLogin and enable group mapping so Traceable can automatically assign roles based on OneLogin group membership.

This guide is intended for OneLogin administrators.