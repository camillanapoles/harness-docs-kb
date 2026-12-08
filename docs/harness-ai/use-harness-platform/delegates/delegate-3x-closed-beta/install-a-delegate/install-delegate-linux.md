---
title: "install-delegate-linux"
path: /harness-ai/use-harness-platform/delegates/delegate-3x-closed-beta/install-a-delegate/install-delegate-linux.md
depth: 5
in_degree: 4
out_degree: 5
images_b64: 0
---
### Quick referenceDirect link to heading(quick-reference)

Command

Description

`./delegate server --env-file config.env`

Start the delegate

Start in the background

**Important file locations:**

Item

Path

**Config File**

`./config.env` \(where you created it\)

**Logs**

`./nohup-delegate.out`
* * *

### Before you beginDirect link to heading(get-harness-credentials)

Before installation, obtain your Account ID, Delegate Token, and Harness URL.

Get credentials for Delegate 3.x
1. **Open Delegate settings:** In the left nav, click **Project Settings**, then under **Project-level Resources**, click **Delegates**.
2. **Create a new delegate:** Click **\+ New Delegate** and choose **Docker** as your delegate type.
3. **Copy the credentials** from the `docker run` command:
  - `ACCOUNT_ID` → Your Account ID
  - `DELEGATE_TOKEN` → Your Delegate Token
  - `MANAGER_HOST_AND_PORT` → Your Harness URL


Keep these values ready, you'll use them in the configuration file.
* * *

### Download and install the delegateDirect link to heading(download-and-install-the-delegate)

#### Step 1: Download the BinaryDirect link to heading(step-1-download-the-binary)

For **arm64**:

For **amd64**:

#### Step 2: Create Configuration FileDirect link to heading(step-2-create-configuration-file)

Create a `config.env` file with the credentials you obtained from the :

If you do not specify `HARNESS_NAME`, the delegate defaults to `harness-delegate`.

**Optional: Add tags**

Tags are useful for routing specific pipelines to this delegate:

#### Step 3: Start the DelegateDirect link to heading(step-3-start-the-delegate)

Run in the background:

#### Step 4: Verify InstallationDirect link to heading(step-4-verify-installation)

Check the logs:

Navigate to **Project Settings** > **Delegates** in the Harness UI. You should see your delegate with a **Connected** status.
* * *

### Additional configurationDirect link to heading(additional-configuration)

#### Proxy ConfigurationDirect link to heading(proxy-configuration)

The delegate inherits system-level proxies by default, but you can set a custom proxy through the delegate config. Edit `config.env` and add:

Alternatively, set environment variables:

#### Manual Plugin InstallationDirect link to heading(manual-plugin-installation)

Some CI steps can run directly on the host. Harness automatically downloads required plugins, but manual installation is needed when your infrastructure lacks internet connectivity \(e.g., behind a proxy or firewall\).
1. **Download the plugin** from its source \(e.g., [drone-git v1.7.6](https://github.com/wings-software/drone-git/releases/tag/v1.7.6)\).
2. **Decompress:** `zstd -d plugin-linux-arm64.zst` \(or `plugin-linux-amd64.zst`\).
3. **Move to the plugins directory:**
* * *

### Manage the delegateDirect link to heading(manage-the-delegate)

Use the following commands to stop or upgrade the delegate:
- **Stop:** Find and kill the process using `ps` and `kill` commands.
- **Upgrade:**
 1. **Download the new binary:** Replace the existing `delegate` file.
 2. **Kill the existing process.**
 3. **Start with the command** from .
* * *

### Configure pipeline delegateDirect link to heading(configure-pipeline-delegate)

For the CI stages that you want to use Delegate 3.x with, `HARNESS_CI_INTERNAL_ROUTE_TO_RUNNER` and set it to `true`.

Then, as usual. Ensure that you have set **Local** as the **Infrastructure** and that the **Operating System** and **Architecture** match the delegate you installed.

### Delegate configurationDirect link to heading(delegate-configuration)

The `config.env` file location:
- **Default:** Location where you created it
- **Custom workdir:** `{workdir}/config.env`

For configuration options that apply across all platforms, including stage capacity limits, graceful shutdown, containerless steps, init scripts, log rotation, metrics, and token management, go to the [Delegate Configuration Reference](../../../../../harness-ai/use-harness-platform/delegates/delegate-3x-closed-beta/install-a-delegate/configure-delegate.md).

#### Configure Custom Working DirectoryDirect link to heading(configure-custom-working-directory)

By default, the delegate stores its configuration files, logs, and cache in the current working directory.

Set the `HARNESS_WORKDIR` environment variable before running the binary:

The delegate automatically creates the directory and subdirectories. Ensure the delegate process has read/write permissions for this directory.

### DebuggingDirect link to heading(debugging)

#### LogsDirect link to heading(logs)

You can find the delegate logs in the following locations:
- **Default:** `nohup-delegate.out`
- **Custom workdir:** `{workdir}/logs/delegate.log`

**View logs in real time:**

### Upgrading the delegateDirect link to heading(upgrading-the-delegate)

There is currently no automated upgrade mechanism for Delegate 3.x. The upgrade process involves stopping the delegate, downloading the latest binary, and restarting it.
1. **Stop the running delegate** \(kill the process\).
2. **Download the latest binary** from the , replacing the existing `delegate` file.
3. **Start the delegate** using the command from .

| [Previous Install a Local Delegate on macOS](../../../../../harness-ai/use-harness-platform/delegates/delegate-3x-closed-beta/install-a-delegate/install-delegate-macos.md) | [Next Install a Local Delegate on Windows](../../../../../harness-ai/use-harness-platform/delegates/delegate-3x-closed-beta/install-a-delegate/install-delegate-windows.md) |

Last updated 1 month ago

Was this helpful?
```bash
curl -L "https://app.harness.io/public/shared/delegates/3.9.0/delegate-linux-arm64" -o delegate
chmod +x delegate
```
```bash
curl -L "https://app.harness.io/public/shared/delegates/3.9.0/delegate-linux-amd64" -o delegate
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

Delegate 3.x is currently in closed beta and available only to select users. Access is determined by the product team. Go to [Feature Parity](../../../../../harness-ai/use-harness-platform/delegates/delegate-3x-closed-beta/feature-parity.md) for current supported use cases.

This guide walks you through installing Delegate 3.x on a Linux machine. Skip to the to watch video instructions instead. For supported connectors, CI steps, secret managers, and module support by deployment type, go to the [Feature Parity](../../../../../harness-ai/use-harness-platform/delegates/delegate-3x-closed-beta/feature-parity.md) page, the single source of truth, kept up to date as support expands.

Go to the [Delegate 3.x Overview](../../../../../harness-ai/use-harness-platform/delegates/delegate-3x-closed-beta/delegate-overview.md) to understand Delegate 3.x architecture and how it compares to the legacy delegate.