---
title: "single-sign-on-sso-with-ldap"
path: /harness-platform/new-experience/harness-platform-resources/authentication/single-sign-on-sso-with-ldap.md
depth: 4
in_degree: 4
out_degree: 7
images_b64: 0
---
### What you will learn in this topicDirect link to heading(what-you-will-learn-in-this-topic)

By the end of this topic, you will be able to:
- Add an LDAP provider and configure connection settings.
- Link Harness user groups to LDAP directory groups for automatic user synchronization.
- Enable LDAP SSO method and verify user login.
- Configure sync schedules and delink user groups.
* * *

### Before you beginDirect link to heading(before-you-begin)

Before you integrate your Harness account with an LDAP directory, ensure you have the following:
- **Active Harness delegate**: An active delegate for Harness to communicate with your LDAP server. Go to [Delegate overview](../../../../harness-platform/new-experience/harness-platform-resources/delegates/delegate-overview.md) to install and verify a delegate.
- **LDAP server access**: Access to your LDAP server \(Active Directory or OpenLDAP\) with the hostname, port, and a Bind DN \(distinguished name\) account that has read permissions to the directory.
- **Account administrator permissions**: Account administrator access in Harness to configure SSO providers and manage user groups. Go to [RBAC in Harness](../../../../harness-platform/new-experience/harness-platform-resources/platform-access-control/rbac-in-harness.md) to review roles and permissions.

#### Required portsDirect link to heading(required-ports)

Confirm that the required ports are open and that the LDAP account has the necessary permissions and network access for the Harness delegate to reach your LDAP server on the required ports.

The Harness delegate connects to your LDAP server using the following ports:

Protocol

Port

**HTTPS**

443

**LDAP \(without SSL\)**

389

**Secure LDAP \(LDAPS\)**

636

**SECURE LDAP TRAFFIC**

By default, LDAP transmits traffic without encryption. For Windows Active Directory, you can secure LDAP traffic using SSL/TLS by installing a certificate from a Microsoft certification authority \(CA\) or a non-Microsoft CA.

#### Required permissionsDirect link to heading(required-permissions)

Authentication with an LDAP server uses the [Bind operation](https://ldap.com/the-ldap-bind-operation/), which exchanges credentials between the LDAP client \(Harness delegate\) and your LDAP server. The security semantics of this operation are defined in [RFC 4513](https://www.rfc-editor.org/info/rfc4513).

When you configure Harness with LDAP, you enter a Bind DN \(distinguished name\) for the LDAP directory account used to authenticate. The permissions required depend on your directory service:
- **Windows Active Directory**: By default, all Active Directory users in the Authenticated Users group have read permissions to the entire Active Directory infrastructure. If you have restricted this, assign **Read MemberOf** rights on **User** objects to the account that connects Harness to Active Directory. Go to [Configure User Access Control and Permissions](https://docs.microsoft.com/en-us/windows-server/manage/windows-admin-center/configure/user-access-control) to review Microsoft documentation.
- **OpenLDAP**: The default access control policy allows read access for all clients. If you have changed this default, grant the Authenticated Users entity to the account that connects Harness to OpenLDAP. Go to [Access Control](https://www.openldap.org/doc/admin24/access-control.md) to review OpenLDAP documentation.

#### Test LDAP connectivityDirect link to heading(test-ldap-connectivity)

Before configuring Harness, query your LDAP directory to verify connectivity and discover the correct configuration values. This optional \(but recommended\) step helps you:
- Test network connectivity between the Harness delegate and your LDAP server.
- Identify Base DNs for users and groups.
- Discover attribute names \(email, group membership, and display names\).
- Validate search filters before entering them in Harness.
- Troubleshoot connection failures during setup.

Use one of the following tools to query your directory:
- **Linux/Mac**: `ldapsearch` command-line tool
- **Windows**: [LDAP Admin](http://www.ldapadmin.org/), `dsquery` command-line tool, Active Directory Users and Computers, or [Windows PowerShell](https://docs.microsoft.com/en-us/previous-versions/windows/it-pro/windows-server-2008-R2-and-2008/ee617195(v=technet.10))

**Example queries:**
- The following `ldapsearch` example queries an Active Directory LDAP directory on an AWS EC2 instance and returns LDAP Data Interchange Format \(LDIF\) output:
- The same query using `dsquery` for Active Directory is:
- To query for all users using `dsquery`:
* * *

### Set up LDAP SSO in HarnessDirect link to heading(set-up-ldap-sso-in-harness)

The following diagram shows the high-level setup flow.

To set up Harness SSO with LDAP, complete the following steps:
1. Add LDAP as an SSO provider in Harness. This involves connecting to your LDAP server and defining user and group queries.
2. Link a Harness user group to your LDAP directory for automatic synchronization.
3. Enable LDAP as the SSO provider in Harness.
4. Verify login using a synchronized LDAP user account.

#### Step 1: Add LDAP as SSO providerDirect link to heading(step-1-add-ldap-as-sso-provider)

In this step, you establish a connection from the Harness delegate to your LDAP directory and define how Harness queries for users and groups.

If you experience frequent delegate timeout errors, set the LDAP response timeout to 2 minutes and set the sync interval to the default value of 1 hour.

To add your LDAP directory as a Harness SSO provider, do the following:
1. In your Harness account, go to **Account Settings** -> **Authentication**.
The **Authentication** configuration page appears.
2. Select **LDAP Provider**.
The LDAP Provider settings appear.
3. Enter a name for your LDAP provider in the **Name** field.
4. To synchronize LDAP users into linked Harness user groups, select **Enable Authorization**. Harness synchronizes LDAP users into the user group only when authorization is enabled.
5. Click **Continue**.
The **Connection Settings** page appears.

#### Step 2: Configure connectionDirect link to heading(step-2-configure-connection)

To configure connection settings, do the following:
1. In **Host**, enter the hostname for the LDAP server. Harness uses DNS to resolve the hostname. You can also use the public IP address of the host.
2. In **Port**, enter `389` for standard LDAP. To connect over Secure LDAP \(LDAPS\), enter `636` and enable the **Use SSL** setting.
3. Select **Enable Referrals** if you have referrals configured for your LDAP authentication.
4. In **Max Referral Hops**, enter the number of referral hops.
5. In **Connection Timeout**, enter the timeout in milliseconds. For example, `5000` equals 5 seconds.
6. To disable nested LDAP queries and optimize group sync performance, clear the **Recursive Membership Search** checkbox. Harness then performs a flat group search instead of a nested query.
7. In **Response Time**, enter the response timeout in milliseconds. For example, `5000` equals 5 seconds.
8. In **Bind DN**, enter the distinguished name of the directory object used for the Bind operation. This is typically the administrator user object. For example:
Harness uses this account for all LDAP queries.
9. In **Password**, enter the password associated with the Bind DN account.
10. Select **Test Connection**.
11. After the connection succeeds, select **Continue**.
The **Delegates Setup** page appears.
12. Select **Only use Delegates with all of the following tags** and select the delegate that you have set up earlier.
13. Click **Save and Continue**.
The **User Queries \(Optional\)** page appears.

#### Step 3: Configure a user queryDirect link to heading(step-3-configure-a-user-query)

The user query defines the scope within which Harness searches for users in your LDAP directory. Harness adds the matching users.
1. In the **User Queries \(Optional\)** page, select **New User Query**.
2. In **Base DN**, enter the relative distinguished name \(RDN\) for the Users object in the directory.
If you are logged into the Active Directory server, run `dsquery user` at the command line to see a user distinguished name such as:
The Base DN is the portion after the user common name \(CN\). Typically, enter:
To verify that this Base DN returns the expected user attributes, run:
3. In **Search Filter**, enter the filter for the attribute used to find users in the Base DN. Typically, this is `(objectClass=user)` or `(objectClass=person)`.
To verify the correct filter in `dsquery`, run:
4. In **Name Attribute**, enter the common name attribute for the users in your LDAP directory. Typically, this is `cn`.
To list all attributes for a specific user, run:
5. In **Email Attribute**, enter the LDAP attribute that contains user email addresses. Harness uses email addresses to identify users. Typical values are `userPrincipalName` \(most common\), `email`, or `mail`.
6. In **Group Membership Attribute**, enter `memberOf` to return a list of all groups each user belongs to.
To query group memberships for a specific user \(for example, john.doe\), run:
7. Select **Test**.
8. After the test succeeds, select **Continue**.
The **Group Queries \(Optional\)** page appears.

#### Step 4: Configure a group queryDirect link to heading(step-4-configure-a-group-query)

The group query defines the scope within which Harness searches for user groups in your LDAP directory.
1. In **Base DN**, enter the distinguished name of the LDAP group you want to add. This group should contain the users you defined in the user query.
To list all groups in your LDAP directory, run:
To verify that the group contains the expected members, run:
Typically, set the Base DN to the Users group for a wide search scope. For example:
When you search for LDAP groups later \(while linking group members to Harness\), the search runs within the scope of this Base DN.
2. In **Search Filter**, enter `(objectClass=group)`.
3. In **Name Attribute**, enter `cn`.
4. In **Description Attribute**, enter `description` to sync the LDAP group description.
To view group descriptions in your LDAP directory, run:
5. Select **Test**.
6. After the test succeeds, click **Continue**.
The **LDAP User Sync Schedule** page appears.

#### Step 5: Configure an LDAP user sync scheduleDirect link to heading(step-5-configure-an-ldap-user-sync-schedule)

The default LDAP user synchronization interval is 1 hour. You can customize this interval using a cron expression.

The page displays a tabular breakdown of the cron expression for verification. The **Cron expression** field indicates whether the expression is valid.

**Supported cron format**

The **Cron Expression** field accepts a Quartz CronTrigger string consisting of six or seven subexpressions \(fields\). Unix cron expressions with five subexpressions are not supported.

Sample Quartz expression:

Go to [Cron Expressions](https://docs.oracle.com/cd/E12058_01/doc/doc.1014/e12030/cron_expressions.htm) to review the Oracle documentation on Quartz cron syntax.
1. To configure a synchronization schedule, modify the default cron expression in the **Enter a custom cron expression** field.
2. Click **Save**. Review the LDAP User Sync Schedule and click **Confirm**.
Your new LDAP provider appears in the SSO Providers list.

#### Step 6: Link a Harness user group to LDAPDirect link to heading(step-6-link-a-harness-user-group-to-ldap)

After you configure the LDAP SSO provider, create a Harness user group and link it to your LDAP directory for automatic synchronization.

If you do not enable authorization now, Harness does not synchronize LDAP users into linked user groups periodically, and the manual synchronization option is unavailable. You can enable authorization later.

To link a Harness user group to LDAP, do the following:
1. In your Harness account, go to **Account Settings** -> **Access Control**.
2. Select **User Groups** -> **New User Group**.
3. Enter a name for the user group.
4. Select **Save**.
The user group appears in the User Groups list.
5. Select your user group.
6. Select **Link to SSO Provider Group**.
7. Search for and select your LDAP provider.
8. In **LDAP Group Search Query**, search for your LDAP group.
LDAP group names are case-sensitive. For example, "QA", "Qa", and "qA" each create separate groups in Harness.
9. Select your LDAP group from the list.
10. Select **Save**.
Users added to the LDAP-linked Harness user group are also added as Harness users.
**NOTE**
Synchronization begins immediately but may take a few minutes to complete. Harness synchronizes with the LDAP server at the interval you configured. New users added to your LDAP directory appear in Harness at the next scheduled synchronization.

#### Step 7: Enable LDAP SSO in HarnessDirect link to heading(step-7-enable-ldap-sso-in-harness)

After you link a user group to LDAP, enable LDAP as the SSO method in Harness.

Before you enable LDAP SSO and log out to test, confirm that your LDAP users have the passwords associated with their email addresses. If they do not, they are locked out of Harness. Active Directory stores passwords using non-reversible encryption.

To test safely, add a new user to your LDAP group, record the password, wait for the next LDAP sync interval, and then log in with that user.

Contact Harness Support at [support@harness.io](mailto:support@harness.io) if a lockout occurs.

To enable the LDAP provider, do the following:
1. In your Harness account, go to **Account Settings** -> **Authentication**.
2. Select **Login via LDAP**.
3. In **Verify and Enable LDAP Configuration**, enter your email address and password.
4. Select **Test**.
5. After the test succeeds, select **Enable**.

After you enable LDAP SSO and users in this group log into Harness, Harness verifies their email addresses and passwords against the LDAP provider.

**Single LDAP provider limit**: After you set up and enable LDAP in Harness, you cannot add a second LDAP SSO entry. Harness disables the option to add LDAP in the UI.

**LDAP-provisioned users and SAML**: Users provisioned through LDAP are added at the account scope and receive an email invitation to log into Harness. If SAML is also configured, these users can log in through SAML. Go to [Single sign-on \(SSO\) with SAML](../../../../harness-platform/new-experience/harness-platform-resources/authentication/single-sign-on-saml.md) to review SAML configuration.

After you enable LDAP SSO, users in the linked LDAP group can log into Harness using their LDAP credentials.
* * *

### Synchronize LDAP users manuallyDirect link to heading(synchronize-ldap-users-manually)

Harness provides an option to synchronize LDAP users with a Harness user group on demand. The user group must be linked to the LDAP SSO configuration before you synchronize.

To synchronize LDAP users manually, do the following:
1. In your Harness account, go to **Account Settings** -> **Authentication**.
2. In the **Login via LDAP** section, select the three-dot menu on the LDAP SSO configuration.
3. Select **Synchronize User Groups**.
4. To verify the synchronization, go to **Account Settings** -> **Access Control** -> **User Groups**.
5. Select the user group linked to the LDAP SSO configuration and confirm that the LDAP users appear in the group.
* * *

### Delink a user group from LDAPDirect link to heading(delink-a-user-group-from-ldap)

To delink a Harness user group from its linked LDAP provider, do the following:
1. In your Harness account, go to **Account Settings** -> **Access Control** -> **User Groups**.
2. Select the user group you want to delink.
3. Select **Delink Group**.
The delink confirmation dialog appears.
4. To keep the existing members in the Harness user group, select **Retain all members in the User Group**.
If LDAP SSO is enabled, these users can still log into Harness. If LDAP SSO is disabled, they cannot log in.
5. Select **Save**.

Delinking a user group removes users from the LDAP-linked group but does not delete user accounts from Harness. These users remain in Harness with the following behavior:
- Harness continues to verify their credentials against the LDAP provider at login.
- You can add them to other Harness user groups.
- To delete a user permanently, go to **Account Settings** -> **Access Control** -> **Users** and delete the individual user account.
* * *

### Harness local loginDirect link to heading(harness-local-login)

To prevent lockouts, a user in the Harness Administrators group can use the to log in and update LDAP settings.
* * *

### Related articlesDirect link to heading(related-articles)
- [Authentication overview](../../../../harness-platform/new-experience/harness-platform-resources/authentication/authentication-overview.md) - Review all supported authentication methods in Harness.
- [Single sign-on \(SSO\) with SAML](../../../../harness-platform/new-experience/harness-platform-resources/authentication/single-sign-on-saml.md) - Configure SAML-based SSO for different identity providers such as Okta, Microsoft Entra ID, Keycloak, and OneLogin.
- [Single sign-on \(SSO\) with OAuth](../../../../harness-platform/new-experience/harness-platform-resources/authentication/single-sign-on-sso-with-oauth.md) - Configure OAuth-based SSO with supported providers.
- [Two-factor authentication](../../../../harness-platform/new-experience/harness-platform-resources/authentication/two-factor-authentication.md) - Add an extra layer of security for user logins.

| [Previous Manage public keys](../../../../harness-platform/new-experience/harness-platform-resources/authentication/manage-public-keys.md) | [Next Single Sign-On \(SSO\) with OAuth](../../../../harness-platform/new-experience/harness-platform-resources/authentication/single-sign-on-sso-with-oauth.md) |

Last updated 11 days ago

Was this helpful?
```bash
ldapsearch -h example.com -p 389 -x -b "DC=example,DC=com"
```
```
The output includes the distinguished names, object classes, and canonical names for objects in the directory.
```
```bash
dsquery * -limit 0 >>all-objects.txt
```
```bash
dsquery * -limit 0 -filter "&(objectClass=User)(objectCategory=Person)" -attr * >>all-users.txt
```
```
cn=Administrator,CN=Users,DC=example,DC=com
```
```
CN=John Doe,CN=Users,DC=mycompany,DC=com
```
```
CN=Users,DC=mycompany,DC=com
```
```bash
dsquery user dc=mycompany,dc=com | dsget user -samid -fn -ln -dn
```
```bash
dsquery * -filter "(objectClass=user)"
```
```bash
dsquery * "CN=users,DC=mycompany,DC=com" -filter "(samaccountname=*user_name*)" -attr *
```
```bash
dsquery user -samid john.doe | dsget user -memberof | dsget group -samid
```
```bash
dsquery group -o dn DC=mycompany,DC=com
```
```bash
dsget group "CN=Group_Name,CN=Users,DC=mycompany,DC=com" -members | dsget user -samid -upn -desc
```
```bash
dsquery * -Filter "(objectCategory=group)" -attr sAMAccountName description
```
```
0 0 4 7 ? 2014
| | | | | -------- YEAR (2014)
| | | | ----------- DAY_OF_WEEK (NOT_SPECIFIED)
| | | ------------- MONTH (JULY)
| | --------------- DAY_OF_MONTH (4th)
| ----------------- HOUR (0 - MIDNIGHT LOCAL TIME)
------------------- MINUTE (0)
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Harness supports single sign-on \(SSO\) with [Lightweight Directory Access Protocol \(LDAP\)](https://ldap.com/) implementations, including Active Directory and OpenLDAP. When you integrate your Harness account with an LDAP directory, your LDAP users can log into Harness using their existing LDAP email addresses and passwords.

You can link a Harness user group to your LDAP directory. Harness automatically synchronizes the users and groups. After you enable LDAP SSO, Harness verifies each user's credentials against the LDAP provider at login.