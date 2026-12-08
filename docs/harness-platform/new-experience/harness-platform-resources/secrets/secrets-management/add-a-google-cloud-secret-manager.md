---
title: "add-a-google-cloud-secret-manager"
path: /harness-platform/new-experience/harness-platform-resources/secrets/secrets-management/add-a-google-cloud-secret-manager.md
depth: 5
in_degree: 3
out_degree: 10
images_b64: 0
---
### Before you beginDirect link to heading(before-you-begin)

You need an understanding of:
- [Harness' key concepts](../../../../../harness-platform/new-experience/in-harness-new-experience/overview.md).
- [Secrets Management](../../../../../harness-platform/new-experience/harness-platform-resources/secrets/secrets-management/harness-secret-manager-overview.md).
- [Storing authentication credentials](../../../../../harness-platform/new-experience/harness-platform-resources/secrets/secrets-management/store-authentication-credentials.md).

### Google Cloud secret manager important notesDirect link to heading(google-cloud-secret-manager-important-notes)

Keep the following limitations and behaviors in mind when you use Google Cloud Secret Manager with Harness:
- Inline secrets saved to GCP Secrets Manager must follow the naming limitations of Google Cloud Secret Manager. Secret names can only contain alphabets, numbers, dashes \(-\), and underscores \(\_\). Google Secret Manager restrictions are subject to change. Go to [Secret Manager](https://cloud.google.com/secret-manager) in the GCP documentation for details.
- The maximum size for encrypted files saved to Google Cloud Secret Manager is 64KiB.
- Inline secrets saved to Google Cloud Secret Manager have a region assignment by default. An automatic assignment is the same as not selecting the **Regions** setting when creating a secret in Google Cloud Secret Manager.
- Harness does not support Google Cloud Secret Manager labels at this time.
- **Versions for reference secrets:**
 - Any modification to the content of a secret stored by Harness in Google Cloud Secret Manager creates a new version of that secret.
 - When you delete a secret present in Google Cloud Secret Manager from Harness, the entire secret is deleted and not just a version.
- You cannot update the name of an inline or referenced secret stored in the Google Cloud Secret Manager using the Harness Secret Manager.
- Harness does not support changing an inline secret to a reference secret or vice versa in Harness.
- **Cross-project access:** A single connector can access secrets across multiple GCP projects. The connector is configured with a default project, but you can optionally specify a different project when creating or referencing secrets. The service account associated with the connector must have appropriate permissions across all target projects. Go to to configure this.

### Google Cloud secret manager permission requirementsDirect link to heading(google-cloud-secret-manager-permission-requirements)

Make sure the following permissions are in place before you add the connector:
- Make sure you have Create/Edit permissions for Secrets.
- Make sure you have **Create/Edit** permissions for connectors.
- The GCP Service Account you use in the **Google Secrets Manager Credentials File** should have the following IAM roles:
 - `roles/secretmanager.admin` or `roles/secretmanager.secretAccessor` and `roles/secretmanager.secretVersionManager`.

Go to [Managing secrets](https://cloud.google.com/secret-manager/docs/access-control) from Google.

### Add a Google Cloud secret managerDirect link to heading(add-a-google-cloud-secret-manager)

This topic assumes you have a Harness Project set up. If not, go to.

You can add a connector from any module in your project, in the Project setup, or in your organization or account resources.

This topic explains the steps to add a Google Cloud Secrets Manager to the account .
1. In your Harness Account, select **Account Settings**.
2. Select **Account Resources**.
3. Select **Connectors** and then select **New Connector**.
4. In **Secret Managers**, select **GCP Secrets Manager**. The GCP Secrets Manager settings appear.

### Add overviewDirect link to heading(add-overview)

Provide the basic details for your secret manager:
1. In **Name**, enter a name for your secret manager.
2. You can choose to update the **Id** or let it be the same as your secret manager's name. Go to [Entity Identifier Reference](../../../../../harness-platform/new-experience/harness-platform-resources/references/entity-identifier-reference.md) to learn how identifiers are generated.
3. Enter the **Description** for your secret manager.
4. Enter **Tags** for your secret manager.
5. Click **Continue**.

### Configure detailsDirect link to heading(configure-details)

Select one of the following options to configure details for the Google cloud secret manager:
- **Specify credentials here**
- **Use the credentials of a specific Harness Delegate \(IAM role, service account, etc\)**

#### Specify credentials hereDirect link to heading(specify-credentials-here)

**Attach a Google Secret Manager credentials file**

You must export your Google Cloud service account key and add it as an [Encrypted File Secret](../../../../../harness-platform/new-experience/harness-platform-resources/secrets/add-file-secrets.md) in Harness.
1. In the Google Cloud console, select **IAM & admin** > **Service account**.
2. Scroll to the service account you want to use. If no service account is present, create one.
3. Grant this service account the Google Cloud Secret Manager permissions needed. To do this, edit the service account and select **Permissions**. Click **Roles**, and then add the roles needed. Go to [Managing secrets](https://cloud.google.com/secret-manager/docs/access-control) in the Google Cloud documentation.
4. Open your service account's Actions ⋮ menu, then select **Create key**.
5. In the resulting **Create private key** dialog, select the **JSON** option, create the key, and download it to your computer.
6. Go back to Harness.
7. In **Google Secrets Manager Credentials File**, select the encrypted file you just added in Harness.
You can also create a new [File Secret](../../../../../harness-platform/new-experience/harness-platform-resources/secrets/add-file-secrets.md) here and add the Google Cloud service account key that you downloaded.
8. Click **Continue**.

#### Use the credentials of a specific Harness Delegate \(IAM role, service account, etc\)Direct link to heading(use-the-credentials-of-a-specific-harness-delegate-iam-role-service-account-etc)

If you select this option, Harness will authenticate using the IAM role assigned to the specific delegate you select. This would be the Application Default Credentials.

Go to [Application Default Credentials](https://cloud.google.com/docs/authentication/application-default-credentials) to review this authentication method.

You can select a delegate using a Delegate Selector.

Click **Continue**.

#### OIDC - OpenID ConnectDirect link to heading(oidc-openid-connect)

This option uses OpenID Connect \(OIDC\) to authenticate. This option is commonly used for secure identity federation across different applications or cloud platforms, enabling seamless authentication and access management.

After selecting OIDC, choose the connectivity mode based on your requirement, either via a delegate or the Harness platform.

Click **Continue** to proceed.

### Step 4: set up delegatesDirect link to heading(step-4-setup-delegates)

Choose which delegates can connect using this connector:
1. In **Delegates Setup**, enter for specific delegates that you want to allow to connect to this connector.
2. Click **Save and** **Continue**.

### Step 5: test connectionDirect link to heading(step-5-test-connection)

Once the Test Connection succeeds, select **Finish**. You can now see the connector in **Connectors**.

### Add an inline secret to the GCP Secrets ManagerDirect link to heading(add-an-inline-secret-to-the-gcp-secrets-manager)

Let us add an inline text secret to the GCP Secrets Manager we just created.
1. In your Harness account, select **Account Settings**.
2. Select **Account Resources** and then select **Secrets**.
3. Select **New Secret**, and then select **Text**. The **Add new Encrypted Text** settings appear.
4. Select the GCP Secrets Manager you just created.
5. Enter a **Name** for your secret.
6. The default selection is **Inline Secret Value**.
7. Enter the **Secret Value**.
8. \(Optional\) In **Project**, select the GCP project where this secret should be created.
  - The dropdown lists all GCP projects that the connector's service account has access to.
  - If left blank, the secret is created in the default project associated with the connector.
  - Go to to configure cross-project access.
9. Select **Configure Region** to add the region\(s\) for your secret.
10. Select **Save**.

### Add a secret reference to the GCP Secrets ManagerDirect link to heading(add-a-secret-reference-to-the-gcp-secrets-manager)

Let us add a secret reference to the GCP Secrets Manager we just created.
1. In your Harness account, select **Account Settings**.
2. Select **Account Resources** and then select **Secrets**.
3. Select **New Secret** and then select **Text**. The **Add new Encrypted Text** settings appear.
4. Select the GCP Secrets Manager you just created.
5. Enter a **Name** for your secret.
6. Select **Reference Secret**.
7. Enter your secret identifier in **Reference Secret Identifier**.
8. \(Optional\) In **Project**, select the GCP project that contains the referenced secret.
  - The dropdown lists all GCP projects that the connector's service account has access to.
  - If left blank, Harness retrieves the secret from the default project associated with the connector.
  - Go to to configure cross-project access.
9. In **Version**, enter the version of your secret that you want to reference. You can either enter a version number like `1`, `2`, or enter `latest` to reference the latest version.
10. Click **Save**.

### Add an encrypted file secret to the GCP Secrets ManagerDirect link to heading(add-an-encrypted-file-secret-to-the-gcp-secrets-manager)

Let us add an encrypted file secret to the GCP Secrets Manager we just created.
1. In your Harness account, select **Account Settings**.
2. Select **Account Resources** and then select **Secrets**.
3. Select **New Secret** and then select **File**. The **Add new Encrypted File** settings appear.
4. Select the GCP Secrets Manager you just created.
5. Enter a **Name** for your secret.
6. In **Select File**, browse, and select your file.
7. \(Optional\) In **Project**, select the GCP project where this encrypted file should be stored.
  - The dropdown lists all GCP projects that the connector's service account has access to.
  - If left blank, the file is stored in the default project associated with the connector.
  - Go to to configure cross-project access.
8. Select **Configure Region** to add the region\(s\) for your secret.
9. Click **Save**.

### Enable cross-project accessDirect link to heading(enable-cross-project-access)

Cross-project access is supported in Harness Delegate version **26.01.88200** or later.

The **Project** dropdown in the Harness secret creation and edit flow is behind the feature flag `PL_GCPSM_OIDC_CONNECTOR_CROSS_PROJECT_ACCESS`. Contact [Harness Support](mailto:support@harness.io) to enable the feature. The `<+secrets.getValue()>` expression format that includes a GCP project is not gated by this flag.

You can use one Google Secret Manager connector to access secrets across multiple GCP projects, eliminating the need to create separate connectors for each project. This feature works with all authentication methods: service account credentials, Harness Delegate credentials, and OIDC.

#### How it worksDirect link to heading(how-it-works)

**Connector Configuration:**
- Every Google Secret Manager connector is associated with a default GCP project.
- This project is determined either directly from user input or indirectly from the authentication credentials provided \(service account key, delegate IAM role, or OIDC configuration\).
- The connector configuration itself does not change with this feature.

**Secret-Level Project Selection:**
- When creating or referencing secrets \(inline text, reference, or encrypted file\), you can optionally specify a **Project** field.
- If you specify a project, Harness creates or retrieves the secret from that GCP project.
- If you leave the project field blank, Harness uses the connector's default project.

**Project Selection Dropdown:**

To get the list of projects in the secret create/edit flow, [Cloud Resource Manager API](https://docs.cloud.google.com/resource-manager/reference/rest) should be enabled for the project where the service account is located.
- The project dropdown is dynamically populated with only the GCP projects that the connector's service account has access to.
- Only projects where the service account has the required Secret Manager permissions are displayed in the dropdown.

#### PrerequisitesDirect link to heading(prerequisites)

The GCP service account associated with your connector must have the required IAM permissions across all projects you want to access:
- `roles/secretmanager.admin` or
- `roles/secretmanager.secretAccessor` and `roles/secretmanager.secretVersionManager`

Ensure these permissions are granted in each target GCP project.

#### Manage secrets across projectsDirect link to heading(manage-secrets-across-projects)

**Creating new secrets:**
1. When creating an inline secret, reference secret, or encrypted file secret, you will see an optional **Project** field.
2. Select a project from the dropdown to create the secret in that specific GCP project.
3. If no project is selected, the secret is created in the connector's default project.

**Editing existing secrets:**
- **Secrets created before cross-project access was available:** When you edit these secrets, the **Project** dropdown appears with no project selected. The secret continues to use the connector's default project unless you explicitly select a different project.
- **Secrets created with a project specified:** When you edit these secrets, the currently selected project is displayed. You can change the project if needed.

**Changing a secret's project:** If you change a secret's project from Project A to Project B and save:
- Harness tries to create a new secret in Project B's Google Secret Manager with the given name.
- The original secret in Project A remains unchanged and is not deleted.
- This is the same behavior as changing the connector itself.

#### Example use caseDirect link to heading(example-use-case)

A large organization with multiple GCP projects \(e.g., `dev-project-123`, `staging-project-456`, `prod-project-789`\) can:
1. Create a single Google Secret Manager connector with OIDC authentication.
2. Ensure the OIDC service account has Secret Manager permissions across all three projects.
3. When creating secrets in Harness:
  - Select `dev-project-123` for development secrets.
  - Select `staging-project-456` for staging secrets.
  - Select `prod-project-789` for production secrets.
4. All secrets are managed through one connector instead of maintaining three separate connectors.

This approach significantly reduces connector sprawl and simplifies secret management for organizations with many GCP projects.

#### Reference cross-project secrets in expressionsDirect link to heading(reference-cross-project-secrets-in-expressions)

You can also target a specific GCP project directly in a `<+secrets.getValue()>` expression, without pre-creating the secret in Harness. Name the project between the connector identifier and the secret name, and always include the version:

A cross-project expression such as this one requires Harness Delegate version **26.01.88200** or later, along with the IAM permissions listed above. Expressions that resolve against the connector default project do not name a project, and carry no delegate version requirement of their own.

No expression format is gated by the `PL_GCPSM_OIDC_CONNECTOR_CROSS_PROJECT_ACCESS` feature flag. That flag controls only the **Project** dropdown in the secret creation and edit flow.

Go to to review all supported formats and connector scope prefixes.

### Reference JSON secretsDirect link to heading(reference-json-secrets)

### TroubleshootingDirect link to heading(troubleshooting)

Review these common issues when adding or using a Google Cloud Secret Manager connector:
- **Test connection fails:** Verify that the service account key file you attached is still valid and that the service account has the required Secret Manager IAM roles.
- **Secret creation fails with a permission error:** Confirm the service account, delegate IAM role, or OIDC identity has `roles/secretmanager.admin`, or both `roles/secretmanager.secretAccessor` and `roles/secretmanager.secretVersionManager`, on the target GCP project.
- **Project dropdown is empty or missing a project:** Make sure the Cloud Resource Manager API is enabled for the project where the service account is located, and that the service account has access to the expected projects.
- **Cross-project access does not work as expected:** Confirm your Harness Delegate is on version 26.01.88200 or later, and that the `PL_GCPSM_OIDC_CONNECTOR_CROSS_PROJECT_ACCESS` feature flag is enabled for the **Project** dropdown.

### See alsoDirect link to heading(see-also)

These related secret manager topics cover other supported providers:
- [Add Google KMS as a Harness Secret Manager](../../../../../harness-platform/new-experience/harness-platform-resources/secrets/secrets-management/add-google-kms-secrets-manager.md)
- [Add an AWS KMS Secret Manager](../../../../../harness-platform/new-experience/harness-platform-resources/secrets/secrets-management/add-an-aws-kms-secrets-manager.md)
- [Add an AWS Secret Manager](../../../../../harness-platform/new-experience/harness-platform-resources/secrets/secrets-management/add-an-aws-secret-manager.md)
- [Add an Azure Key Vault Secret Manager](../../../../../harness-platform/new-experience/harness-platform-resources/secrets/secrets-management/azure-key-vault.md)
- [Add a HashiCorp Vault Secret Manager](../../../../../harness-platform/new-experience/harness-platform-resources/secrets/secrets-management/add-hashicorp-vault.md)

| [Previous Add an AWS KMS secret manager](../../../../../harness-platform/new-experience/harness-platform-resources/secrets/secrets-management/add-an-aws-kms-secrets-manager.md) | [Next Add Google KMS as a Harness secret manager](../../../../../harness-platform/new-experience/harness-platform-resources/secrets/secrets-management/add-google-kms-secrets-manager.md) |

Last updated 5 days ago

Was this helpful?
```
<+secrets.getValue("gcpsecretsmanager://exampleGCP/my-gcp-project/example/latest")>
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

You can link your Google Cloud Secret Manager to Harness and use it to store any sensitive data you use in Harness, including secrets.

Harness also supports [Google KMS as a secrets manager](../../../../../harness-platform/new-experience/harness-platform-resources/secrets/secrets-management/add-google-kms-secrets-manager.md). This topic explains how to add a GCP Secrets Manager in Harness.