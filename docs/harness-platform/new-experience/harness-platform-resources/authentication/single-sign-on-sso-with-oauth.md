---
title: "single-sign-on-sso-with-oauth"
path: /harness-platform/new-experience/harness-platform-resources/authentication/single-sign-on-sso-with-oauth.md
depth: 4
in_degree: 4
out_degree: 6
images_b64: 0
---
### What you will learn in this topicDirect link to heading(what-you-will-learn-in-this-topic)

By the end of this topic, you will be able to:
- .
- .
- .
- .
* * *

### Before you beginDirect link to heading(before-you-begin)

Before you integrate Harness with OAuth 2.0, ensure you have the following:
- Understanding of [Authentication concepts](../../../../harness-platform/new-experience/harness-platform-resources/authentication/authentication-overview.md).
- Understanding of [Role-based access control \(RBAC\) in Harness](../../../../harness-platform/new-experience/harness-platform-resources/platform-access-control/rbac-in-harness.md).
- Understanding of [OAuth 2.0](https://aaronparecki.com/oauth-2-simplified/).
- A Harness account that is a member of the Administrator User Group with **Create/Edit**, and **Delete** permissions for Authentication Settings. To check the permissions associated with your account, go to .
- An active OAuth 2.0 provider account \(GitHub, Google, Bitbucket, etc.\) that uses the same email address as your Harness account. This is also applicable to all users that you wish to invite to Harness after you enable OAuth 2.0 SSO. For example, if a Harness user is registered with Harness using the email address **JohnOAuth20@outlook.com**, and OAuth SSO is enabled in Harness using Bitbucket as the provider, then the user must also be registered with Bitbucket using **JohnOAuth20@outlook.com**.
- **GitHub users:** If you use GitHub for OAuth 2.0 SSO, you must use your primary email address for your Harness account and login. GitHub supports [primary](https://docs.github.com/en/github/setting-up-and-managing-your-github-user-account/managing-email-preferences/changing-your-primary-email-address) and secondary email addresses:
* * *

### Set up OAuth 2.0 SSODirect link to heading(set-up-oauth-20-sso)

To set up OAuth 2.0 SSO, do the following:
1. Sign in to your Harness account \(that has the relevant permissions to configure Authentication Settings\). For information on Harness RBAC, go to [RBAC in Harness](../../../../harness-platform/new-experience/harness-platform-resources/platform-access-control/rbac-in-harness.md).
2. Select **Account Settings** and select **Users** under **Access Control**.
The **Access Control** page opens.
3. In the **Users** tab, you will see the list of all the **Active Users** and their **Email**.
4. Before you set up SSO, confirm that your users' email addresses registered with Harness are the same email addresses they use to log into the OAuth 2.0 provider you are enabling for Harness SSO.
5. Select **Account Settings** -> **Authentication**.
The **Authentication: Configuration** page appears.
6. If not already enabled, enable **Use Public OAuth Providers**.
7. Enable each public OAuth 2.0 provider you want to use for SSO.
* * *

### Log in with an OAuth 2.0 providerDirect link to heading(log-in-with-an-oauth-20-provider)

The first time you log into Harness using OAuth 2.0 SSO, Harness redirects you to the OAuth 2.0 provider. Authenticate using your OAuth provider credentials. The provider then redirects you back to Harness and logs you in automatically.

For all future logins, if you are already logged into your OAuth 2.0 provider in the same browser as Harness, enter your email address in Harness and log in automatically.

The following example demonstrates the OAuth 2.0 login flow for a user registered in Harness and OAuth provider Google:

**ExampleUser** is registered in Harness with the email address **exampleharnessUser@gmail.com**:

The email address **exampleharnessUser@gmail.com** is also registered with Google:

And Google is enabled as the Harness SSO provider.

**ExampleUser** logs into Harness with the email address **exampleharnessUser@gmail.com**:

When **ExampleUser** selects Google as the authentication provider, Harness redirects the browser to the Google sign-in page:

The user enters the email address **exampleharnessUser@gmail.com** and clicks **Next**. The user then enters the password and clicks **Next**.

Google verifies the email address and password and redirects the browser back to Harness, where **ExampleUser** logs in automatically.

Harness OAuth 2.0 login successful\!

Each time you use the OAuth provider to log into Harness, you must log into the OAuth provider first. This is the standard OAuth process.
* * *

### Restrict email domains for OAuth SSODirect link to heading(restrict-email-domains-for-oauth-sso)

By default, any member invited to Harness by a Harness Administrator can log in using an OAuth 2.0 SSO identity provider that's enabled on Harness. However, you can limit which email domain names can be used to log into Harness.

For example, you might set up Google as a Harness OAuth 2.0 SSO provider, but you want only users who have **example.io** in their \(login\) email address to be able to log in via Google.

To restrict which email domains can access Harness via OAuth, go to .
* * *

### Harness local loginDirect link to heading(harness-local-login)

In the case of lockouts or OAuth downtime, go to .
* * *

### Prevent lockoutsDirect link to heading(prevent-lockouts)

The following steps help you prevent lockouts when setting up SSO in Harness:
- When you enable OAuth 2.0 SSO, use a Harness user account that is a member of the Administrator Group and remain logged in until you have tested SSO using a separate user account. If there is any error, you can disable OAuth 2.0 SSO.
- Ensure that one or more Harness users in the Administrators Group are registered with Harness using the same email address they use to log into the OAuth 2.0 provider you plan to use for SSO. Repeat this test for each enabled OAuth 2.0 provider.

If you accidentally get locked out of Harness, email [support@harness.io](mailto:support@harness.io), call 855-879-7727, or contact [Harness Sales](https://harness.io/company/contact-sales).
* * *

### Set the default experienceDirect link to heading(set-the-default-experience)

For each user to land on the relevant part of the product after login, go to .
* * *

### Related articlesDirect link to heading(related-articles)
- [Two-Factor Authentication](../../../../harness-platform/new-experience/harness-platform-resources/authentication/two-factor-authentication.md) - Add an extra layer of security to your Harness login.
- [Single Sign-On \(SSO\) with SAML](../../../../harness-platform/new-experience/harness-platform-resources/authentication/single-sign-on-saml.md) - Authenticate users with SAML 2.0 identity providers.
- [Single Sign-On \(SSO\) with LDAP](../../../../harness-platform/new-experience/harness-platform-resources/authentication/single-sign-on-sso-with-ldap.md) - Integrate Harness with LDAP directory services for authentication.

| [Previous Single Sign-On \(SSO\) with LDAP](../../../../harness-platform/new-experience/harness-platform-resources/authentication/single-sign-on-sso-with-ldap.md) | [Next Single Sign-On \(SSO\) with OpenID Connect \(OIDC\)](../../../../harness-platform/new-experience/harness-platform-resources/authentication/single-sign-on-sso-with-oidc.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Harness supports Single Sign-On \(SSO\) with OAuth 2.0 identity providers, such as GitHub, Bitbucket, GitLab, LinkedIn, Google, and Microsoft Entra ID. This integration allows you to use an OAuth 2.0 provider to authenticate your Harness Users.

Once you enable OAuth 2.0 SSO, users can log into Harness using their GitHub, Google, or other provider's email address.