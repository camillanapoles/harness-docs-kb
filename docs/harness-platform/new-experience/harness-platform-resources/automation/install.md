---
title: "install"
path: /harness-platform/new-experience/harness-platform-resources/automation/install.md
depth: 4
in_degree: 2
out_degree: 4
images_b64: 0
---
### InstallationDirect link to heading(installation)

Install the Harness CLI on Unix-based systems \(macOS, Linux\) using the following command:

```
curl https://raw.githubusercontent.com/harness/harness-cli/v2/install | sh
```
This script will download and install the latest version of the CLI to your system.

### Version checkDirect link to heading(version-check)

After installing the CLI, verify the installation by checking the version:

Example output:

### Upgrade to latest versionDirect link to heading(upgrade-to-latest-version)

To ensure you have the latest features and bug fixes, upgrade the Harness CLI to the latest version:

### Authentication setupDirect link to heading(authentication-setup)

To authenticate the CLI with your Harness account, use the login command:

You will be prompted to provide the following details:
- **URL**: Your Harness platform URL
- **API Token Key**: Your personal access token or API key \([learn how to create API keys](../../../../harness-platform/new-experience/harness-platform-resources/automation/api/add-and-manage-api-keys.md)\)
- **Account ID**: Your Harness account identifier
- **Organization ID**: Your organization identifier \(optional\)
- **Project ID**: Your project identifier \(optional\)

Once authenticated, the CLI will store your credentials securely for subsequent commands.

**GETTING HELP**

Use `hc [command] --help` to get more information about any command. This will display available options, flags, and usage examples for the specified command.

### Basic verificationDirect link to heading(basic-verification)

After authentication, verify your connection by performing a basic operation, for example, listing your registries:

This command should display your available registries, confirming a successful connection.

### Use the CLI binaryDirect link to heading(using-the-cli-binary)

If you have downloaded the CLI binary directly, you may need to run it using `./hc` from the directory where it is located:

### Add to PATHDirect link to heading(adding-to-path)

To use `hc` from anywhere without the `./` prefix, add the CLI binary to your system PATH:

**macOS/Linux:**
1. Move the binary to a directory in your PATH \(e.g., `/usr/local/bin`\):
2. Make sure it is executable:
3. Verify you can now use `hc` from anywhere:

**Alternative: Add to PATH without moving**

If you prefer to keep the binary in its current location, add that directory to your PATH:

To make this permanent, add the above line to your shell configuration file \(`~/.bashrc`, `~/.zshrc`, or `~/.bash_profile`\).

### Related conceptsDirect link to heading(related-concepts)
- [Harness CLI overview](../../../../harness-platform/use-harness-cli/harness-cli/harness-cli-overview.md)
- [Add and manage API keys](../../../../harness-platform/new-experience/harness-platform-resources/automation/api/add-and-manage-api-keys.md)

| [Previous Advanced Terraform onboarding](../../../../harness-platform/new-experience/harness-platform-resources/automation/terraform-provider/advanced-terraform-onboarding.md) | [Next Harness CLI Reference](../../../../harness-platform/new-experience/harness-platform-resources/automation/reference.md) |

Last updated 5 days ago

Was this helpful?
```
hc version dev
Built with go1.24.9
```
```
hc upgrade
```
```
hc auth login
```
```bash
hc registry list --org devrel --project sd1
```
```
./hc version
```
```
sudo mv hc /usr/local/bin/
```
```
sudo chmod +x /usr/local/bin/hc
```
```php
export PATH=$PATH:/path/to/directory/containing/hc
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

**DEPRECATION NOTICE**

**Harness CLI \(**`hc`**\) v1.x.x will be deprecated and will reach end of life in a future release**.

We recommend migrating to the new version of [**Harness CLI**](../../../../harness-platform/use-harness-cli/harness-cli/harness-cli-overview.md) to continue receiving the latest features, improvements, and official support.

**IMPORTANT NOTE**

`hc` v1.x.x CLI is specific to Artifact Registry workflows only.

For a unified CLI experience across the Harness platform, use the new [**Harness CLI**](../../../../harness-platform/use-harness-cli/harness-cli/harness-cli-overview.md), which supports automation, resource management, and extensibility across all Harness modules.

**Harness CLI \(**`hc`**\) v1.x.x** is a command-line interface that only works with **Harness Artifact Registry** workflows. It enables you to manage artifact registry resources and automate common artifact management tasks directly from your terminal.

This section covers installation, configuration, and upgrade of the Harness CLI for Artifact Registry workflows.