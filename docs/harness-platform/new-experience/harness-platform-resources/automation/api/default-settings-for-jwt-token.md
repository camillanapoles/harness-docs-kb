---
title: "default-settings-for-jwt-token"
path: /harness-platform/new-experience/harness-platform-resources/automation/api/default-settings-for-jwt-token.md
depth: 5
in_degree: 2
out_degree: 5
images_b64: 0
---
### RequirementsDirect link to heading(requirements)
- You need **View** and **Edit** [permissions](../../../../../harness-platform/new-experience/harness-platform-resources/platform-access-control/permissions-reference.md) for **Default Settings** at the account .
- You must be able to create service accounts.
- You need an [API key and an unexpired token](../../../../../harness-platform/new-experience/harness-platform-resources/automation/api/add-and-manage-api-keys.md).
- You need your .

### Prepare the service accountDirect link to heading(prepare-the-service-account)

A Harness service account is necessary to authorize access to the API. The service account must have these permissions:
- Users: **View**, **Manage**, and **Invite**.
- User groups: **View** and **Manage**.

You can create a new service account or use an existing one. For more information, go to [Manage service accounts](../../../../../harness-platform/new-experience/harness-platform-resources/platform-access-control/add-and-manage-service-account.md).

To create a service account:
1. In Harness, select **Account Settings**, and then select **Access Control**.
2. Select **Service Accounts** in the header, and then select **New Service Account**.
3. Enter a **Name** and **Email** for the service account.
4. Make note of the **Id** that is generated based on the **Name**. You need the **Id** to .
5. Select **Save**.
6. Select **Manage Roles** next to the new service account and select a role and resource group that provide the following permissions:
  - Users: **View**, **Manage**, and **Invite**.
  - User groups: **View** and **Manage**.
For more information on roles, resource groups, and permissions, go to [RBAC in Harness](../../../../../harness-platform/new-experience/harness-platform-resources/platform-access-control.md).

### Enable JWT authenticationDirect link to heading(enable-jwt-authentication)

The following `curl` command to send a request to the [Setting API](https://apidocs.harness.io/tag/Setting) to update the settings required to enable JWT authentication. To use this command:
- Replace `SERVICE_ACCOUNT_ID` with the ID for your .
- Replace `ACCOUNT_ID` with your .
- Replace `API_KEY_TOKEN` with your .
- Replace `KEY_FIELD_VALUE` with the identifier for a field corresponding to the JWT claims map.
- Replace `VALUE_FIELD_VALUE` with the value corresponding with the key field.
- Replace `JWT_KEYS_URL_VALUE` with the endpoint for the JWT keys JSON data.

Settings take effect 120 seconds after a successful request.

### Use a JWT for Harness SCIM API authenticationDirect link to heading(use-a-jwt-for-harness-scim-api-authentication)

Currently, this feature is behind the feature flag `PL_SUPPORT_JWT_TOKEN_SCIM_API`. Contact [Harness Support](mailto:support@harness.io) to enable the feature.

You can access the Harness SCIM API by using JSON Web Tokens \(JWT\). This allows you to use email addresses, other than the ones you have registered with Harness, for IdP authentication. After successful authentication, you can use a JWT to invoke the Harness SCIM APIs.
1. Make sure you have permission to **Manage** and **View** users and user groups.
2. .
3. Use your JWT in `Bearer` headers in SCIM API requests, such as `--header 'Authorization: Bearer JWT_TOKEN'`.

For example, the following `curl` command fetches a list of all users in your Harness account, and it uses the JWT for authentication. To use this command, you must replace `JWT_TOKEN` in the `Bearer` header with your JWT, and you need to replace `ACCOUNT_ID` with your Harness account ID.

To complete authentication, Harness validates the following:
- The authenticity of the issued JWT. To do this, Harness uses the public JWT keys URL specified when you .
- The claims in the JWT token. Harness matches the claims in the token to those defined in the account settings when you .

| [Previous Manage API keys](../../../../../harness-platform/new-experience/harness-platform-resources/automation/api/add-and-manage-api-keys.md) | [Next API permissions reference](../../../../../harness-platform/new-experience/harness-platform-resources/automation/api/api-permissions-reference.md) |

Last updated 1 month ago

Was this helpful?
```bash
    curl --location --request PUT 'https://app.harness.io/gateway/ng/api/settings?accountIdentifier=ACCOUNT_ID' \

      --header 'Connection: keep-alive' \

      --header 'x-api-key: API_KEY_TOKEN' \

      --header 'Accept: */*' \

      --header 'Accept-Language: en-US,en;q=0.9' \

      --header 'Content-Type: application/json' \

      --data-raw '[
        {
          "identifier": "scim_jwt_token_jwks_keys_url",
          "value": "JWT_KEYS_URL_VALUE",
          "allowOverrides": false,
          "updateType": "UPDATE"
        },
        {
          "identifier": "scim_jwt_token_key_field",
          "value": "KEY_FIELD_VALUE",
          "allowOverrides": false,
          "updateType": "UPDATE"
        },
        {
          "identifier": "scim_jwt_token_value_field",
          "value": "VALUE_FIELD_VALUE",
          "allowOverrides": false,
          "updateType": "UPDATE"
        },
        {
          "identifier": "scim_jwt_token_service_account_id",
          "value": "SERVICE_ACCOUNT_ID",
          "allowOverrides": false,
          "updateType": "UPDATE"
      }
    ]'
```
```bash
 curl --location --request GET 'https://app.harness.io/gateway/ng/api/scim/account/ACCOUNT_ID/Users' \

   --header 'Accept: application/scim+json' \

   --header 'Authorization: Bearer JWT_TOKEN' \

   --header 'Cookie: _cfuvid=CO...88'
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

You can use JSON Web Tokens \(JWT\) for authentication with Harness SCIM APIs. To do this, you use the [Harness Setting API](https://apidocs.harness.io/tag/Setting) to configure the settings corresponding to JWT.