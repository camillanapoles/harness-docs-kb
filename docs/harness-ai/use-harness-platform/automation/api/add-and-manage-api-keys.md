---
title: "add-and-manage-api-keys"
path: /harness-ai/use-harness-platform/automation/api/add-and-manage-api-keys.md
depth: 4
in_degree: 35
out_degree: 4
images_b64: 0
---
### Create personal API keys and tokensDirect link to heading(create-personal-api-keys-and-tokens)

Use these steps to create an API key and personal access token \(PAT\) for your personal Harness account.
1. Go to your user profile in Harness.
2. Under **My API Keys**, select **API Key**.
3. Enter a **Name** for the API key. **Description** and **Tags** are optional.

4. Select **Save** to create your API key.
5. Select **Token** under your new API key.
6. Enter a **Name** for the token. **Description** and **Tags** are optional.

7. To set an expiration date for the token, select Set Expiration Date and enter the date in mm/dd/yyyy format. Go to to review how token expiration works.
8. Select **Generate Token** and copy the token.
The token is only displayed once. Store the token somewhere secure that you can access when you make API requests.
Your API keys carry many privileges. Do not store them in publicly-accessible areas.
After make sure you always use the new token.


### Create service account API keys and tokensDirect link to heading(create-service-account-api-keys-and-tokens)

Use these steps to create an API key and service account token \(SAT\) for a service account. To do this, you must have the Account Admin role or another role that provides [permissions](../../../../harness-ai/use-harness-platform/automation/api/api-permissions-reference.md) to View, Create/Edit, Manage, and Delete service accounts.
1. If you have not done so already, [create a Service Account](../../../../harness-ai/use-harness-platform/platform-access-control/add-and-manage-service-account.md). The API key and token inherit the permissions of the service account they are associated with; therefore, make sure the service account has the necessary permissions.
2. In Harness, select **Account Settings**, and then select **Access Control**.
3. Select **Service Accounts** in the header, and then select the service account for which you want to create an API key.
4. Under **API Keys**, select **API Key**.
5. Enter a **Name** for the API key. **Description** and **Tags** are optional.
6. Select **Save** to create the API key.
7. Select **Token** under the new API key.
8. Enter a **Name** for the token. **Description** and **Tags** are optional.
9. If you want to set an expiration date for the token, select **Set Expiration Date** and enter an expiration date in `mm/dd/yyyy` format.
10. Select **Generate Token** and copy the token.

The token is only displayed once. Store the token somewhere secure that you can access when you make API requests.

API keys carry many privileges. Do not store them in publicly-accessible areas.

After make sure you always use the new token.

### Edit API keysDirect link to heading(edit-api-keys)

Use these steps to edit the name, description, or tags for an API key. To edit tokens under API keys, go to and .
1. Go to your user profile in Harness.
2. Under **My API Keys**, select **More Options** \(⋮\) next to the key you want to edit, and then select **Edit**.
3. You can edit the name, description, and tags. You cannot edit the Id.
4. Select **Save**.
1. In Harness, select **Account Settings**, and then select **Access Control**.
2. Select **Service Accounts** in the header, and then select the service account for which you want to edit an API key.
3. Select **More Options** \(⋮\) next to the key you want to edit, and then select **Edit**.
4. You can edit the name, description, and tags. You cannot edit the ID.
5. Select **Save**.

### Edit tokensDirect link to heading(edit-tokens)

Use these steps to edit the name, description, tags, and expiration dates of tokens under API keys. You can also .
1. Go to your user profile in Harness.
2. Under **My API Keys**, expand the token that you want to edit, select **More Options** \(⋮\), and then select **Edit**.
3. You can edit the name, description, tags, and expiration date. You cannot edit the Id or the token's value.
4. Select **Save**.
1. In Harness, select **Account Settings**, and then select **Access Control**.
2. Select **Service Accounts** in the header, and then select the service account for which you want to edit a token.
3. Select the API key that has the token you want to edit.
4. Select **More Options** \(⋮\) next to the token you want to edit, and then select **Edit**.
5. You can edit the name, description, tags, and expiration date. You cannot edit the ID or the token's value.
6. Select **Save**.

### Rotate tokensDirect link to heading(rotate-tokens)

As a security best practice, rotate tokens periodically. You can rotate tokens in Harness for symmetric encryption.
1. Go to your user profile in Harness.
2. Under **My API Keys**, expand the token that you want to rotate, select **More Options** \(⋮\), and then select **Rotate Token**.
3. If you want to set an expiration date for the token, select **Set Expiration Date** and enter an expiration date in `mm/dd/yyyy` format.
4. Select **Rotate Token** and copy the token.
1. In Harness, select **Account Settings**, and then select **Access Control**.
2. Select **Service Accounts** in the header, and then select the service account for which you want to rotate a token.
3. Select the API key that has the token you want to rotate.
4. Select **More Options** \(⋮\) next to the token you want to rotate, and then select **Rotate Token**.
5. If you want to set an expiration date for the token, select **Set Expiration Date** and enter an expiration date in `mm/dd/yyyy` format.
6. Select **Rotate Token** and copy the token.

After rotating tokens make sure you always use the new token.

### Delete API keysDirect link to heading(delete-api-keys)

Use these steps to delete an API key and all of its tokens. To delete individual tokens under API keys, go to .
1. Go to your user profile in Harness.
2. Under **My API Keys**, select **More Options** \(⋮\) next to the key you want to delete, and then select **Delete**.
1. In Harness, select **Account Settings**, and then select **Access Control**.
2. Select **Service Accounts** in the header, and then select the service account for which you want to delete an API key.
3. Select **More Options** \(⋮\) next to the key you want to delete, and then select **Delete**.

### Delete tokensDirect link to heading(delete-tokens)
1. Go to your user profile in Harness.
2. Under **My API Keys**, expand the token that you want to delete, select **More Options** \(⋮\), and then select **Delete**.
1. In Harness, select **Account Settings**, and then select **Access Control**.
2. Select **Service Accounts** in the header, and then select the service account for which you want to delete a token.
3. Select the API key that has the token you want to delete.
4. Select **More Options** \(⋮\) next to the token you want to delete, and then select **Delete**.

### Token ExpiryDirect link to heading(token-expiry)

When creating a token, you can choose how long it stays active. You can set it to expire in 30, 90, or 180 days, or pick a custom date. If you do not want it to expire, select No expiration.



To set the expiration, Go to Profile Overview → My API Keys → Token.

You can set expiration for both User tokens and Service Account tokens.

Token expiration events are recorded in the audit logs. Expiration is checked every 5 minutes, so there may be a delay of up to 5 minutes between when a token expires and when the event is logged.

| [Previous Get started with Harness API](../../../../harness-ai/use-harness-platform/automation/api/api-quickstart.md) | [Next Scoped tokens](../../../../harness-ai/use-harness-platform/automation/api/scoped-tokens.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Harness APIs use API keys to authenticate requests. You can create API keys for either your personal account or a [service account](../../../../harness-ai/use-harness-platform/platform-access-control/add-and-manage-service-account.md). API keys for personal accounts can be created only at the account level, whereas service account API keys can be created at any .

After creating an API key, you must add one or more tokens to it. These tokens are then used in your API requests or anywhere else an API key is required for authentication. Each API key can have multiple tokens.

API keys and their tokens inherit the permissions of the account under which they are created. If the API key is created under your personal account, it will have the same permissions as your account. If it is created under a service account, it will inherit the permissions of that service account.

To create service accounts and their API keys, you must have Account Admin privileges \(or an equivalent role\).