---
title: "add-policy-as-code-apikey-and-token"
path: /harness-ai/use-harness-platform/governance/policy-as-code/add-policy-as-code-apikey-and-token.md
depth: 4
in_degree: 3
out_degree: 5
images_b64: 0
---
### Before you beginDirect link to heading(before-you-begin)

Review the following resources:
- Harness Governance
 - [Overview](../../../../harness-ai/use-harness-platform/governance/policy-as-code/harness-governance-overview.md)
 - [Quickstart](../../../../harness-ai/use-harness-platform/governance/policy-as-code/harness-governance-quickstart.md)
- [OPA’s Rego policy language](https://academy.styra.com/courses/opa-rego).

### Configure policy as code for API keys and tokensDirect link to heading(configure-policy-as-code-for-api-keys-and-tokens)

In the following steps, we use a user API key and token as an example. You can follow the same steps to configure a Service Account API key and token, or a Personal Access Token \(PAT\).

To configure policies at the Organization scope, navigate to the Organization Settings and follow the same process.

#### Step 1: Add a policyDirect link to heading(step-1-add-a-policy)

Follow these steps to add a policy:
1. Navigate to **Account Settings** → **Security and Governance** → **Policies**.
2. Click the **Policies** tab in the top-right area of the page.
3. Click **New Policy**.
  1. Enter a **Name** for your policy.
  2. Select where to store your policy: **Inline** or **Remote**, and then click **Apply**.
4. Create the policy manually, or open the Library tab on the right to pick one of the sample policies. For example, you can use the following sample to prevent users from creating token for an API key in your Account.
Similarly, you can in the sections below.
5. Click **Save** to proceed.

#### Step 2: Add the policy to a policy setDirect link to heading(step-2-add-the-policy-to-a-policy-set)

Follow these steps to add the policy to a policy set:
1. Go to the **Policy Sets** tab in the top-right section of the page.
2. Click **New Policy Set**.
  1. Enter a **Name** for the policy set.
  2. \(Optional\) Enter a **Description** for the policy set.
  3. For **Entity type**, select **API Key** or **Token**, depending on the policy you created.
  4. For **On what event should the policy set be evaluated**, select **On Save**.
3. In **Policy evaluation criteria**, click **Add Policy**.
4. Select the policy that you want to use.
5. Select **Error and exit** as the severity and action. If the policy fails, an error is shown and the change is not saved.
6. Click **Apply**, and then click **Finish**.

#### Step 3: Policy enforcementDirect link to heading(step-3-policy-enforcement)

By default, the policy set is not enforced. To enforce it, toggle the **Enforced** button to **On**.

#### Step 4: Apply the policyDirect link to heading(step-4-apply-the-policy)

After creating your Policy Set and adding policies to it, test the policy enforcement using the example from and follow the steps below.

Follow these steps to apply the policy:
1. Go to your **Profile**.
2. Create an **API Key**:
  - Enter a **Name** for your API key.
  - Click **Save**.
3. Create a **Token**:
  - Enter a **Name** for your token.
  - Click **Save**.

It will not allow you to save, and you should see an **error** message \(severity: **Error and exit** that you added in \).

### Policy examplesDirect link to heading(policy-examples)

The following examples show common Rego policies for API keys and tokens:
1. **Restrict token creation by type**: Prevents users from creating tokens with specific `apiKeyType` values.
**Account tokens \(blocks USER type\):**
**Service Account tokens \(blocks SERVICE type\):**
2. `validTo` : The expiry timestamp assigned at the time of initial token creation. The example below shows that the expiry time cannot be set beyond the allowed date and time \(timestamp: `1779647400000`\).
3. `scheduledExpireTime`: The new expiry timestamp set when the token is rotated. The example below show that the expiry time cannot be set beyond the allowed date and time while rotating a token \(timestamp: `1771957800000`\).

| [Previous Policy as Code for service accounts](../../../../harness-ai/use-harness-platform/governance/policy-as-code/add-a-governance-policy-step-to-a-service-account.md) | [Next Policy as Code for Services](../../../../harness-ai/use-harness-platform/governance/policy-as-code/policy-as-code-for-services.md) |

Last updated 1 month ago

Was this helpful?
```go
package opapolicy

deny[msg] {
  contains(input.token.apiKeyType, "USER")
  msg = sprintf("Token APIKeyType %s contains 'USER'", [input.token.apiKeyType])
}
```
deny[msg] {
contains(input.token.apiKeyType, "SERVICE")
msg = sprintf("Token APIKeyType %s contains 'SERVICE'", [input.token.apiKeyType])
}
```
deny[msg] {
  input.token.validTo > 1779647400000
  msg = sprintf("For CreateToken, Token APIKeyType ValidTo %v greater than X date", [input.token.validTo])
}
```
deny[msg] {
input.token.scheduledExpireTime > 1771957800000
msg = sprintf("For RotateToken, Token APIKeyType ScheduledExpireTime %v greater than X date", [input.token.scheduledExpireTime])
}
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Harness uses [Open Policy Agent \(OPA\)](https://www.openpolicyagent.org/) for its policy engine, allowing you to define your governance rules as code using the [Rego language](https://www.openpolicyagent.org/docs/policy-language#learning-rego).

You can apply these policies to automate and secure how [API keys and tokens](../../../../harness-ai/use-harness-platform/automation/api/add-and-manage-api-keys.md) are created, updated, rotated, and used within your Harness account. For example, you can create a policy that limits token validity duration, enforces naming standards, or requires periodic rotation.

Policies are automatically evaluated during the “On Save” event, which occurs whenever an API key is created or updated, or when a token is created, updated, or rotated.