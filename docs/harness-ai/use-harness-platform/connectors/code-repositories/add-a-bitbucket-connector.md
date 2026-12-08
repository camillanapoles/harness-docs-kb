---
title: "add-a-bitbucket-connector"
path: /harness-ai/use-harness-platform/connectors/code-repositories/add-a-bitbucket-connector.md
depth: 4
in_degree: 4
out_degree: 8
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to to a Harness project so pipelines can pull code from Bitbucket.
* * *

## Before you beginDirect link to heading(before-you-begin)

Before you create a Bitbucket connector, ensure you have:
- A Bitbucket Cloud or Data Center account, with at least one repository.
- A username and password, or an access token, with permission to read \(and, if needed, write status checks to\) the repositories you want to connect to.
- Permission to create connectors in Harness.
* * *

## Add a Bitbucket connectorDirect link to heading(add-a-bitbucket-connector)

You can add a Bitbucket connector at the project, org, or account scope. This procedure covers the project scope, and the process is the same for org and account.

You can also add a Bitbucket connector directly when configuring a Bitbucket codebase or artifact source in a pipeline or service.

Follow the interactive guide below for a step-by-step walkthrough:

Add a Bitbucket connector in Harness

Perform the following steps to add a Bitbucket connector:
1. Open your Harness project.
2. In **Project Settings**, select **Connectors**.
3. Click **New Connector**, then select **Bitbucket**. The Bitbucket Connector settings appear.

### OverviewDirect link to heading(overview)

Configure the identity fields for the connector.

In **Name**, enter a name for the connector. Optionally, add a description and tags. Click **Continue**.

### DetailsDirect link to heading(details)

Configure the following details:
1. For **URL Type**, select one of:
  - **Account**: Connect to an entire Bitbucket account or workspace. The connector can be used for every repository in that account.
  - **Repository**: Connect to a single Bitbucket repository.
2. For **Connection Type**, select **HTTP** or **SSH**.
3. Enter the **Bitbucket Account URL** or **Bitbucket Repository URL**, depending on the URL Type you selected. For example:
  - Account URL \(HTTP\): `https://bitbucket.org/ACCOUNT_OR_WORKSPACE`
  - Repository URL \(HTTP\): `https://bitbucket.org/ACCOUNT_OR_WORKSPACE/REPO_NAME`
  - Repository URL \(SSH\): `git@ssh.bitbucket.org:ACCOUNT_OR_WORKSPACE/REPO_NAME.git`
4. If you selected **Account** for URL Type, enter a **Test Repository**. Harness uses this repository only to validate the connection. You specify the actual repository to use when you reference the connector in a pipeline.
5. Click **Continue**.

### CredentialsDirect link to heading(credentials)

Configure the credentials based on the connection type you selected:
- If you selected **HTTP**:
 - **Username**: Enter your Bitbucket username. You can use plaintext or a [Harness encrypted text secret](../../../../harness-ai/use-harness-platform/secrets/add-use-text-secrets.md).
 - **Password**: Select or create a new [Harness encrypted text secret](../../../../harness-ai/use-harness-platform/secrets/add-use-text-secrets.md) to store your **Personal access token** or **API token**.
- If you selected **SSH**:
 - Select or create a new [Harness SSH credential secret](../../../../harness-ai/use-harness-platform/secrets/add-use-ssh-secrets.md) to store your SSH key. The SSH credential's **Username** must be `git`.

Go to [Bitbucket connector settings reference](../../../../harness-ai/use-harness-platform/connectors/code-repositories/add-a-bitbucket-connector/bitbucket-connector-settings-reference.md) for detailed information on Bitbucket connection settings.

**Enable API access for build status updates and triggers**

If you want to use Git Experience, send build or PR status updates back to Bitbucket, or to support Git event triggers and webhooks using the connector, select **Enable API access** and provide a [Bitbucket personal access token](https://support.atlassian.com/bitbucket-cloud/docs/create-a-repository-access-token/) as a [Harness encrypted text secret](../../../../harness-ai/use-harness-platform/secrets/add-use-text-secrets.md).

### Select Connectivity ModeDirect link to heading(select-connectivity-mode)

Select how Harness connects with Bitbucket:
- **Connect through Harness Platform**: Use a direct, secure communication between Harness and Bitbucket. All credentials are encrypted and stored in the Secret Manager configured in Harness. This connectivity mode is required for [Harness Cloud build infrastructure](../../../../docs/continuous-integration/use-ci/set-up-build-infrastructure/use-harness-cloud-build-infrastructure/index.md).
- **Connect through a Harness Delegate**: Harness communicates with Bitbucket through a Harness Delegate you install in your environment, behind your corporate firewall.

### Delegates SetupDirect link to heading(delegates-setup)

If you selected **Connect through a Harness Delegate**, select either:
- **Use any available Delegate**: Harness selects an available delegate at runtime.
- **Only use Delegates with all of the following tags**: Select specific delegates for Harness to use with this connector.

Click **Save and Continue**.

### Test ConnectionDirect link to heading(test-connection)

Click **Finish** after the connection test succeeds. The connector is listed in **Connectors**.

If the connection test fails:
- Confirm the account or repository URL matches the format for your selected URL Type and Connection Type.
- Confirm the credential secret has not expired and has the required repository permissions.
- If you are connecting through a delegate, confirm the delegate can reach your Bitbucket instance over the network \(this applies especially to Bitbucket Data Center behind a firewall\).

**Kubernetes delegate with self-signed certificates**

If this connector allows API access and connects through a Harness Delegate that uses self-signed certificates, you must specify `ADDITIONAL_CERTS_PATH` in the delegate pod. Go to [Configure a Kubernetes build farm to use self-signed certificates](../../../../docs/continuous-integration/use-ci/set-up-build-infrastructure/k8s-build-infrastructure/configure-a-kubernetes-build-farm-to-use-self-signed-certificates.md) for details.
* * *

## Sample YAMLDirect link to heading(sample-yaml)

The following example shows a YAML for the Bitbucket connector created in this guide.

YAML - Bitbucket connector

For the full connector YAML schema, including how to skip connector preflight checks, go to [Create a connector using YAML](../../../../harness-ai/use-harness-platform/connectors/create-a-connector-using-yaml.md).
* * *

## Next stepsDirect link to heading(next-steps)
- [Use delegate selectors](../../../../harness-ai/use-harness-platform/delegates/delegate/manage-delegates/select-delegates-with-selectors.md): control which delegates can connect to this connector.
- [Add a secret manager](../../../../harness-ai/use-harness-platform/secrets/secrets-management.md): store connector credentials in a secret manager instead of the Harness built-in secret manager.

| [Previous Add an Azure Repos connector](../../../../harness-ai/use-harness-platform/connectors/code-repositories/add-an-azure-repos-connector.md) | [Next Bitbucket connector settings reference](../../../../harness-ai/use-harness-platform/connectors/code-repositories/add-a-bitbucket-connector/bitbucket-connector-settings-reference.md) |

Last updated 5 days ago

Was this helpful?
```
connector:
 name: bitbucket-connector # Replace with a name for your connector
 identifier: bitbucketconnector # Replace with a unique identifier
 description: ""
 accountIdentifier: youraccountidentifier # Replace with your Harness account identifier
 orgIdentifier: default # Replace with your organization identifier, or remove for account scope
 projectIdentifier: yourprojectidentifier # Replace with your project identifier, or remove for org/account scope
 type: Bitbucket
 spec:
  url: your-bitbucket-repo-url # Replace with your Bitbucket account or repository URL
  authentication:
   type: Http # Use "Ssh" instead if you selected SSH as the Connection Type
   spec:
    type: UsernamePassword
    spec:
     username: your-bitbucket-username # Replace with your Bitbucket username, or a Harness expression referencing a secret
     passwordRef: your-bitbucket-access-token # Replace with a reference to the Harness secret storing your personal access token or app password
  executeOnDelegate: false # Set to true if you selected Connect through a Harness Delegate
  proxy: false
  ignoreTestConnection: false # Set to true only to skip connector preflight checks
  type: Repo # Use "Account" instead if you selected Account as the URL Type
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Bitbucket is a Git repository management solution from Atlassian, offered as a cloud-hosted service \(Bitbucket Cloud\) and a self-managed instance \(Bitbucket Data Center\). It integrates closely with other Atlassian products, such as Jira and Confluence, and supports pull requests, branch permissions, and pipelines. Harness supports connecting to both Bitbucket Cloud and Bitbucket Data Center.

You connect Harness to Bitbucket using a Harness Bitbucket connector. This connector allows you to pull code and other files, such as Helm charts, Kubernetes manifests, and Terraform scripts, from your Bitbucket repositories for use in Harness pipelines.

Go to [Overview](../../../../harness-ai/use-harness-platform/connectors/code-repositories/code-repositories-connectors-overview.md) for information about all code repos connectors, such as scopes, permissions and connectivity modes.