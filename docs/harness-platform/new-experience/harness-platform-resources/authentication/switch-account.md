---
title: "switch-account"
path: /harness-platform/new-experience/harness-platform-resources/authentication/switch-account.md
depth: 4
in_degree: 2
out_degree: 3
images_b64: 0
---
### What you will learn in this topicDirect link to heading(what-you-will-learn-in-this-topic)

By the end of this topic, you will know how to:
- View which Harness accounts you belong to.
- Switch between accounts and set a default account.
- Determine whether switching requires re-authentication based on the authentication settings of each account.
* * *

### Before you beginDirect link to heading(before-you-begin)

Before you switch accounts, ensure you have the following:
- You belong to at least two Harness accounts. If you only have one account, the **Switch Account** option does not appear.
- You know how each account is set up for authentication \(for example, username and password, OAuth, SAML, or LDAP\). The authentication method determines whether re-authentication is required when you switch accounts.
* * *

### View and switch accountsDirect link to heading(view-and-switch-accounts)

To view and switch between accounts:
1. Select your **User Profile** icon in the bottom-left corner of the Harness UI. The page with basic information appears.
You can also go to **Account Settings** -> **Account Details** to switch between accounts.
2. Select **Switch Account**. Harness displays all the accounts you are a member of.
3. Select the account you want to switch to. Click **Switch**.
4. To set a specific account as your default, select **Set as Default** next to the account name. Click **Continue**.
* * *

### Re-authentication use casesDirect link to heading(re-authentication-use-cases)

When you switch accounts, Harness checks the authentication method configured on the target account. If the target account uses a different authentication method or provider than your current account, Harness prompts you to re-authenticate.

The following table summarizes the behavior for each authentication method:

Current account method

Target account method

Re-authentication required?

Username and Password

Any other method

Yes

Username and Password \+ OAuth

Any method

OAuth \(specific providers\)

Same OAuth provider set

No

Different OAuth provider set

SAML \(specific SSO config\)

Same SAML SSO config

Different SAML SSO config

LDAP \(specific config\)

Same LDAP config

Different LDAP config

Whitelisted domains

2FA at Account scope \+ OAuth
* * *

### Related articlesDirect link to heading(related-articles)
- [Two-factor authentication](../../../../harness-platform/new-experience/harness-platform-resources/authentication/two-factor-authentication.md): Add an extra layer of security to your Harness login.
- [Manage public keys](../../../../harness-platform/new-experience/harness-platform-resources/authentication/manage-public-keys.md): Add and manage GPG and SSH public keys in your Harness profile to verify commit authenticity.

| [Previous Single Sign-On \(SSO\) with OpenID Connect \(OIDC\)](../../../../harness-platform/new-experience/harness-platform-resources/authentication/single-sign-on-sso-with-oidc.md) | [Next Two-factor authentication](../../../../harness-platform/new-experience/harness-platform-resources/authentication/two-factor-authentication.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

If you belong to more than one Harness account, you may need to switch between accounts to manage resources or configure settings in a different account. Instead of signing out and back in, you can switch between accounts directly from the Harness UI. If the target account uses a different authentication method, Harness asks you to re-authenticate to keep access secure.