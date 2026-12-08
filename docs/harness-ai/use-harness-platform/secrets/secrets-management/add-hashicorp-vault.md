---
title: "add-hashicorp-vault"
path: /harness-ai/use-harness-platform/secrets/secrets-management/add-hashicorp-vault.md
depth: 4
in_degree: 10
out_degree: 10
images_b64: 0
---
## Before you beginDirect link to heading(before-you-begin)

Review the following resources before you add a HashiCorp Vault secret manager.
- [Harness' key concepts](../../../../harness-ai/new-to-harness-platform/overview.md)
- [Harness Secret Manager Overview](../../../../harness-ai/use-harness-platform/secrets/secrets-management/harness-secret-manager-overview.md)
- [Store authentication credentials](../../../../harness-ai/use-harness-platform/secrets/secrets-management/store-authentication-credentials.md)
- Make sure that the Harness Delegate can connect to the Vault URL.
- Make sure you have View and Create/Edit permissions for secrets.
* * *

## Add the secret managerDirect link to heading(add-the-secret-manager)

### Add a secret managerDirect link to heading(add-a-secret-manager)

This topic assumes that you already have a Harness Project set up. If you don’t have one yet, go to for step-by-step instructions.

You can create a Connector at the **Project**, **Organization**, or **Account** scope, depending on your access and sharing requirements.

To add a Connector:
1. Navigate to the appropriate scope:
  - **Project Setup** \(for project-level connectors\)
  - **Organization Resources** \(for organization-level connectors\)
  - **Account Resources** \(for account-level connectors\)
2. Select **Connectors**. Click **New Connector** \(or **Connector**, depending on the UI version\).
3. From the list of connector types, choose **Secret Managers**.
4. Select **HashiCorp Vault**.
The **HashiCorp Vault Secret Manager** configuration page opens, where you can enter the required connection and authentication details.

Click to view full size image
* * *

### OverviewDirect link to heading(overview)

Provide the following details for your secret manager.
1. Enter a **Name** for the secret manager.
2. \(Optional\) Modify the **ID**, or leave it the same as the name. Go to [Entity Identifier Reference](../../../../harness-ai/use-harness-platform/references/entity-identifier-reference.md) to learn about entity identifier rules.
3. Enter a **Description** for the secret manager.
4. Add **Tags**, if required.
5. Select **Save and Continue**.
* * *

### Configure the authentication typeDirect link to heading(configure-the-authentication-type)

Complete the following steps to configure the authentication type.
1. On the **Vault Details** page, Enter the **Vault URL**.
2. Enter the **Base Secret Path**. The Base Secret Path is used when writing secrets to Vault. When reading secrets, Harness uses the complete secret path.
Go to the official [Vault documentation](https://www.vaultproject.io/docs/index.md) to review Vault configuration options.
3. Select the **Authentication Type**.

Click to view full size image
**Option: App Role**
**Enable Cache for App Role Token**
**Example of Token Caching Refresh**
**Additional Information**
**Permissions**
**Custom Authentication Path for AppRole Login**
**FEATURE AVAILABILITY**
This feature is supported on delegate version `837xx` and above.
The `appRoleLogin` method now supports a custom authentication path, utilizing it if provided, or defaulting to the standard `approle` endpoint if not specified.

Click to view full size image
For example, the custom AppRole path can be set as `<customPath>`, providing greater flexibility in configuring the authentication mechanism. This feature is particularly useful in scenarios where the default authentication path requires customization.
Ensure that the custom AppRole path you configure exists in your HashiCorp Vault. This step is necessary for the authentication to succeed using the custom path.
**Option: Token**
For Harness, the **Token** option requires [periodic tokens](https://www.vaultproject.io/docs/concepts/tokens#periodic-tokens) \(tokens that have renewal options\). To create a periodic token, make sure to specify a period in the token creation command:
Next, use the newly generated token in Harness. To do this, complete the following steps:
  - Select **Create or Select a Secret**.

Click to view full size image
  - On the **Secret Settings** page, either **create a new** [**Secret**](../../../../harness-ai/use-harness-platform/secrets/add-use-text-secrets.md) or **select an existing secret**; if creating a new secret, enter the generated token in the **Secret Value** field.

Click to view full size image
For detailed steps on creating a secret, go to [Add and reference text secrets](../../../../harness-ai/use-harness-platform/secrets/add-use-text-secrets.md). If you have already created a secret containing the token, select it from the list as shown below.

Click to view full size image
  - Select **Apply**. If you want to verify the renewal manually, use the command:
**Option: Vault Agent**
This option enables the Harness Vault Secret Manager to authenticate with the Auto-Auth functionality of the [Vault Agent](https://www.vaultproject.io/docs/agent/autoauth).
To authenticate with Vault Agent, make sure you have configured it on the required environment, with entries for **method** and **sinks**. Go to [Vault Agent](https://www.vaultproject.io/docs/agent) to configure Auto-Auth for the Vault Agent.
In the **Sink Path** field, enter any sink path you have in your Vault Agent Configuration. This is the path of the encrypted file with tokens. The specified delegate reads this file through file protocol \(file://\).

Click to view full size image
**Option: AWS Auth**
This option provides an automated mechanism to retrieve a Vault token for IAM principals and AWS EC2 instances. With this method, you do not need to manually install or supply security-sensitive credentials such as tokens, usernames, or passwords.
In the AWS Auth method, there are two authentication types:
  - IAM
  - EC2
Harness recommends using the IAM technique for authentication since it is more versatile and complies with standard practices.
To authenticate with AWS Auth, make sure you have configured the vault with entries for **Header**, **Role**, and **Region**. Go to [AWS Auth Method](https://www.vaultproject.io/docs/auth/aws#iam-auth-method) in the Vault documentation to configure AWS Auth.
You must add the **Server ID Header** from Vault as a [Harness Encrypted Text Secret](../../../../harness-ai/use-harness-platform/secrets/add-use-text-secrets.md) and select it for **Server Id Header** in Harness.

Click to view full size image
In **Role**, enter the role you have configured in the Vault.

Click to view full size image
In **Region**, enter the AWS Region for the Secret Manager.
**Option: Kubernetes Auth**
This option uses a Kubernetes Service Account Token to authenticate with Vault. With this method of authentication, you can easily add a Vault token into a Kubernetes pod.
To authenticate with Kubernetes Auth, make sure you have created a role in the vault inside `auth/kubernetes/role`. This role authorizes the "vault-auth" service account in the default namespace and it gives it the default policy. This is also where you will find the **service account name** and **namespace** that will be used to access the vault endpoint.

Click to view full size image
*Go to* [*Kubernetes Auth Configuration*](https://www.vaultproject.io/docs/auth/kubernetes#configuration) *in the Vault documentation to configure Kubernetes authentication.*
In **Role Name**, enter the role you have configured in the Vault.

Click to view full size image
In **Service Account Token Path** enter the JSON Web Token \(JWT\) path. This is the path where the JWT token is mounted. The default path of this token is `/var/run/secrets/kubernetes.io/serviceaccount/token`.
*Go to* [*Service Account Tokens*](https://kubernetes.io/docs/reference/access-authn-authz/authentication/#service-account-tokens) *in the Kubernetes documentation to review service account token paths.*
**Option: JWT/OIDC Auth**
**FEATURE AVAILABILITY**
This feature is supported with [Delegate version](../../../../release-notes/platform/delegate.md): 25.02.85100 and above.
JWT/OIDC authentication allows you to authenticate with HashiCorp Vault using JWT token in just a few steps.

Harness can issue the JWT from one of two issuers.

Issuer

URL

Use it when

Per-account issuer

`https://<HOSTNAME>/ng/api/oidc/account/<ACCOUNT_ID>`

You use JWT/OIDC with Vault today, or you do not need HarnessID. The steps below use it

HarnessID

`https://id.harness.io/workload`

You want keys held in a KMS, per-token IDs, or Vault roles for one stage or step. Harness SaaS only. Go to

Go to [Choose an approach](../../../../harness-ai/use-harness-platform/harness-id/choose-an-approach.md) to compare them.
* * *

### Steps to enable Vault authenticationDirect link to heading(steps-to-enable-vault-authentication)

Complete the following steps to enable JWT/OIDC authentication with Vault.
1. **Enable the JWT authentication method** on custom path:
Enable any custom path with `<YOUR_PATH>`. For example, we have used `harness/jwt` below.
2. **Configure the JWT authentication method**:
  - Set the OIDC discovery URL or manually specify the JWT issuer with `https://app.harness.io/ng/api/oidc/account/<YOUR_ACCOUNT_ID/>`. Harness exposes endpoints with discovery url for publishing the OpenID configuration and RSA public key.
`bound_issuer` is same as `oidc_discovery_url` i.e., `https://app.harness.io/ng/api/oidc/account/<YOUR_ACCOUNT_ID/>`

Click to view full size image
3. **Verify JWT Configuration**:
After setting the OIDC discovery URL or manually specifying the JWT issuer, you can verify the configuration by running the following command:
This will return the current configuration, showing details like `bound_issuer`, `oidc_discovery_url`, and other settings.
4. **Create a Role for JWT Authentication**:
Create a role that maps JWT claims to Vault policies. Define this role in a file, such as `role-config.json`. Here is an example of how to configure it:
  - **bound\_audiences**: Set this to the audience \(`aud`\) in the JWT claims, matching the JWT authentication mount path \(`harness/jwt`\).
  - **bound\_claims**: Specify the claims you want to validate \(e.g., `sub`, `iss`, `account_id`\).
  - **policies**: Define the policies associated with the client token.
  - **ttl**: Set the time-to-live for the generated token.
  - **role\_type**: Roles allow you to group configuration settings together to simplify plugin management. Set this to `jwt`.
Example `role-config.json`:
With the per-account issuer, the **sub** field can have the following format, depending on the scope of the authentication method configured in Harness:
With HarnessID, go to .
* * *

### Set JWT auth role\(s\) and associated contextDirect link to heading(set-jwt-auth-roles-and-associated-context)

The Granular claims for Vault feature is in Limited GA and requires enablement. [View all early access features.](../../../../release-notes/features.md)

To configure JWT authentication with Vault, you can add one or more roles. Each role specifies how incoming JWTs are validated and which claims must be present.

Roles can be used in different contexts based on your configuration, as shown below:
1. **General Context** – This Vault role is used to validate JWTs in non-pipeline scenarios, such as testing the connector or manually creating secrets.
2. **Pipeline Context** – This role is used when the JWT contains pipeline-related claims \(for example, `pipeline_id` or `environment_id`\). It applies only during pipeline executions.

Click to view full size image

You can also customize the claims to suit your specific use case. For example, you might want to validate a JWT based on a that is specific to your organization. In this case, you can add the custom claim to the `bound_claims` object as shown below.
* * *

### OIDC claims with the per-account issuerDirect link to heading(oidc-claims-supported-in-harness-for-hashicorp-vault)

For HarnessID tokens, go to .

**Trusted Claims:**
- Harness validates the following claims internally to determine if the principal has the required permissions. When configuring trust on the Cloud Provider side, only these specific claims and their exact values should be accepted. Any claims outside this list must be rejected to avoid unauthorized access.
 - `account_id`
 - `organization_id`
 - `project_id`
 - `pipeline_id`
- The following claims are validated for existence in Harness, but do not include an access check:
 - `environment_id`
 - `connector_id`
 - `service_id`

**Non-Trusted Claims**
- The following claims are considered non-trusted. They are not validated for existence or access control and are used for informational context only:
 - `environment_type`
 - `connector_name`
 - `service_name`
 - `triggered_by_name`
 - `trigger_by_email`
 - `stage_type`
 - `step_type`

**Custom Parameters**

Here are the custom parameters for the Hashicorp Vault \(OIDC JWT\):
- **account\_id**: The account id of your Harness account.
- **account\_name**: The name of your Harness account.
- **organization\_id**: The organization id of your Harness organization.
- **project\_id**: The project id of your Harness project.
- **pipeline\_id**: The pipeline identifier.
- **environment\_id**: The environment identifier.
- **environment\_type**: The type of the environment \(for example, Production, Pre-Production\).
- **triggered\_by\_name**: The name of the user who triggered the pipeline.
- **trigger\_by\_email**: The email address of the user who triggered the pipeline.
- **stage\_type**: The type of stage being executed in the pipeline.
- **step\_type**: The type of step being executed within the stage.
- **connector\_id**: The identifier of the connector used in the execution.
- **connector\_name**: The name of the connector used in the execution.
- **service\_id**: The service identifier associated with the pipeline execution.
- **service\_name**: The name of the service associated with the pipeline execution.

**Apply and verify the Role Configuration:**

Use the following command to create the role in Vault:

To ensure that the role was created successfully, run the following command:

**Configure in HashiCorp Vault in Harness**



Click to view full size image
- **Configure directly through Harness, without using a delegate**:
In this step, the customer needs to whitelist the Harness Platform IPs to enable connectivity to Vault.
After setting up your Vault URL, Authentication, Path, and Role, choose the connectivity mode: either using a delegate or without a delegate. For now, we will use the **"Connect through Harness Platform"** option, as shown in the image below.
Next, set up the engine by either auto-fetching or manually configuring it. Finally, the system will check the connection. Click "Finish" to complete the setup.

Click to view full size image
- **Configure directly through Harness Delegate**:
Repeat the steps by configuring Vault URL, Authentication, Path and role, choose **"Connect through Harness Delegate"** option in connectivity mode.
Next, set up the engine \(auto-fetch or manual\). Once the connection is verified, click "Finish" to complete the setup.

Click to view full size image
* * *

### Use HarnessIDDirect link to heading(use-harnessid)

The HarnessID for connectors feature is in Limited GA and requires enablement. [View all early access features.](../../../../release-notes/features.md)

The Pipeline identities feature is in Limited GA and requires enablement. [View all early access features.](../../../../release-notes/features.md)

With HarnessID, Harness gets the connector's JWT from `https://id.harness.io/workload`. You set up the Vault side differently from the per-account issuer. The connector fields in Harness stay the same.

**Minimum delegate version**

HarnessID for Vault connectors requires Harness Delegate version 26.11.90402 or later. Upgrade the delegates your Vault connectors use before your account moves to HarnessID.

**Before you begin**
- Your account is on Harness SaaS. HarnessID for workloads does not support Self-Managed Enterprise Edition.
- Vault can reach `https://id.harness.io/workload`.
- Once your account moves to HarnessID, every Vault connector in the account gets its tokens from HarnessID. If a connector already uses the per-account issuer, follow instead.
- Optional: to give pipelines their own Vault role, also request granular claims for Vault. Go to .

**1. Enable and configure the JWT auth method**

**2. Create a role**

The token's audience is the mount path, here `harness/jwt`. Its subject is the connector's scope: `account/<ACCOUNT_ID>`, `account/<ACCOUNT_ID>:org/<ORG_ID>`, or `account/<ACCOUNT_ID>:org/<ORG_ID>:project/<PROJECT_ID>`.

To limit the role to one project, set `sub` to `account/<ACCOUNT_ID>:org/<ORG_ID>:project/<PROJECT_ID>`.

HarnessID uses the same issuer for every Harness account. Keep the `account_id` binding in every role. A role that binds only `aud` or `connector_id` accepts tokens from other Harness accounts.

**3. Configure the connector**

Use the same connector fields as for the per-account issuer: **JWT Auth Path** `harness/jwt` and **JWT Auth Role** `harness-vault`. Then select **Test connection**.

**Claims in the HarnessID token**

Every token carries:

Claim

Value

`iss`

`sub`

The connector's scope, as in step 2

`aud`

The JWT auth mount path

`account_id`, `organization_id`, `project_id`

The connector's scope. Organization and project appear when the connector has them

`connector_id`, `connector_type`

The connector and its type \(`VAULT`\)

`cloud_provider`

`VAULT`

`iat`, `nbf`, `exp`, `jti`

Issued at, not before, expiry \(one hour after issue\) and a unique token ID

When a pipeline reads the secret, the token also carries:

`pipeline_id`

The pipeline

`stage_id`, `stage_type`

The stage and its type

`step_id`, `step_type`

The step and its type

`triggered_by`

Email of the user who ran the pipeline

`environment_id`, `environment_type`, `service_id`

The environment, its type and the service. Deploy stages only

**Test connection** and secret reads outside a pipeline send a token without these claims.

### Use pipeline claims with HarnessIDDirect link to heading(use-pipeline-claims-with-harnessid)

Keep pipeline claims out of the role in **JWT Auth Role**. Harness uses that role for **Test connection** too, and those tokens carry no pipeline claims, so the test would fail.

To bind pipeline claims, create a second role, for example with `"stage_id": "deploy_prod"` added to `bound_claims`. Keep the `account_id` binding. Then:
1. Request access to granular claims for Vault in . The connector form shows the granular role field only when it is on.
2. On the connector, select **Enable pipeline context claim validation** and enter the second role in **JWT Auth Role \(Pipeline Context\)**.

Harness sends the second role when a pipeline reads the secret, and **JWT Auth Role** for everything else. Without granular claims, Harness always sends **JWT Auth Role**. Pipeline tokens still carry the pipeline claims, but no role checks them.
* * *

### Move a connector to HarnessIDDirect link to heading(move-a-connector-to-harnessid)

When Harness Support enables HarnessID, every Vault connector in your account switches on its next token. Prepare each Vault mount first so that logins keep working through the switch and after a move back.

**What changes in the token**

Action

`iss`: `https://<HOSTNAME>/ng/api/oidc/account/<ACCOUNT_ID>`

`iss`: `https://id.harness.io/workload`

Trust both issuers \(step 1\)

`sub`: your account ID, or `account/<id>:org/<id>:project/<id>` with blank segments kept, such as `account/<id>:org/:project/`

`sub`: `account/<id>`, `account/<id>:org/<id>` or `account/<id>:org/<id>:project/<id>`. Missing scopes are left out

Accept both forms \(step 2\)

`aud`, `account_id`, `organization_id`, `project_id`, `connector_id`, `pipeline_id`, `stage_type`, `step_type`, `environment_id`, `environment_type`, `service_id`

Unchanged

None

`trigger_by_email`

Rename in bindings

`account_name`, `connector_name`, `triggered_by_name`, `service_name`

Not sent

Remove from bindings

`stage_id`, `step_id`, `connector_type`, `cloud_provider`, `jti`, `nbf`

Optional new bindings

**1. Trust both issuers on the mount**

A mount set with `oidc_discovery_url` trusts one issuer. To trust two, switch the mount to `jwks_pairs` with both key URLs. Replace the mount configuration. Vault does not allow `bound_issuer` with `jwks_pairs`, so the write clears it, and the role checks the issuer instead.

Each entry needs `jwks_ca_pem`. An empty value uses the system certificate store.

**2. Update each role to accept both tokens**

Bind `iss` to both issuers and `sub` to both subject forms. Keep `account_id`. If the connector sets **JWT Auth Role \(Pipeline Context\)**, update that role too. Harness picks between the two roles the same way on both issuers.

Change the `sub` values to match how narrowly the role binds today. Rename or remove the claims listed in the table. Select **Test connection** on the connector. It still uses the per-account issuer at this point.

**3. Ask Harness Support to enable HarnessID**

Ask Harness Support to enable HarnessID for connectors and pipeline identities for your account. Then select **Test connection** again, and run a pipeline that reads a secret through each connector.

**4. Remove the per-account issuer**

When you no longer need a way back, remove the per-account entry from `jwks_pairs` and from each role's `iss` and `sub` lists.

To move back, ask Harness Support to turn HarnessID off for your account. Connectors return to the per-account issuer on their next token. A mount that still trusts both issuers keeps working.

`jwks_pairs` needs a Vault version that supports it. If your Vault does not, change `oidc_discovery_url` to `https://id.harness.io/workload` and update the roles when Harness Support enables HarnessID. Logins fail in the time between the two changes, so agree a time with Harness Support.
* * *

### Troubleshoot HarnessIDDirect link to heading(troubleshoot-harnessid)

Error from Vault

Cause

Fix

`error verifying token signature` after HarnessID is enabled

The mount still trusts only the per-account issuer

Follow , or point `oidc_discovery_url` at `https://id.harness.io/workload`

`claim "sub" does not match any associated bound claim values`

The role binds the account ID, and HarnessID sends `account/<ACCOUNT_ID>…`

Add the HarnessID subject form to the role

`claim "iss" does not match any associated bound claim values`

The mount uses `jwks_pairs`, and the role's `iss` list is missing an issuer

Add both issuers to `iss`

`Bound issuer is not supported for use with 'jwks_pairs'`

The config write kept `bound_issuer`

Clear `bound_issuer` in the same write

A granular role binding on `trigger_by_email` never matches

HarnessID sends `triggered_by`

Rename the binding

**Test connection** fails with `claim "stage_id" does not match…` or a similar pipeline claim

**JWT Auth Role** binds a pipeline claim, and test tokens carry none

Move the binding to the role in **JWT Auth Role \(Pipeline Context\)**
* * *

### Select Secret Engine and versionDirect link to heading(select-secret-engine-and-version)

Once you have entered the required fields, you can choose to **Fetch Engines** or **Manually Configure Engine**.

**Fetch Engines**

If you want Harness to automatically fetch secret engines, include this read permission for **sys/mounts** in the ACL policy.

Select **Fetch Engines**. Harness will populate the Secret Engine drop-down with the list of engines and their versions.

Select the engine you want to use.

**Manually Configure Engine**

If you do not want to or cannot add the ACL policy \(with read permission for sys/mounts\) in the Secret Manager, perform the following steps:
1. Identify the engine version of the Secret Manager in Vault.
2. In **Secret Engine Name**, enter the name of the Secret Engine.
3. In **Secret Engine Version**, enter the engine version.
You cannot change the Secret Engine later. Harness blocks editing this setting later since there might be secrets that are created/referenced under this secret engine. Changing the secret engine might break references to those secrets.
4. In **Kubernetes Auth Endpoint**, enter the authentication endpoint, if configured. The default value is `Kubernetes`.
* * *

### Renewal interval \(minutes\)Direct link to heading(renewal-interval-minutes)

In **Renew Interval**, you can \(optionally\) enter how often the Harness Delegate reloads the Vault access token.



You can expect a delay during the Vault renewal. A periodic job runs to check if there has to be a renewal, resulting in a delay of no more than two minutes.

### Review: validating non-read only Vault Secret ManagersDirect link to heading(review-validating-non-read-only-vault-secret-managers)

To validate a non-read-only Vault Secret Manager, Harness creates a dummy secret in the secret engine. The path of the secret is as follows:
- v2 Secret Engine: `<SECRET_ENGINE_NAME>/data/\<BASE_PATH>/harness_vault_validation#value`
- v1 Secret Engine: `<SECRET_ENGINE_NAME>/\<BASE_PATH>/harness_vault_validation#value`

The secret can fail because of various reasons.
1. Using the Token/App Role, the **Vault** authentication is not successful.
2. The following **permission** is not available in any of the policies attached to the Token/App Role. If this permission is not available, the user will not be able to fetch the list of secret engines from the customer vault and Harness will show a single option of Secret Engine named **"secret"** with version 2, which might be incorrect for the customer.
Make sure to add the permission to a policy attached to the Token/App Role as follows:
3. The policy attached to the Token/AppRole does not provide the **write** permission in the specified path. Make sure you update the policies and permissions.
* * *

### Read-only VaultDirect link to heading(read-only-vault)

If required by your organization's security practices, select the **Read-only Vault** option. This selection authorizes Harness to read secrets from Vault, but not to create or manage secrets within Vault.



Once you have filled out the required fields, select **Finish**.

**Read-only Limitations**

If you select **Read-only Vault**, there are several limitations on the resulting Harness Vault Secret Manager.

Also a read-only Harness Vault Secret Manager:
- Cannot be used in the **Add Encrypted File** dialog.
- Cannot create inline secrets in the **Add Encrypted Text** modal.
* * *

### Delegate selector considerationsDirect link to heading(delegate-selector-considerations)

When configuring a HashiCorp Vault secret manager, consider how delegate selectors affect secret resolution for connectors that reference secrets stored in Vault.

**DELEGATE SELECTOR COMPATIBILITY**

If you configure this Vault connector with a delegate selector, ensure that other connectors \(such as GitHub connectors, Kubernetes cluster connectors, or cloud provider connectors\) that reference secrets from this Vault use compatible delegate selectors.

**How it works:**

When a connector references a secret stored in Vault, the delegate executing the task must be able to access both the connector's endpoint and the Vault secret manager. If the connector and Vault use different, non-overlapping delegate selectors, secret resolution will fail.

**Best practices:**
- Use no delegate selector on your Vault connector to allow any delegate to access it, OR
- Ensure that connectors referencing Vault secrets use the same delegate selector as the Vault connector
- If using multiple delegate selectors, ensure delegates have overlapping tags between the connector and Vault

Go to [Use delegate selectors](../../../../harness-ai/use-harness-platform/delegates/delegate/manage-delegates/select-delegates-with-selectors.md) to review delegate selector priority and secret resolution.
* * *

### Test connectionDirect link to heading(test-connection)

Once the Test Connection succeeds, select **Finish**. You can now see the connector in **Connectors**.

​Harness tests connections by creating a dummy secret in the Secret Manager or Vault. For the Test Connection to function successfully, make sure you have Create permission for secrets.

The Test Connection fails if you do not have Create permission. However, Harness still creates the connector for you. You may use this connector to read secrets, if you have View permissions.
* * *

## Reference JSON secretsDirect link to heading(reference-json-secrets)

Harness allows you to manage the lifecycle of your secrets independently by referencing JSON secrets in the vault.

For example, you can store a secret in vault with the following JSON.

Here are sample outputs for the respective JSONPath from the above JSON file:

`test-secret` \(without any \# key\)

`test-secret#key1`

`test-secret#key2`

`test-secret#key3`

`test-secret#key3.key31`

`test-secret#key3.key31.key311`

You cannot use a JSON XPath for nested keys in expressions. For example, `<+secrets.getValue("account.YOUR_SECRET_MANAGER://myVault/harness/testpath/example")>`.

Harness provides limited support for keys that include dots. Keys with dots only work when the key is present at first level in the JSON. For example:
- `/path/to/secret#key.abc` returns `some-value`.
- `/path/to/secret#key.pqr` returns `{"nestedKey": "some-value"}`.
- `/path/to/secret#key.nested.key1` and `key.pqr.nestedKey` are not supported.
- `/path/to/secret#pqr.xyz` returns `some-nested-value` and not `some-value`. \(Hierarchical paths take precedence over keys with dots.\)

Harness does not recommend using keys that include dots and might deprecate support in future releases.

| [Previous Secret Manager Template Reconciliation](../../../../harness-ai/use-harness-platform/secrets/secrets-management/reconcilation-of-secret-manager-template.md) | [Next Add an Azure Key Vault secret manager](../../../../harness-ai/use-harness-platform/secrets/secrets-management/azure-key-vault.md) |

Last updated 14 hours ago

Was this helpful?
```
 The App Role option enables the Harness Vault Secret Manager to authenticate with Vault-defined roles.

 The Vault AppRole method allows you to define multiple roles corresponding to different applications, each with different levels of access. The application's **App Role ID** and **Secret ID** are used for authentication with Vault. You need these to log in and fetch a Vault token.

 To assign a **Secret ID**, you can create a new [**Secret**](../add-use-text-secrets.md) or choose an existing one.

 The SecretId should not expire and it should be valid until it is manually revoked. Harness uses the App Role ID and Secret ID you supply to fetch a Vault Auth Token dynamically whenever there is a CRUD operation of secrets related to this vault. For example, when creating a secret in this vault, Harness internally uses this App Role Id and Secret ID and makes a call to vault via the delegate to generate a token.
```
```
   Now, this token is used to make the actual secret creation call to vault. This token is never received on the Harness side. It resides in the delegate and is cached for the duration that is one percent less than the time-to-live (TTL) of the token to prevent the generation of a new token for each request for improved performance. If you don't want to cache the token, you can disable the caching and token will be destroyed after the operation is successfully completed.
```
```
   To understand how the number of delegates and caching schedule works, here is an example that we have put together.

   Let’s assume we have set a 15 min TTL. The token is cached for one pipeline during those 15 minutes (minus 1 percent), but it is determined by the **delegate** which is being used with the connector. If the delegate has been used previously with the connector within the 15 min, then a cached version of the Vault token will exist on the delegate.

   If we have three pipeline, and two delegates involved, the assignment in our example is:
   - `Pipeline A` and `Pipeline C` use the delegate, `delegate-mumbai`
   - `Pipeline B` uses the delegate, `delegate-sanfran`

   We will see the following behavior for the Vault connector occur in the executions, along with the **unique refresh timer** for each delegate
   ```text
   Pipeline A executed at time 0 (Token initial new fetch using role ID and Secret ID, stored on delegate-mumbai)
   Pipeline B executed at time +2min (Token initial new fetch using role ID and Secret ID, because this is a different delegate delegate-sanfran)
   Pipeline A executed at time +5min
   Pipeline C executed at time +10 min
   Pipeline B executed at time +11 min
   Pipeline A executed at time +16 min (Token expired on delegate-mumbai, Token new fetch performed using role ID and Secret ID,)
   Pipeline C executed at time +17 min
   Pipeline B executed at time +20 min (Token expired on delegate-sanfran, Token new fetch performed using role ID and Secret ID,)
   ```
   Each delegate being utilized with the connector has a local cache of the token which refreshes according to the TTL rule of 15 minutes (minus 1 percent).
```
```
 Go to [RoleID](https://www.vaultproject.io/docs/auth/approle.md#roleid) and [Authenticating Applications with HashiCorp Vault AppRole](https://www.hashicorp.com/blog/authenticating-applications-with-vault-approle) in the HashiCorp documentation to understand AppRole authentication.

 If you encounter errors, setting [token_num_uses](https://www.vaultproject.io/api-docs/auth/approle#token_num_uses) to `0` can often resolve problems.
```
```
 The Vault AppRole ID or the Periodic Token used in either of the authentication options must have an ACL policy attached so that Harness can use it. Typically, you create the policy first, then create the AppRole or Periodic Token and attach the policy.

 {% hint %}
 **IMPORTANT**

 The AppRole option only works with the default authentication path `approle`. If you change the authentication path to a non-default value like `approle-test`, the AppRole authentication will fail.
 {% endhint %}

 In the policy examples below: if you've created a Read-only Vault Secret Manager, this secret manager needs only read, and list permissions on Vault. It does not need, and cannot assume, create, update, or delete permissions. If the secrets are in the Secret Engine named “secret”, the policy must have the following permissions.

   ```hcl
   path "secret/*" {
   capabilities = ["create", "update", "list", "read", "delete"]
   }
   ```
 If the secrets are in a subfolder, such as secrets/harness, the policy will look like this:

   ```hcl
   path "secret/harness/*" {
   capabilities = ["create", "list", "read", "update", "delete"]
   }
   path "secret/harness" {
   capabilities = ["list", "read"]
   }
   ```
 These examples apply only to a **v1** secret engine. If you are planning to use a secret engine with version 2 (versioned secret engine), then the policies are different as explained [here](https://www.vaultproject.io/docs/secrets/kv/kv-v2). Go through this link to understand the correct permissions required for your use case. If the Vault Secret Manager needs to renew tokens, the following permissions are needed:

   ```hcl
   path "auth/token/renew-self" {
   capabilities = ["read", "update"]
   }
   ```
```
```
 ```bash
 vault token create -policy=harness -period=768h
 ```
```
```
vault token lookup <token_id>
```
```bash
vault auth enable -path=harness/jwt jwt
```
```
vault write auth/harness/jwt/config
  oidc_discovery_url="<OIDC_DISCOVERY>"
  bound_issuer="<BOUND_ISSUER>"
```
```bash
curl --header "X-Vault-Token: YOUR_ROOT_TOKEN" http://<VAULT_DOMAIN_IP>/v1/auth/harness/jwt/config
```
```
   - For account scope only: `<ACCOUNT_ID>`
   - With the `PL_OIDC_ENHANCED_SUBJECT_FIELD` feature flag enabled: `account/{account_id}:org/{organization_id}:project/{project_id}`
   - Leave org and/or project blank for an account level or org level connector. For example, account level would be `account/{account_id}:org/:project/`
```
```
{
"bound_audiences": ["<CUSTOM_MOUNT_PATH>"],
"user_claim": "sub",
"bound_claims": {
  "sub": "<YOUR_ACCOUNT_ID>",
  "iss": "<SAME_AS_OIDC_DISCOVERY_URL>",
  "account_id": "<YOUR_ACCOUNT_ID>"
},
"policies": ["<YOUR_POLICIES>"],
"ttl": "1h",
"max_ttl": "4h",
"role_type": "jwt"
}
```
```
{
 "bound_audiences": ["<CUSTOM_MOUNT_PATH>"],
 "user_claim": "sub",
 "bound_claims": {
  "sub": "<YOUR_ACCOUNT_ID>",
  "iss": "<SAME_AS_OIDC_DISCOVERY_URL>",
  "account_id": "<YOUR_ACCOUNT_ID>",
  "pipeline_id": "<PIPELINE_ID>",
  "environment_id": "<ENVIRONMENT_ID>"
 },
 "policies": ["<YOUR_POLICIES>"],
 "ttl": "1h",
 "max_ttl": "4h",
 "role_type": "jwt"
}
```
```bash
curl --header "X-Vault-Token: YOUR_ROOT_TOKEN" --request POST --data @role-config.json http://<VAULT_DOMAIN_IP>/v1/auth/harness/jwt/role/role_assigned
```
```bash
curl --header "X-Vault-Token: YOUR_ROOT_TOKEN" http://<VAULT_DOMAIN_IP>/v1/auth/harness/jwt/role/role_assigned
```
vault write auth/harness/jwt/config \

oidc_discovery_url="https://id.harness.io/workload" \

bound_issuer="https://id.harness.io/workload"
```
```
vault write auth/harness/jwt/role/harness-vault - <<'EOF'
{
"role_type": "jwt",
"user_claim": "sub",
"bound_audiences": ["harness/jwt"],
"bound_claims_type": "glob",
"bound_claims": {
"sub": ["account/<ACCOUNT_ID>", "account/<ACCOUNT_ID>:*"],
"account_id": "<ACCOUNT_ID>"
},
"token_policies": ["<YOUR_POLICY>"],
"token_ttl": "1h"
}
EOF
```
```
vault write auth/harness/jwt/config - <<'EOF'
{
"oidc_discovery_url": "",
"bound_issuer": "",
"jwks_pairs": [
{ "jwks_url": "https://<HOSTNAME>/ng/api/oidc/account/<ACCOUNT_ID>/.well-known/jwks", "jwks_ca_pem": "" },
{ "jwks_url": "https://id.harness.io/workload/.well-known/jwks", "jwks_ca_pem": "" }
]
}
EOF
```
```
vault write auth/harness/jwt/role/<ROLE> - <<'EOF'
{
"role_type": "jwt",
"user_claim": "sub",
"bound_audiences": ["harness/jwt"],
"bound_claims_type": "glob",
"bound_claims": {
"iss": [
"https://<HOSTNAME>/ng/api/oidc/account/<ACCOUNT_ID>",
"https://id.harness.io/workload"
],
"sub": ["<ACCOUNT_ID>", "account/<ACCOUNT_ID>", "account/<ACCOUNT_ID>:*"],
"account_id": "<ACCOUNT_ID>"
},
"token_policies": ["<YOUR_POLICY>"],
"token_ttl": "1h"
}
EOF
```
```
```json
path "sys/mounts"{
capabilities = ["read"]
}
```
```
```
path "sys/mounts"{
capabilities = ["read"]
}
```
```
{
"key1": "value1",
"key2": {
"key21": "value21",
"key22": "value22"
},
"key3": {
"key31": {
"key311": "value311"
}
}
}
```
```
"value1"
```
```
{
"key21": "value21",
"key22": "value22"
}
```
```
{
"key31": {
"key311": "value311"
}
}
```
```
{
"key311": "value311"
}
```
```
"value311"
```
```
{
"key.abc": "some-value",
"key": {
"nested.key1": "some-value"
},
"key.pqr": {
"nestedKey": "some-value"
},
"pqr.xyz": "some-value",
"pqr": {
"xyz": "some-nested-value"
}
}
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

To store and use encrypted secrets \(such as access keys\), you can add a HashiCorp Vault Secret Manager.

The video below provides an overview of how to use HashiCorp Vault as an external secret manager.

**IMPORTANT**

You can **only use Harness Built-in Secret Manager to** [**store authentication credentials**](../../../../harness-ai/use-harness-platform/secrets/secrets-management/store-authentication-credentials.md) for access to the corresponding secret manager.

Storing credentials from one secret manager within another can result in complex and challenging situations. Moreover, these configurations might introduce vulnerabilities, posing potential security risks.

The Harness platform has several validations, including the disabling of self-references.