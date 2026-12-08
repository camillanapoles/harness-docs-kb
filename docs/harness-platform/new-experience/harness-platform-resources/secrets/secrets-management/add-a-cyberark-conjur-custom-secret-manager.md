---
title: "Authenticate first to get an access token"
path: /harness-platform/new-experience/harness-platform-resources/secrets/secrets-management/add-a-cyberark-conjur-custom-secret-manager.md
depth: 5
in_degree: 3
out_degree: 8
images_b64: 0
---
### Before you beginDirect link to heading(before-you-begin)

You need an understanding of:
- [Harness' key concepts](../../../../../harness-platform/new-experience/in-harness-new-experience/overview.md).
- [Secrets Management](../../../../../harness-platform/new-experience/harness-platform-resources/secrets/secrets-management/harness-secret-manager-overview.md).
- [Storing authentication credentials](../../../../../harness-platform/new-experience/harness-platform-resources/secrets/secrets-management/store-authentication-credentials.md).

### CyberArk Conjur secret manager permission requirementsDirect link to heading(cyberark-conjur-secret-manager-permission-requirements)
- Make sure you have **Create/Edit** permissions for secrets.
- Make sure you have **Create/Edit** permissions for connectors.

#### Step 1: Create a Secret Manager TemplateDirect link to heading(step-1-create-a-secret-manager-template)

You can create a Secret Manager Template at the account, org, or project .

This topic shows you how to create a Secret Manager Template at the Project scope.
1. In your Harness Account, go to your Project.
2. Select **Project Settings**, then under **Project-level resources**, select **Templates**.
3. Select **New Template**, then select **Secret Manager**.
4. Enter a **Name** for your template.
5. \(Optional\) In **Description**, select the pencil icon and enter a description.
6. \(Optional\) In **Tags**, select the pencil icon and assign a tag.
7. Enter a **Version Label**.
8. \(Optional\) Select the upload icon and upload a **Logo**.
9. Under **Save To**, select **Project**, then select **Start**.
10. Select your **Script Type**, then select your script location.
11. Enter the following script in **Script**.
1. Select **Configuration**, then Select **Add Input Variable**.
2. Set up the following input variables.
- `CONJUR_APPLIANCE_URL`
 - **Type**: String
 - **Value**: `<+input>`
- `HOST_ID`
 - **Type**: String
 - **Value**: `<+input>`
- `API_KEY_SECRET_ID`
 - **Type**: String
 - **Value**: `conjur_api_key`
- `AUTHENTICATOR`
 - **Type**: String
 - **Value**: `<+input>`
- `ACCOUNT`
 - **Type**: String
 - **Value**: `<+input>`
- `IDENTIFIER`
 - **Type**: String
 - **Value**: `<+input>`
1. Select **Save**.

For detailed steps to create a Secret Manager Template, go to [Create a Secret Manager Template](../../../../../harness-platform/use-harness-platform/templates/create-a-secret-manager-template.md).

**Example YAML**

#### Step 2: Add a Custom Secret ManagerDirect link to heading(step-2-add-a-custom-secret-manager)

You can add a Custom Secret Manager at the account, org, and project scope.

To do this, go to Project, Organization, or Account settings.

This topic shows you how to add a Custom Secret Manager in the project scope.
1. In your Harness Account, go to your Project.
2. In Project Setup, select **Connectors** and then select **New Connector**.
3. In **Secret Managers**, select **Custom Secret Manager**. The Custom Secret Manager settings open.
4. Enter a **Name** for your Custom Secret Manager. Select **Continue**.
5. Select **Select Template**. The Template Library appears with all the [Secret Manager Templates](../../../../../harness-platform/use-harness-platform/templates/create-a-secret-manager-template.md) listed.
6. Select the desired scope and select a your CyberArk Conjur Secret Manager template from the Template Library.
You can also search for a specific Secret Manager Template by entering its name in **Search**. Once you select the Secret Manager Template, the details are displayed in the Template Studio.
7. Select **Use Template**.
8. Enter values for the required Input Variables. Harness allows you to use [Fixed Values and Runtime Inputs](../../../../../harness-platform/new-experience/harness-platform-resources/variables-and-expressions/runtime-inputs.md).
  - Select **Fixed** for the `CONJUR_APPLIANCE_URL`, `HOST_ID`, `AUTHENTICATOR`, `API_KEY_SECRET_ID`, and `ACCOUNT`.
  - The `API_KEY_SECRET_ID` should be an identifier for a Harness Secret, to be used for authenticating with Conjur. Create the secret using any secret manager other than Conjur. Based on where you create the secret, this can be in the format of `account.secretid`, `org.secretid`, or just `secretid`.
  - The following values are used to authenticate with Conjur using this API URL format:
`$CONJUR_APPLIANCE_URL/$AUTHENTICATOR/$ACCOUNT/$HOST_ID/authenticate`
  - The following values are used to fetch a secret from Conjur using this API URL format:
`$CONJUR_APPLIANCE_URL/secrets/$ACCOUNT/$KIND/$IDENTIFIER`
  - Set the `IDENTIFIER` to not be **Fixed**, and provide an example secret identifier to be used for testing the connection.
The `IDENTIFIER` should be in the following format:
`<vault>/<lob-user>/<safe>/<account>/<property>`
9. Select **Continue**.
10. In **Delegates Setup**, enter for specific **Delegates** that you want to allow to connect to this Connector. Select **Save and Continue**.
11. In **Connection Test**, select **Finish** after your connection is successful.

#### Step 3: Use the Custom Secret ManagerDirect link to heading(step-3-use-the-custom-secret-manager)

Create an Encrypted Text using the Custom Secrets Manager you created earlier. Enter the name and values of all the Input Variables defined while creating the Shell Script Template.

For more information on creating Encrypted Text Secret, go to [Add Encrypted Text](../../../../../harness-platform/new-experience/harness-platform-resources/secrets/add-use-text-secrets.md).

| [Previous Add a custom secret manager](../../../../../harness-platform/new-experience/harness-platform-resources/secrets/secrets-management/custom-secret-manager.md) | [Next Disable built-in secret manager](../../../../../harness-platform/new-experience/harness-platform-resources/secrets/secrets-management/disable-harness-secret-manager.md) |

Last updated 5 days ago

Was this helpful?
```
CONJUR_APPLIANCE_URL='<+spec.environmentVariables.CONJUR_APPLIANCE_URL>'
HOST_ID='<+secretManager.environmentVariables.HOST_ID>'
API_KEY='<+secrets.getValue(<+spec.environmentVariables.API_KEY_SECRET_ID>)>'
AUTHENTICATOR='<+secretManager.environmentVariables.AUTHENTICATOR>'
ACCOUNT='<+secretManager.environmentVariables.ACCOUNT>'
KIND='variable'

IDENTIFIER='<+secretManager.environmentVariables.IDENTIFIER>'

```
template:
name: Conjur
identifier: Conjur
versionLabel: "1.0"
type: SecretManager
tags: {}
icon:
spec:
shell: Bash
delegateSelectors: []
source:
type: Inline
spec:
script: |-
CONJUR_APPLIANCE_URL='<+spec.environmentVariables.CONJUR_APPLIANCE_URL>'
HOST_ID='<+secretManager.environmentVariables.HOST_ID>'
API_KEY='<+secrets.getValue(<+spec.environmentVariables.API_KEY_SECRET_ID>)>'
AUTHENTICATOR='<+secretManager.environmentVariables.AUTHENTICATOR>'
ACCOUNT='<+secretManager.environmentVariables.ACCOUNT>'
KIND='variable'

# Authenticate first to get an access token
# ref: https://docs.conjur.org/Latest/en/Content/Developer/Conjur_API_Authenticate.htm
FULL_AUTH_URL="$CONJUR_APPLIANCE_URL/$AUTHENTICATOR/$ACCOUNT/$HOST_ID/authenticate"
ACCEPT_HEADER='Accept-Encoding: base64'
ACCESS_TOKEN=$(curl --request POST --header "$ACCEPT_HEADER" --data "$API_KEY" "$FULL_AUTH_URL")

# Use the token to retrieve a secret
RETRIEVAL_URL="$CONJUR_APPLIANCE_URL/secrets/$ACCOUNT/$KIND/$IDENTIFIER"
AUTH_HEADER="Authorization: Token token=\"${ACCESS_TOKEN}\""
ACCEPT_HEADER_JSON="Accept: application/json"
secret="$(curl --request GET $RETRIEVAL_URL --header "$AUTH_HEADER" --header "$ACCEPT_HEADER_JSON")"

# Check the exit status of the curl command
if [ $? -ne 0 ]; then
exit 1
fi

environmentVariables:
   - name: CONJUR_APPLIANCE_URL
type: String
value: <+input>
   - name: HOST_ID
type: String
value: <+input>
   - name: API_KEY_SECRET_ID
type: String
value: <+input>
   - name: AUTHENTICATOR
type: String
value: <+input>
   - name: ACCOUNT
type: String
value: <+input>
   - name: IDENTIFIER
type: String
value: <+input>
outputVariables: []
onDelegate: true
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

You can link CyberArk Conjur to Harness and use it to store any sensitive data you use in Harness, including secrets.