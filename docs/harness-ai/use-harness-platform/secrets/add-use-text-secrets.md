---
title: "add-use-text-secrets"
path: /harness-ai/use-harness-platform/secrets/add-use-text-secrets.md
depth: 3
in_degree: 56
out_degree: 7
images_b64: 0
---
## Create a text secretDirect link to heading(create-a-text-secret)

### Add a text secretDirect link to heading(add-a-text-secret)

You can create secrets inline while configuring connectors or other resources, and you can create secrets directly in the account, organization, or project.

To create a text secret:
1. In your Harness account, select **ACCOUNT SETTINGS**, select **Account Resources**, and then select **Secrets**.
You can also create secrets at the organization and project scopes. Go to to understand how scope affects secret visibility.
2. Select **New Secret**, and then select **Text**.

3. On the **Add new Encrypted Text** dialog, select the **Secrets Manager** that you want to use to encrypt this secret.
You can create secrets that point to secret managers in a different . For example, you can create secrets inside a project using the Secret Manager created at the Org or Account level.

4. Enter a **Name** for your secret. **Description** and **Tags** are optional.
Harness recommends not using hyphens/dashes \(-\) in variable and property names, because these characters can cause issues with headers and they are not allowed in some Linux distributions and deployment-related software.
Harness automatically creates an **Id** based on the name. You can use the **Secret Name** and **Id** to .

Secret names have a .
5. Select **Inline Secret Value** or **Reference Secret**.
  - **Inline Secret Value**: Enter the value for the encrypted text. If your secret is managed by Azure Key Vault, you can set an expiry date in **Expires on**. The Harness Delegate version 79306 is required for this feature.

secret expiry date in Azure Key Vault.
  - **Reference Secret**: Enter the name of the existing secret in your Secret Manager that you want the **Reference Secret** to refer to, and then select **Test** to test the reference path. You can reference existing secrets in Azure Key Vault, Hashicorp Vault, AWS Secrets Manager, or GCP Secrets Manager.

6. Select **Save**.

Inline secrets of text types deleted in Harness are also deleted from the external secrets manager. Harness recommends that you always back up these secrets.

### Create secrets via YAMLDirect link to heading(create-secrets-via-yaml)

**YAML LIMITATIONS FOR SECRETS**

You cannot create a complete secret via YAML because that would require typing your secret value in plain text.
- You can create a skeleton of the secret via YAML with metadata like name, description, and tags.
- You must edit the secret in Visual mode to enter the actual secret value.
- Secrets created via YAML without values appear as **Incomplete Secret** in the Secret List page.

### Secret scopeDirect link to heading(secret-scope)

You can add text secrets at the account, organization, or project scope.

When creating secrets, it is important to understand their in your Harness account.

You can only create secrets in the scopes permitted by your .

For example, when you create a new project or a new organization, a Harness Secret Manager is automatically scoped to that level.

### Secret name character limits and restrictionsDirect link to heading(secret-name-character-limits-and-restrictions)

Secret names cannot exceed 100 characters if you are using the Vault V2 engine.

Additionally, secret names cannot contain these characters:

**SECRET VALUE LIMITATIONS**

Using the `$` character while storing secret values should be avoided. Anything following `$` may be interpreted as a variable and expanded by the shell, which can result in a `null` or unexpected value.

If you need to include a `$` character, base64-encode the secret value before storing it in the secret manager. You can then decode and use the [secret at runtime](../../../harness-ai/use-harness-platform/variables-and-expressions/runtime-input-usage.md) as shown below:

Then use `mysecret` as a parameter in your command.

## Use and reference a text secretDirect link to heading(use-and-reference-a-text-secret)

### Use the secret in connectorsDirect link to heading(use-the-secret-in-connectors)

All of the passwords and keys used in Harness connectors are stored as encrypted text secrets in Harness.

You can either first and then select it in the connector, or you can create it while configuring the connector by selecting **Create or Select a Secret**.



You can also edit an existing secret's name, description, and tags while configuring the connector.



### Reference the secret by identifierDirect link to heading(reference-the-secret-by-identifier)

When you create a secret, Harness automatically creates an **Id** based on the name. You can use the identifier to reference a secret in your connectors, steps, stages, and other settings and commands that expect or ingest secrets.



When referencing a secret in an [expression](../../../harness-ai/use-harness-platform/variables-and-expressions/harness-variables.md), you must use the identifier. The name will not work.

For a text secret at the project scope, you can use the following expression to reference the secret by its identifier:

For example, if you have a text secret with the identifier `Docker_Hub_MRC`, you could reference it in a Shell Script step with a command such as:

To reference a secret at the organization scope, include the `org` modifier in the expression, for example:

To reference a secret at the account scope, include the `account` modifier, for example:

You can also use variables to populate secret identifiers that might change depending on the pipeline run context. To reference a secret identifier as a variable, use the following expression syntax:

If possible, avoid using `$` in your secret value. If your secret value includes `$`, you must use single quotes when you use the expression in a script. For example, assume you have a secret at the project scope that has a value of `my$secret` and an identifier of `Docker_Hub_MRC`, to call thi secret in a script, you must wrap the expression in single quotes, such as:

Go to to handle special characters in secret values.

### Nested expressions using string concatenationDirect link to heading(nested-expressions-using-string-concatenation)

You can use the `+` operator or `concat` method inside expressions referencing secrets. For example, each of the following expressions uses a concatenation method to combine a string and a variable expression into a complete secret identifier.

## Handle secrets in scripts and outputsDirect link to heading(handle-secrets-in-scripts-and-outputs)

### Secrets in outputsDirect link to heading(secrets-in-outputs)

When a secret is displayed in an output, Harness substitutes the secret value with asterisks so that the secret value is masked. Harness replaces each character in the name with an asterisk \(`*`\).



Secret values referenced in a Shell Script step are replaced with asterisks.

If you accidentally use a very common value in your secret, like whitespace, the `*` substitution might appear in multiple places in the output. If you see an output like this, review your secret and fix the error.

Masking only applies if Harness knows the value is a secret. For example, if you use `cat` to handle , Harness does not know that the content of the `cat` was a secret, and, therefore, it is not masked.

Additionally, if an output variable from a step in a build \(CI\) stage contains a secret, be aware that the secret will be visible in the [build details](../../../continuous-integration/use-harness-ci/use-harness-ci/viewing-builds.md). Such secrets are visible on the **Output** tab of the step where the output variable originates and in the build logs for any later steps that reference that variable.

### SanitizationDirect link to heading(sanitization)

Log and output sanitization only look for an exact match of what is stored. For example, if you stored a base64-encoded value, then only the base64-encoded value is sanitized.

For example, assume you have the following multi-line secret:

When this value is base64-encoded, it results in an output like `bGluZSAxCmxpbmUgMgpsaW5lIDM=`. You could add this value to a Harness secret named **linebreaks**, and then decode the secret with a command such as `echo <+secrets.getValue("linebreaks")> | base64 -d`.

When the pipeline runs, the resulting decoded output is not sanitized because it does not match the stored base64-encoded value.



Secrets are not masked in the step summary. They are only masked in step output and execution logs.

### Line breaks and shell-interpreted charactersDirect link to heading(line-breaks-and-shell-interpreted-characters)

You can reference secrets in scripts, but text secrets with line breaks or other special characters might interfere with script execution.

To address this, you can decode and write the secret to a file. For example, the following command decodes a secret from [base64](https://linux.die.net/man/1/base64) and writes it to a file:

For secrets that are not in base64, such as PEM files, you can convert and encode them in base64, and then store them as [Harness file secrets](../../../harness-ai/use-harness-platform/secrets/add-file-secrets.md) before decoding them in your pipelines. For example, this command decodes a secret called `my_secret` and stores the decoded secret at `/harness/secrets.json`:

You can also write secrets to files without base64, for example:

However, if your secret contains line breaks or you do not use base64 and the secret's value contains any shell-interpreted characters, the script might not execute as expected. In this case, you can `cat` the secret in a special-purpose code block, for example:

Decoded secrets in `cat` are not , because Harness no longer recognizes the contents as a secret.

Here is an example of a secret decoded in a [CI Run step](../../../continuous-integration/use-harness-ci/use-harness-ci/run-step-settings.md):

### Next stepsDirect link to heading(next-steps)
- [Add and reference file secrets](../../../harness-ai/use-harness-platform/secrets/add-file-secrets.md)
- [Add SSH credentials](../../../harness-ai/use-harness-platform/secrets/add-use-ssh-secrets.md)

| [Previous Add SSH credentials](../../../harness-ai/use-harness-platform/secrets/add-use-ssh-secrets.md) | [Next Connectors](../../../harness-ai/use-harness-platform/connectors.md) |

Last updated 8 hours ago

Was this helpful?
```
 ~ ! @ # $ % ^ & * ' " ? / < > , ;
```
```bash
mysecret=$(echo '<+secrets.getValue("secret_identifier")>' | base64 -d)

echo $mysecret
```
```
<+secrets.getValue("some_secret_identifier")>
```
```bash
echo "text secret is: " <+secrets.getValue("Docker_Hub_MRC")>
```
```
<+secrets.getValue("org.some_secret_identifier")>
```
```
<+secrets.getValue("account.some_secret_identifier")>
```
```
<+secrets.getValue(<+stage.variables.variable_name>)>
```
```bash
echo '<+secrets.getValue("Docker_Hub_MRC")>'
```
```
<+secrets.getValue("test_secret" + <+pipeline.variables.envVar>)>
<+secrets.getValue("test_secret")>.concat(<+pipeline.variables.envVar>)>
```
```
line 1
line 2
line 3
```
```bash
echo <+secrets.getValue("my_secret")> | base64 -d > /path/to/file.txt
```
```bash
echo <+secrets.getValue("my_secret")> | base64 -d > /harness/secrets.json
```
```bash
echo '<+secrets.getValue("long_secret")>' > /tmp/secretvalue.txt
```
```
cat > /harness/secret_exporter/values.txt << 'EOF'
MySecret:<+secrets.getValue("test")>
EOF
```
```bash
- step:
  type: Run
  name: Run_1
  identifier: Run_1
  spec:
   shell: Sh
   command: |
    echo $SECRET | base64 --decode > decoded.txt
   envVariables:
    SECRET: <+secrets.getValue("secretfile")>
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

You can add an encrypted text secret to a secrets manager and use the secret in Harness resources, such as pipelines, connectors, and step commands.