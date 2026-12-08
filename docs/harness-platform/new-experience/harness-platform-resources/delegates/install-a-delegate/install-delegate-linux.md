---
title: "install-delegate-linux"
path: /harness-platform/new-experience/harness-platform-resources/delegates/install-a-delegate/install-delegate-linux.md
depth: 5
in_degree: 5
out_degree: 5
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to .
- How to .
- How to .
- How to and .
- How to to use the delegate.

## Before you beginDirect link to heading(before-you-begin)
- A Linux machine with an **arm64** or **amd64** architecture. The provides a binary for each.
- Your Account ID, Delegate Token, and Harness URL. Go to to find them.
- Access to Delegate 3.x. It is in closed beta and available to selected users only.

## Quick referenceDirect link to heading(quick-reference)

The following table lists the commands you use most often.

Command

Description

`./delegate server --env-file config.env`

Start the delegate

Start in the background

The following table lists the important file locations.

Item

Path

**Config file**

`./config.env` \(where you created it\)

**Logs**

`./nohup-delegate.out`
* * *

## Get Harness credentialsDirect link to heading(get-harness-credentials)

Before installation, obtain your Account ID, Delegate Token, and Harness URL. Perform the following steps to get them:
1. **Open Delegate settings**: In the left navigation, go to **Resources** and select **Delegates**.
2. **Create a new delegate**: Click **\+ New Delegate** and select **Docker** as your delegate type.
3. **Copy the credentials** from the `docker run` command:
  - `ACCOUNT_ID`: Your Account ID.
  - `DELEGATE_TOKEN`: Your Delegate Token.
  - `MANAGER_HOST_AND_PORT`: Your Harness URL.

Keep these values ready. You will use them in the configuration file.
* * *

## Download and install the DelegateDirect link to heading(download-and-install-the-delegate)

Perform the following steps to download, configure, start, and verify the delegate.

### Step 1: Download the binaryDirect link to heading(step-1-download-the-binary)

Download the binary that matches your machine architecture.

For **arm64**:

For **amd64**:

### Step 2: Create the configuration fileDirect link to heading(step-2-create-configuration-file)

Create a `config.env` file with the credentials you obtained from the :

If you do not specify `HARNESS_NAME`, the delegate defaults to `harness-delegate`.

Optionally, add tags to the configuration file. Tags are useful for routing specific pipelines to this delegate:

### Step 3: Start the delegateDirect link to heading(step-3-start-the-delegate)

Run the delegate in the background:

### Step 4: Verify the installationDirect link to heading(step-4-verify-installation)

Check the logs:

Go to **Resources** -> **Delegates** in the Harness UI. Your delegate appears with a **Connected** status.
* * *

## Additional configurationDirect link to heading(additional-configuration)

You can configure a proxy for the delegate and install plugins manually when your infrastructure lacks internet connectivity.

### Proxy configurationDirect link to heading(proxy-configuration)

The delegate inherits system-level proxies by default, but you can set a custom proxy through the delegate config. Edit `config.env` and add:

Alternatively, set environment variables:

### Manual plugin installationDirect link to heading(manual-plugin-installation)

Some CI steps can run directly on the host. Harness automatically downloads required plugins, but manual installation is needed when your infrastructure lacks internet connectivity, for example, behind a proxy or firewall.

Perform the following steps to install a plugin manually:
1. **Download the plugin** from its source, for example, [drone-git v1.7.6](https://github.com/wings-software/drone-git/releases/tag/v1.7.6).
2. **Decompress the plugin**: `zstd -d plugin-linux-arm64.zst` \(or `plugin-linux-amd64.zst`\).
3. **Move the plugin to the plugins directory**:
* * *

## Manage the delegateDirect link to heading(manage-the-delegate)

Use the following commands to manage the delegate process.
- **Stop**: Find and kill the process using the `ps` and `kill` commands.
- **Upgrade**: Perform the following steps:
 1. **Download the new binary**: Replace the existing `delegate` file.
 2. **Kill the existing process.**
 3. **Start the delegate** with the command from .
* * *

## Configure pipeline delegateDirect link to heading(configure-pipeline-delegate)

For the CI stages that you want to use Delegate 3.x with, `HARNESS_CI_INTERNAL_ROUTE_TO_RUNNER` and set it to `true`.

Then, as usual. Ensure that you set **Local** as the **Infrastructure** and that the **Operating System** and **Architecture** match the delegate you installed.

## Delegate configurationDirect link to heading(delegate-configuration)

The `config.env` file location depends on how you installed the delegate:
- **Default**: The location where you created it.
- **Custom workdir**: `{workdir}/config.env`.

Go to the [Delegate Configuration Reference](../../../../../harness-platform/new-experience/harness-platform-resources/delegates/install-a-delegate/configure-delegate.md) for configuration options that apply across all platforms, including stage capacity limits, graceful shutdown, containerless steps, init scripts, log rotation, metrics, and token management.

### Configure custom working directoryDirect link to heading(configure-custom-working-directory)

By default, the delegate stores its configuration files, logs, and cache in the current working directory.

Set the `HARNESS_WORKDIR` environment variable before running the binary:

The delegate automatically creates the directory and subdirectories. Ensure the delegate process has read and write permissions for this directory.

## TroubleshootingDirect link to heading(debugging)

Use the delegate logs to diagnose installation and runtime issues.

### LogsDirect link to heading(logs)

You can find the delegate logs in the following locations:
- **Default**: `nohup-delegate.out`
- **Custom workdir**: `{workdir}/logs/delegate.log`

To view logs in real time, run the following command:

## Upgrade the delegateDirect link to heading(upgrading-the-delegate)

Delegate 3.x has no automated upgrade mechanism. The upgrade process involves stopping the delegate, downloading the latest binary, and restarting it.

Perform the following steps to upgrade the delegate:
1. **Stop the running delegate** by killing the process.
2. **Download the latest binary** from the , replacing the existing `delegate` file.
3. **Start the delegate** with the command from .

## Next stepsDirect link to heading(next-steps)
- Go to [Feature Parity](../../../../../harness-platform/new-experience/harness-platform-resources/delegates/feature-parity.md) to review supported connectors, CI steps, secret managers, and modules.
- Go to the [Delegate 3.x Overview](../../../../../harness-platform/new-experience/harness-platform-resources/delegates/delegate-overview.md) to review its architecture and how it compares to the legacy delegate.
- Go to the [Delegate Configuration Reference](../../../../../harness-platform/new-experience/harness-platform-resources/delegates/install-a-delegate/configure-delegate.md) to configure options that apply across all platforms.

| [Previous Install a Local Delegate on macOS](../../../../../harness-platform/new-experience/harness-platform-resources/delegates/install-a-delegate/install-delegate-macos.md) | [Next Install a Local Delegate on Windows](../../../../../harness-platform/new-experience/harness-platform-resources/delegates/install-a-delegate/install-delegate-windows.md) |

Last updated 11 days ago

Was this helpful?
```bash
curl -L "https://app.harness.io/public/shared/delegates/3.5.0/delegate-linux-arm64" -o delegate
chmod +x delegate
```
```bash
curl -L "https://app.harness.io/public/shared/delegates/3.5.0/delegate-linux-amd64" -o delegate
chmod +x delegate
```
```
cat > config.env <<EOF
HARNESS_ACCOUNT_ID="[Your Account ID]"
HARNESS_TOKEN="[Your Delegate Token]"
HARNESS_URL="[Your Harness URL]"
HARNESS_NAME="[Your Delegate Name]"
EOF
```
```
cat > config.env <<EOF
HARNESS_ACCOUNT_ID="[Your Account ID]"
HARNESS_TOKEN="[Your Delegate Token]"
HARNESS_URL="[Your Harness URL]"
HARNESS_NAME="[Your Delegate Name]"
HARNESS_TAGS="production,linux"
EOF
```
```bash
nohup ./delegate server --env-file config.env > nohup-delegate.out 2>&1 &
```
```bash
tail -f nohup-delegate.out
```
```
PROXY_HOST=3.139.239.136
PROXY_PORT=3128
PROXY_SCHEME=http
PROXY_USER=proxy_user
PROXY_PASSWORD=password
NO_PROXY="localhost,127.0.0.1,.corp.local,10.0.0.0/8"
```
```perl
export HTTP_PROXY="http://USER:PASSWORD@PROXY_HOST:PORT"
export HTTPS_PROXY="http://USER:PASSWORD@PROXY_HOST:PORT"
export NO_PROXY="localhost,127.0.0.1,.corp.local,10.0.0.0/8"
```
```bash
mkdir -p ./default/plugin/drone-git/
mv plugin-linux-* ./default/plugin/drone-git/
chmod +x ./default/plugin/drone-git/plugin-linux-*
```
```bash
export HARNESS_WORKDIR=/custom/path/to/workdir
./delegate server --env-file config.env
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

**CLOSED BETA**

Delegate 3.x is in closed beta and available to selected users only. Access is determined by the product team. Go to [Feature Parity](../../../../../harness-platform/new-experience/harness-platform-resources/delegates/feature-parity.md) for supported use cases.

This topic describes how to install Delegate 3.x on a Linux machine. For supported connectors, CI steps, secret managers, and module support by deployment type, go to [Feature Parity](../../../../../harness-platform/new-experience/harness-platform-resources/delegates/feature-parity.md), the single source of truth, which is kept up to date as support expands.

To understand Delegate 3.x, including architecture and how it compares to the legacy delegate, go to the [Delegate 3.x Overview](../../../../../harness-platform/new-experience/harness-platform-resources/delegates/delegate-overview.md).