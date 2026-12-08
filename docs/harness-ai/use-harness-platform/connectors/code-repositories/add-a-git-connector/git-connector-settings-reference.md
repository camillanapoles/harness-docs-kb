---
title: "git-connector-settings-reference"
path: /harness-ai/use-harness-platform/connectors/code-repositories/add-a-git-connector/git-connector-settings-reference.md
depth: 5
in_degree: 4
out_degree: 7
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to configure the for the platform-agnostic Git connector.
- How to authenticate with , depending on your Connection Type.
- How to set the through the Harness Platform or a Delegate.
* * *

## Overview settingsDirect link to heading(overview-settings)
- **Name**: The unique name for this connector. Harness generates an **Id** \([Entity Identifier](../../../../../harness-ai/use-harness-platform/references/entity-identifier-reference.md)\) based on the **Name**. You can edit the **Id** during initial connector creation. Once you save the connector, the **Id** is locked.
- **Description**: Optional text string.
- **Tags**: Optional labels you can use for filtering. For details, go to the .

## Details settingsDirect link to heading(details-settings)

The **Details** settings specify which Git account or repository you want this connector to connect to, whether to connect over HTTP or SSH, and the URL to use.

### URL TypeDirect link to heading(url-type)

Select **Account** to connect an entire Git account or organization. This option lets you use one connector to connect to all repositories in the specified account. Make sure you have at least one repo in the account; you need a repo to test the connection and save the connector.

Select **Repository** to connect to a single, specific repo in a Git account.

### Connection TypeDirect link to heading(connection-type)

Select the protocol, **HTTP** or **SSH**, to use for cloning and authentication. The **Connection Type** determines the URL format required for the . It also determines the **Authentication** method you must use in the .

Both connection types support two-factor authentication.

**HTTPS on port 443 is required for SSH connections**

If you select **SSH**, make sure HTTPS is enabled on port 443. This is the protocol and port used by the Harness connection test for Git connectors. If the connection test fails due to an unknown SCM request failure, confirm HTTPS is enabled on port 443.

### Git Account or Repository URLDirect link to heading(git-account-or-repository-url)

Enter the URL for the Git account or repository that you want to connect to. The required value is determined by the **URL Type** and **Connection Type**.

If you selected **Git Repository** for **URL Type**, enter the full URL for the repo.

If you selected **Git Account** for **URL Type**, enter the URL without the repo name. When you use this Connector in a Harness setting you will be prompted to provide a repo name.

In the **Git Account URL** field, provide only the account-identifying portion of the Git URL, such as `https://github.com/my-account`. Do not include a repo name in the URL.

The URL format depends on the Git provider and **Connection Type**:
- HTTP format: `https://<git-provider>.com/USERNAME`
- SSH format: `git@<git-provider>.com:USERNAME`

For SSH format, the URL is valid only if it starts with the prefix **git@**.

### Test RepositoryDirect link to heading(test-repository)

This field is only required if the **URL Type** is **Account**. Provide the name of a repo in your Git account that Harness can use to test the connector. Harness uses this repo path to validate the connection only. When you use this connector in a pipeline, you will specify a true code repo in your pipeline configuration or at runtime.

In the **Git Repository URL** field, provide the complete URL to the Git repository that you want this connector to point to.
- HTTP format: `https://<git-provider>.com/USERNAME/REPO_NAME`
- SSH format: `git@<git-provider>.com:USERNAME/REPO_NAME`

## Credentials settingsDirect link to heading(credentials-settings)

Provide authentication credentials for the connector. The **Connection Type** you chose in the determines the authentication method.

The **HTTP** Connection Type requires **Username** and **Password** authentication for all accounts and repos, including read-only repos.

In the **Username** field, enter the Git account username. You can use either plaintext or a [Harness encrypted text secret](../../../../../harness-ai/use-harness-platform/secrets/add-use-text-secrets.md).

In the **Password** field, provide the account password or a personal access token. Passwords and tokens are stored as [Harness encrypted text secrets](../../../../../harness-ai/use-harness-platform/secrets/add-use-text-secrets.md).

If your Git account uses two-factor authentication, you must provide a personal access token for the **Password**.

The **SSH** Connection Type requires an **SSH Key** in PEM format. OpenSSH keys are not supported. In Harness, SSH Keys are stored as [Harness SSH credential secrets](../../../../../harness-ai/use-harness-platform/secrets/add-use-ssh-secrets.md). When creating an SSH credential secret for a code repo connector, the SSH credential's **Username** must be `git`. Always save the ssh key as a file secret.

If you use the `keygen` command to generate an SSH key, include arguments such as `rsa` and `-m PEM` to ensure your key is properly formatted and uses the RSA algorithm. For example, this command creates a PEM-formatted SSHv2 key:

Make sure to follow the prompts to finish creating the key. Go to the Linux [ssh-keygen man page](https://linux.die.net/man/1/ssh-keygen) to review the command's full set of options.

For GitHub repos, your SSH key must use ECDSA or Ed25519 instead of RSA. As an example, the following `ssh-keygen` command generates a PEM-formatted SSH key in ECDSA:

Go to the GitHub announcement on [Improving Git protocol security on GitHub](https://github.blog/2021-09-01-improving-git-protocol-security-github/#when-are-these-changes-effective) to review GitHub's deprecation timeline for RSA support.

## Connectivity Mode settingsDirect link to heading(connectivity-mode-settings)

Select whether you want Harness to connect directly to your Git account or repo, or if you want Harness to communicate with your Git account or repo through a delegate. If you plan to use this connector with [Harness Cloud build infrastructure](../../../../../docs/continuous-integration/use-ci/set-up-build-infrastructure/use-harness-cloud-build-infrastructure/index.md), you must select **Connect through Harness Platform**.

Go to [Private network connectivity options](https://github.com/harness/harness-developer-hub/tree/main/docs/platform/use-harness-platform/references/network-and-security/private-network-connectivity.md) to configure private network connectivity with Harness Cloud.

### Delegates SetupDirect link to heading(delegates-setup)

If you select **Connect through a Harness Delegate**, you can select **Use any available Delegate** or **Only use Delegates with all of the following tags**.

If you want to use specific delegates, you must identify those delegates. Go to [Use delegate selectors](../../../../../harness-ai/use-harness-platform/delegates/delegate/manage-delegates/select-delegates-with-selectors.md) to identify delegates by tag.

## Next stepsDirect link to heading(next-steps)
- [Add a Git connector](../../../../../harness-ai/use-harness-platform/connectors/code-repositories/add-a-git-connector.md): Follow the full setup procedure for the platform-agnostic Git connector.
- [Overview](../../../../../harness-ai/use-harness-platform/connectors/code-repositories/code-repositories-connectors-overview.md): Review scopes, permissions, and connectivity options for all code repository connectors.

| [Previous Add a Git connector](../../../../../harness-ai/use-harness-platform/connectors/code-repositories/add-a-git-connector.md) | [Next Add a GitHub connector](../../../../../harness-ai/use-harness-platform/connectors/code-repositories/add-a-github-connector.md) |

Last updated 5 days ago

Was this helpful?
```bash
ssh-keygen -t rsa -m PEM
```
```bash
ssh-keygen -t ecdsa -b 256 -f /home/user/Documents/ECDSA/key -m pem
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This topic provides settings and permissions for the platform-agnostic Git connector. For specialized connectors for popular Git platforms, like GitHub, go to [Code repositories](../../../../../harness-ai/use-harness-platform/connectors/code-repositories/code-repositories-connectors-overview.md).