---
title: "onelogin"
path: /harness-platform/new-experience/harness-platform-resources/authentication/single-sign-on-saml/onelogin.md
depth: 5
in_degree: 4
out_degree: 7
images_b64: 0
---
### What you will learn in this topicDirect link to heading(what-you-will-learn-in-this-topic)

By the end of this topic, you will be able to:
- .
- .
- .
- .
- to automatically create users on first login.
* * *

### Before you beginDirect link to heading(before-you-begin)

Before you configure OneLogin as the SAML identity provider for Harness, ensure you have the following:
- A Harness account with Account Admin permissions.
- An existing OneLogin account with admin access to create and configure applications.
- A in Harness to link to OneLogin.
- Understand .
* * *

### OneLogin authentication on HarnessDirect link to heading(onelogin-authentication-on-harness)

Enabling OneLogin authentication on Harness requires configuration on both Harness and OneLogin.

Use two browser windows or tabs for this process. Open OneLogin in one tab and Harness in the other.

#### Step 1: Obtain SAML endpoint URLDirect link to heading(step-1-obtain-saml-endpoint-url)

To get the SAML Endpoint URL from Harness to configure OneLogin:
1. In Harness, go to **Account Settings** and select **Authentication**.

The Authentication page appears.
1. Click **\+ SAML Provider** \(if you are configuring SAML for the first time\) or **Login via SAML** \(if you have already configured SAML providers\). Select **Add SAML Provider**.
2. In **Name**, enter a name for the SAML SSO Provider. Select **Continue**.
3. Select **OneLogin** under **Select a SAML Provider**. Select **Continue**.

The settings to configure OneLogin setup are displayed.
1. Copy the URL provided under **Enter the SAML Endpoint URL, as your Harness OneLogin application's ACS URL**, to clipboard.

#### Step 2: Add Harness app to OneLoginDirect link to heading(step-2-add-harness-app-to-onelogin)

Add the **Harness** app \(for SaaS setup\) \(or **Harness \(On Prem\)** app for Harness Self-Managed Enterprise Edition setup\) and configure it inside OneLogin so OneLogin knows where to send SAML metadata.
1. Log in to OneLogin. Under the **Applications** tab, click **Applications**.
2. Select **Add App**.
3. Find **Harness** or **Harness \(On Prem\)** based on your setup, and then select it.
4. In **Configuration**, paste this URL into the **SCIM Base URL** field. Skip all other **Application Details** fields, and click **Save**.
5. Navigate to **SSO** tab. At the upper right corner, select **More Actions** and then select **SAML Metadata**. This downloads the .xml authentication file that you'll need to upload to Harness when you .

#### Step 3: Assign users to rolesDirect link to heading(step-3-assign-users-to-roles)

To provide a OneLogin user access to the Harness application to authenticate via SSO:
1. In OneLogin, under **Users** tab, select **Users**.
2. Search for a user that you want to add to Harness. Select the user.
3. The **Users** page appears. Click the **Applications** tab. Click the **\+** button at the upper right to assign an Application.
4. Select the Application, then select **Continue**.
5. Repeat this section for other users \(or groups\) that you want to add to Harness.

#### Step 4: Assign users to groupsDirect link to heading(step-4-assign-users-to-groups)

If you have multiple users requiring OneLogin access, you can \(optionally\) create a group and add multiple users into it. To create a group:
1. In OneLogin, under **Users**, select **Groups**.
2. Select **New Group** on upper right to create a group.
3. Provide a **Name**, select the green check mark. Click **Save**.
4. Under **Users** tab, select **Users** and select the user you want to add to a group. Go to **Authentication** tab and select the group from the dropdown, and select **Save User**.

#### Step 5: Enable OneLogin as a Harness SSO providerDirect link to heading(step-5-enable-onelogin-as-a-harness-sso-provider)

To upload the OneLogin metadata into Harness and activate the SAML connection to complete the authentication setup:

Return to the Harness browser tab you left open in step 5 of .
1. Select **Upload** to upload the .xml file that you obtained from OneLogin.
2. Deselect **Enable Authorization**. Select **Add Entity ID** and enter your custom Entity ID. The default Entity ID is **app.harness.io**. The value you enter here overrides the default Entity ID. Select **Add**.
3. To enable the new provider that you configured, click **Login via SAML** toggle.
1. In the resulting **Enable SAML Provider** dialog, click **Test** to verify the SAML connection you've configured.
2. Once the test is successful, select **Confirm** to finish setting up OneLogin authentication.
* * *

### OneLogin authorization on HarnessDirect link to heading(onelogin-authorization-on-harness)

Once you've enabled on Harness, refer to the below sections to enable authorization between the two platforms to control what users can do inside Harness.

#### Step 1: Assign roles to usersDirect link to heading(step-1-assign-roles-to-users)

Harness' SAML authorization replicates [**OneLogin Roles**](https://onelogin.service-now.com/support?id=kb_article&sys_id=cc2e602a973b2150c90c3b0e6253af3c&kb_category=566ffd6887332910695f0f66cebb3556) as **Harness User Groups**.

**Harness User Groups** is a collection of multiple Harness users. You assign roles and resource groups to a user group, and the permissions and access granted by those assignments are automatically applied to all members of the group. For more information, go to [Manage Harness Groups](../../../../../harness-platform/new-experience/harness-platform-resources/platform-access-control/add-user-groups.md).

Follow the steps below to map these entities:
1. From OneLogin's menu, under **Users** tab, select **Users**.
2. Find and select a user that is assigned to Harness, to assign appropriate OneLogin Roles. Select the **Applications** tab of the user you selected. Select the specific Roles you want to assign to this user. Select **Save User** at the upper right.

Repeat this section for other users to whom you want to assign Roles.

#### Step 2: Define parametersDirect link to heading(step-2-define-parameters)

Before defining parameters, enable provisioning in your OneLogin application. Go to **Applications** → your application → **Provisioning**, and under **Workflows**, select the **Enable provisioning** checkbox.

Once provisioning is enabled, define a parameter to include role information in the SAML assertion so Harness can map users to the correct User Groups.
1. Under **Applications**, select your application.

Your application page appears in OneLogin.
1. Select the **Parameters** tab in your application, then select the `+` button to add a new Parameter.
2. In the resulting **New Field** dialog, assign a **Field name** \(for example **Groups**\).
3. Select **Include in SAML assertion** and **Multi-value parameter**. Then click **Save**.
4. Back on the **Parameters** tab, select your new **Groups** field.
5. In the resulting **Edit Field Groups** dialog, set **Default if no value selected** to **User Roles**. Below that, select **Semicolon Delimited input \(Multi-value output\)**. Click **Save**.
6. Click **Save** again at the **Parameters** page's upper right.

#### Step 3: Sync users in HarnessDirect link to heading(step-3-sync-users-in-harness)

Configure Harness to recognize the OneLogin group and link it to a Harness user group so permissions are inherited on login.
1. In **Account Settings**, select **Authentication**.
2. Click to expand the **Login via SAML** section.
3. You can see the SSO Provider you have set up listed in this section. Select the vertical ellipsis \(**︙**\) next to the SSO Provider you have set up for SSO authentication, and select **Edit**.
4. In the **Edit SAML Provider** dialog, enable **Enable Authorization**. In **Group Attribute Name**, enter the name of the **Field Group** you configured in OneLogin. Click **Save**.
5. Under **Account Settings**, under **Users**, select **User Groups**.
6. Click on the **User Group** that you want to link the SAML SSO Provider to. To create a new user group, go to .
7. Select **Link to SSO Provider Group**.
8. In the **Link to SSO Provider Group** dialog, in **Search SSO Settings**, select the SAML SSO Provider you have set up. In the **Group Name**, enter the name of the **Field Groups** you configured in OneLogin. Click **Save**.

#### Step 4: Test the integrationDirect link to heading(step-4-test-the-integration)

After you've synced Users between OneLogin and Harness, users will be assigned to the designated Harness User Group upon your next login to Harness. To test whether OneLogin authentication and authorization on Harness are fully functional do the following:
1. In Chrome, open an Incognito window, and navigate to Harness.
2. Log into Harness using the email address of a Harness User that is also used in the SAML provider group linked to the Harness User Group.
**Result:** When the user submits their email address in Harness Manager, the user is redirected to the SAML provider to log in.
3. Log into the SAML provider using the same email that the user is registered with, within Harness.
**Result:** Once the user logs in, the user is redirected to Harness and logged into Harness using the SAML credentials.
4. In your Harness account in the other browser window, check the User Group you linked with your SAML provider.
**Result:** The user that logged in is now added to the User Group, receiving the authorization associated with that User Group.

You cannot delete a SAML SSO Provider from Harness that is linked to a Harness Group. You must first remove the link to the SSO Provider from the Group.
* * *

### Just-In-Time \(JIT\) provisioningDirect link to heading(just-in-time-jit-provisioning)

Harness supports SAML configuration . Go to [Just-in-Time \(JIT\) user provisioning](../../../../../harness-platform/new-experience/harness-platform-resources/platform-access-control/provision-use-jit.md) to understand how Harness creates users on first SAML login when JIT is enabled.
* * *

### TroubleshootingDirect link to heading(troubleshooting)

SAML authentication fails with OneLogin

Ensure the SAML Endpoint URL from Harness is pasted into the SCIM Base URL field in OneLogin's Configuration tab. Verify the SAML Metadata XML file has been downloaded from OneLogin's SSO tab and uploaded to Harness.
* * *

### Related articlesDirect link to heading(related-articles)
- [SAML SSO with Okta](../../../../../harness-platform/new-experience/harness-platform-resources/authentication/single-sign-on-saml/okta.md)
- [SAML SSO with Microsoft Entra ID](../../../../../harness-platform/new-experience/harness-platform-resources/authentication/single-sign-on-saml/microsoft-entra-id.md)
- [SAML SSO with Keycloak](../../../../../harness-platform/new-experience/harness-platform-resources/authentication/single-sign-on-saml/keycloak.md)
- [Advanced SAML configuration](../../../../../harness-platform/new-experience/harness-platform-resources/authentication/single-sign-on-saml/advanced-saml-configuration.md)

| [Previous Microsoft Entra ID](../../../../../harness-platform/new-experience/harness-platform-resources/authentication/single-sign-on-saml/microsoft-entra-id.md) | [Next Keycloak](../../../../../harness-platform/new-experience/harness-platform-resources/authentication/single-sign-on-saml/keycloak.md) |

Last updated 1 month ago

Was this helpful?
```
After copying the URL in step 5, keep the tab open, and .
```
```
This configures a new OneLogin provider that you can use to log in to Harness.
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

OneLogin acts as a SAML identity provider for Harness, enabling users to authenticate with their existing OneLogin credentials. When a user attempts to log in to Harness, they are redirected to OneLogin for authentication. After successful authentication, OneLogin sends a signed SAML assertion back to Harness, which validates it and grants access. Optionally, OneLogin can include role information in the SAML assertion through custom parameters, allowing Harness to automatically assign users to corresponding Harness user groups based on their OneLogin roles for role-based access control.

**NOTE**

If you use [Harness Self-Managed Enterprise Edition](../../../../../self-managed-enterprise-edition/new-to-self-managed-enterprise-edition/smp-overview.md), your instance must be accessed via an HTTPS load balancer, otherwise SAML authentication will fail over HTTP.