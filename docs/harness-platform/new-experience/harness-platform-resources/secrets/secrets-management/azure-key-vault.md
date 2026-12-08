---
title: "azure-key-vault"
path: /harness-platform/new-experience/harness-platform-resources/secrets/secrets-management/azure-key-vault.md
depth: 5
in_degree: 6
out_degree: 10
images_b64: 0
---
### Before you beginDirect link to heading(before-you-begin)

Review the following concepts and prerequisites:
- Go to [Harness Secret Manager Overview](../../../../../harness-platform/new-experience/harness-platform-resources/secrets/secrets-management/harness-secret-manager-overview.md).
- Go to [About Azure Key Vault](https://docs.microsoft.com/en-us/azure/key-vault/general/overview) by Microsoft.
- Go to [Azure Key Vault Basic Concepts](https://docs.microsoft.com/en-us/azure/key-vault/general/basic-concepts).
- Go to [Store authentication credentials](../../../../../harness-platform/new-experience/harness-platform-resources/secrets/secrets-management/store-authentication-credentials.md).
- Make sure you have set up an Azure account.
- Make sure you have **View** and **Create/Edit** permissions for secrets.

### Secret manager overviewDirect link to heading(secret-manager-overview)

For a full overview of how your secrets are used with the Secrets Managers you configure in Harness, go to [Harness Secrets Management Overview](../../../../../harness-platform/new-experience/harness-platform-resources/secrets/secrets-management/harness-secret-manager-overview.md) and [Harness Security FAQs](../../../../../faqs/harness-security-faqs.md).

Here is a visual summary:

### LimitationsDirect link to heading(limitations)

Keep the following limitation in mind when you use Azure Key Vault with Harness:
- Key Vault stores and manages secrets as sequences of octets \(8-bit bytes\), with a maximum size of 25k bytes each. Go to [Azure Key Vault secrets](https://docs.microsoft.com/en-us/azure/key-vault/secrets/about-secrets) to review this limit.

### Create an Azure Reader roleDirect link to heading(create-an-azure-reader-role)

To enable Harness to later fetch your Azure vaults \(in Step 7 below\), you must first set up a **Reader** role in Azure. You can do this two ways:
- Azure portal
- PowerShell command

#### Create a Reader role in AzureDirect link to heading(create-a-reader-role-in-azure)

To create a **Reader** role in the Azure portal UI:

Navigate to Azure's **Subscriptions** page.

Under **Subscription name**, select the subscription where your vaults reside.

Copy and save the **Subscription ID**. You can paste this value into Harness Manager below at Option: Enter Subscription.Select your **Subscription's Access control \(IAM\)** property.

On the resulting **Access control \(IAM\)** page, select **Add a role assignment**.

In the resulting right pane, set the **Role** to **Reader**.

Accept the default value: **Assign access to**: **Azure AD user**, **group, or service principal**.

In the **Select** drop-down, select the name of your Azure App registration.

Select **Save**.

On the **Access control \(IAM\)** page, select the **Role assignments** tab. Make sure your new role now appears under the **Reader** group.

Microsoft Azure's [Manage subscriptions](https://docs.microsoft.com/en-us/azure/cost-management-billing/manage/add-change-subscription-administrator#to-assign-a-user-as-an-administrator) documentation adds details about the above procedure but focuses on the **Administrator** rather than the **Reader** role.

#### Create a Reader role using a PowerShell commandDirect link to heading(create-a-reader-role-using-a-powershell-command)

You can also create a **Reader** role programmatically via this PowerShell command, after gathering the required parameters:

For details and examples, go to Microsoft Azure's [Add or remove role assignments](https://docs.microsoft.com/en-us/azure/role-based-access-control/role-assignments-powershell#application-at-a-subscription-scope) documentation.

#### Required permissions for Azure Key Vault connectorsDirect link to heading(required-permissions-for-azure-key-vault-connectors)

While the **Reader** role enables Harness to list available vaults, it does **not** provide sufficient permissions to **create or update secrets**, which is required during **Test Connection** and certain runtime operations.

To ensure full functionality and a successful Test Connection, you must assign **additional roles** with write access to Key Vault secrets.

**Role**

**Purpose**

**Can List Vaults**

**Can Read Secrets**

**Can Write Secrets**

**Passes Test Connection**

Reader

Lists vaults only

✅

❌

❌

❌

Key Vault Secrets User

Read-only access to secrets

✅ \(with Reader\)

✅

❌

❌

Key Vault Secrets Officer

Read \+ write access to secrets

✅

✅

✅

✅

Key Vault Administrator

Full control \(incl. policies and RBAC\)

✅

✅

✅

✅

**Least-Privilege Option**

For a secure, least-privilege setup:
- Assign **Key Vault Secrets Officer** to your App Registration or Service Principal at the **vault level**.
- The **Reader** role is not required if Secrets Officer is already granted.

**About the Test Connection Behavior**

When you test the connector in Harness, it attempts to create a **temporary dummy secret** \(e.g., `harnessazurevaultvalidation`\) to validate permissions. This requires the `setSecret` action, which is not included in the Reader or Secrets User roles.

If your organization prefers not to assign write permissions:
- You can use a combination of **Key Vault Secrets User** and **Reader** roles.
- In this case, the **connector test will fail**, but Harness will still be able to **read existing secrets** at runtime, and your pipelines can succeed.

**IMPORTANT**

If you choose the read-only approach, it is recommended to validate secret access manually after connector creation.

### Add an Azure Key Vault secret manager in HarnessDirect link to heading(add-an-azure-key-vault-secret-manager-in-harness)

You can add an Azure Key Vault connector in account or org or project .

This topic explains steps to add an Azure Key Vault connector in the project scope.

To add an Azure Key Vault secret manager:
1. In Harness, select your project.
2. Select **Connectors** and then select **New Connector**.
3. In **Secret Managers**, select **Azure Key Vault**.
4. Enter a **Name** for the secret manager.
You can choose to update the **ID** or let it be the same as your secret manager's name. Go to [Entity Identifier Reference](../../../../../harness-platform/new-experience/harness-platform-resources/references/entity-identifier-reference.md) to learn how identifiers are generated.
5. Enter **Description** and **Tags** for your secret manager.
6. Select **Continue**.

### Configure details of the Azure Key Vault connectorDirect link to heading(configure-details-of-the-azure-key-vault-connector)

To configure the details for your Azure Key Vault connector, you can do one of the following:
- Specify credentials
- Use the credentials of a specific delegate

#### Specify credentialsDirect link to heading(specify-credentials)

Complete the following steps to provide credentials directly:
1. Select **Specify credentials here**.
2. Enter **Client ID**, **Tenant ID** corresponding to the fields highlighted below in the Azure UI:
To provide these values:
  - In Microsoft Entra admin center, navigate to the **Identity** > **Applications** > **App registrations** page, then select your App registration. \(For details, go to Microsoft Entra's [Quickstart: Register an application with the Microsoft identity platform](https://docs.microsoft.com/en-us/azure/active-directory/develop/quickstart-v1-add-azure-ad-app).\)
  - Copy the **Application \(client\) ID** for the Azure App registration you are using, and paste it into the Harness dialog's **Client ID** field.
  - Copy the **Directory \(tenant\) ID** of the Microsoft Entra ID where you created your application, and paste it into the Harness dialog's **Tenant ID** field. \(For details, go to Microsoft Azure's [Get values for signing in](https://docs.microsoft.com/en-us/azure/active-directory/develop/howto-create-service-principal-portal#get-values-for-signing-in) topic.\)
3. In **Subscription**, you can optionally enter your Azure Subscription ID \(GUID\).
To find this ID, navigate to Azure's **Subscriptions** page, as outlined above in . From the resulting list of subscriptions, copy the **Subscription ID** beside the subscription that contains your vaults.
If you do not enter a GUID, Harness uses the default subscription for the you've provided above.
4. In **Key**, select **Create or Select a Secret**. For detailed steps on creating a new secret, go to [Add Text Secrets](../../../../../harness-platform/new-experience/harness-platform-resources/secrets/add-use-text-secrets.md).
The secret that you reference here should have the Azure authentication key as the **Secret Value**.
To create and exchange the azure authentication key, follow these steps:
  1. Navigate to Azure's **Certificates & secrets** page. \(For details, go to Microsoft Azure's [Create a new application secret](https://docs.microsoft.com/en-us/azure/azure-resource-manager/resource-group-create-service-principal-portal#get-application-id-and-authentication-key) documentation.\)
  2. In the resulting page's **Client secrets** section, select **New client secret**.
  3. Enter a **Description** and expiration option, then click **Add**.
  4. Find your new key in the **Client secrets** section, and copy its value to your clipboard.
This is your only chance to view this key's value in Azure. Store the value somewhere secure, and keep it on your clipboard.
5. Optional: Deselect **Purge Secrets**.
This option is selected by default and purges deleted secrets instead of soft deleting them. Go to [Purge deleted secret](https://learn.microsoft.com/en-us/rest/api/keyvault/secrets/purge-deleted-secret/purge-deleted-secret) in the Microsoft documentation to understand this behavior.
**Purge Protection Handling**
  - If you have Purge Protection enabled on the Azure side, you must ensure that the `enablePurge` setting is set to `false` in the Azure vault connector. This is crucial because, with Purge Protection enabled in Azure, you will not be able to delete secrets if the `enablePurge` setting is `true`.
  - Purge Protection is a feature in Azure that prevents the permanent deletion of secrets. When enabled, any deletion operation is soft-deleted, and the secret can be recovered within a certain retention period. Setting `enablePurge` to false ensures compatibility with this feature.
6. Select **Continue**.

#### Use the credentials of a specific delegateDirect link to heading(use-the-credentials-of-a-specific-delegate)

Complete the following steps to authenticate using a delegate's credentials:
1. Select **Use the credentials of a specific Harness Delegate \(IAM role, service account, managed identity, etc\)**.
2. In **Subscription**, enter your Azure Subscription ID \(GUID\).
3. In **Environment**, select your environment.
4. In **Authentication**, select one of the following:
  - **System Assigned Managed Identity**: If you select this, you need not provide any Ids.
  - **User Assigned Managed Identity**: If you select this, you need to provide the Application \(client\) Id in **Client Id**.

### Set up delegatesDirect link to heading(set-up-delegates)

In **Delegates Setup**, enter for specific delegates that you want to allow to connect to this Connector. Select **Continue**.

### Set up vaultDirect link to heading(set-up-vault)

Select **Fetch Vault**.

After a slight delay, the **Vault** drop-down list populates with vaults corresponding to your client secret. Select the Vault you want to use.

Select **Save and Continue**.

### Test connectionDirect link to heading(test-connection)

Once the Test Connection succeeds, select **Finish**. You can now see the connector in **Connectors**.

Important: Harness tests connections by generating a fake secret in the Secret Manager or Vault. For the Test Connection to function successfully, make sure you have the Create permission for secrets. The Test Connection fails if you do not have the Create permission. However, Harness still creates the Connector for you. You may use this Connector to read secrets if you have View permissions.

### Create and reference Azure Vault secretsDirect link to heading(creating-and-referencing-azure-vault-secrets)

To create a new Harness text or file secret in Azure Key Vault, do the following:
1. In **Account/Organization/Project Settings**, select **Secrets**.
2. Select New Secret and then select **Text**, **File**, **SSH Credential**, or **WinRM Credential**. For details on creating **SSH Credential** or **WinRM Credential**, go to [Add SSH keys](../../../../../harness-platform/new-experience/harness-platform-resources/secrets/add-use-ssh-secrets.md) or [Add WinRM keys](../../../../../harness-platform/new-experience/harness-platform-resources/secrets/add-winrm-keys.md).
3. In **Secrets Manager**, select the Harness Azure Key Vault connector to use.

#### Text secretsDirect link to heading(text-secrets)

Select **Inline Secret Value** or **Reference Secret**:
- **Inline Secret Value:** Enter the value for the encrypted text. For Azure Key Vault, you can set an expiry date in **Expires on**.
- **Reference Secret:** Enter the *name* of the existing secret in your **Azure Key Vault**, and then select **Test** to test the reference path. You can also specify the secret's version \(for example: `azureSecret/05`\).

For details on text secrets, go to [Add and reference text secrets](../../../../../harness-platform/new-experience/harness-platform-resources/secrets/add-use-text-secrets.md).

#### File secretsDirect link to heading(file-secrets)

For details on file secrets, go to [Add and reference file secrets](../../../../../harness-platform/new-experience/harness-platform-resources/secrets/add-file-secrets.md).

### Reference JSON secretsDirect link to heading(reference-json-secrets)

### TroubleshootingDirect link to heading(troubleshooting)

Review these common issues when adding or using an Azure Key Vault connector:
- **Test connection fails:** Harness tests the connection by creating a temporary dummy secret in the vault. Make sure the App Registration or managed identity has the **Create** permission for secrets, such as the **Key Vault Secrets Officer** or **Key Vault Administrator** role.
- **Harness cannot list or fetch vaults:** Confirm the **Reader** role is assigned to the App Registration or managed identity at the subscription level so the **Vault** dropdown can populate.
- **Secrets cannot be deleted:** If Purge Protection is enabled on the Azure side, make sure the `enablePurge` setting on the connector is set to `false`.

| [Previous Add a HashiCorp Vault secret manager](../../../../../harness-platform/new-experience/harness-platform-resources/secrets/secrets-management/add-hashicorp-vault.md) | [Next Add a custom secret manager](../../../../../harness-platform/new-experience/harness-platform-resources/secrets/secrets-management/custom-secret-manager.md) |

Last updated 1 month ago

Was this helpful?
```bash
New-AzRoleAssignment -ObjectId <object_id> -RoleDefinitionName "Reader" -Scope /subscriptions/<subscription_id>
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

To store and use encrypted secrets \(such as access keys\) and files, you can add an Azure Key Vault Secret Manager.