---
title: "install-delegate-windows"
path: /harness-platform/new-experience/harness-platform-resources/delegates/install-a-delegate/install-delegate-windows.md
depth: 5
in_degree: 6
out_degree: 6
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to for the delegate.
- How to and verify that it is connected.
- How to , , and .
- How to and .
- How to to use the delegate.
* * *

## Quick referenceDirect link to heading(quick-reference)

The following table lists the commands that you use to manage the delegate service from PowerShell.

Command

Description

`.\delegate install`

Install and register the service

Start the delegate service

`.\delegate stop`

Stop the service gracefully

Show delegate status and details

`.\delegate uninstall`

Uninstall service \(preserves config/logs\)

The following table lists the important file locations.

Item

Path

**Config file**

`C:\HarnessDelegate\config.env`

**Logs**

`C:\HarnessDelegate\logs\`

**Service definition**

Windows Service Control Manager
* * *

## Get Harness credentialsDirect link to heading(get-harness-credentials)

Before installation, obtain your Account ID, Delegate Token, and Harness URL. Perform the following steps to obtain them:
1. **Open Delegate settings**: In the left navigation, go to **Resources** and select **Delegates**.
2. **Create a new delegate**: Click **\+ New Delegate** and select **Docker** as your delegate type.
3. **Copy the credentials** from the `docker run` command:
  - `ACCOUNT_ID`: your Account ID
  - `DELEGATE_TOKEN`: your Delegate Token
  - `MANAGER_HOST_AND_PORT`: your Harness URL

Keep these values ready. You will use them in the installation command.
* * *

## Download and install the delegateDirect link to heading(download-and-install-the-delegate)

Installing the delegate involves downloading the binary, running the install command with your credentials, starting the service, and verifying the installation.

### Step 1: Download the binaryDirect link to heading(step-1-download-the-binary)

Open **PowerShell as Administrator**:
- Use the **Windows Key \+ X** shortcut.
- Select **Windows PowerShell \(Admin\)** or **Terminal \(Admin\)**.

Replace `<VERSION>` with the latest version \(for example, `3.5.0`\):

In Command Prompt, use: `curl -L "https://app.harness.io/public/shared/delegates/<VERSION>/delegate-windows-amd64.exe" -o delegate`

### Step 2: Install with credentialsDirect link to heading(step-2-install-with-credentials)

Run the install command with the credentials you obtained in :

If you do not specify a name, the delegate defaults to `harness-delegate`.

**Optional: Add tags for delegate selection**

Tags are useful for routing specific pipelines to this delegate:

View all available installation options

Run the following command to list the installation options:

The following options are available:
- `--account`: Your Harness account ID \(required\).
- `--token`: Delegate authentication token \(required\).
- `--url`: Harness server URL \(required\).
- `--name`: Custom delegate name \(default: `harness-delegate`\).
- `--tags`: Comma-separated tags for delegate selection \(optional\).
- `--env-file`: Path to config file \(default: `C:\HarnessDelegate\config.env`\).
- `--auto-restart-on-failure`: Auto-restart on failure \(default: true\).

The install command creates the following items:
- **Workspace directory**: `C:\HarnessDelegate`
- **Configuration file**: `C:\HarnessDelegate\config.env`
- **Windows service**: Registered in Service Control Manager

### Step 3: Start the serviceDirect link to heading(step-3-start-the-service)

Run the following command to start the delegate service:

You should see a success message with the config location and log file path.

### Step 4: Verify installationDirect link to heading(step-4-verify-installation)

Check the delegate status:

Or use Windows native commands:

Go to **Resources** -> **Delegates** in the Harness UI. You should see your delegate with a **Connected** status.
* * *

## Additional configurationDirect link to heading(additional-configuration)

This section describes how to update delegate settings and configure proxies, certificates, Git operations, and plugins.

### Update delegate settingsDirect link to heading(update-delegate-settings)

Perform the following steps to update the delegate settings:
1. **Stop the service**: `.\delegate stop`
2. **Edit the config**: `notepad C:\HarnessDelegate\config.env`
3. **Start the service**: `.\delegate start`

### Proxy configurationDirect link to heading(proxy-configuration)

The delegate inherits system-level proxies by default, but you can set a custom proxy through the delegate config. You can configure a proxy in several ways.

**1. Delegate config \(recommended\)**

Edit `C:\HarnessDelegate\config.env` and add:

**2. Per-session \(current PowerShell only\)**

**3. Persistent \(system-wide\) for all processes**

Run the following commands in an elevated PowerShell:

**4. Optional \(WinHTTP stack for some Windows services\)**

**POWERSHELL VERSION COMPATIBILITY**

PowerShell versions below 7 do not support environment proxy configurations such as `http_proxy`, which the delegate sets, and only work with WinHTTP proxy configurations. Windows 2019 and 2022 ship with PowerShell 5.1, which means the Run step will not work until the WinHTTP proxy is manually configured or PowerShell is upgraded to 7\+.

To configure proxy settings, go to [Configure Delegate Proxy Settings](../../../../../harness-platform/use-harness-platform/delegates/delegate/manage-delegates/proxy/configure-delegate-proxy-settings.md).

### Certificate configurationDirect link to heading(certificate-configuration)

The delegate and containerless steps use the system-level trust store for HTTPS connectivity. Import the CA to the system store using this command:

### Git operations with custom certificatesDirect link to heading(git-operations-with-custom-certificates)

For Git operations, you can use two different SSL channels.

**1. SChannel \(recommended\)**

The native Windows provider integrates with the Windows Certificate Store. Windows performs a revocation check on certificates, so the check fails if the certificate lacks a CRL \(certificate revocation list\) or OCSP \(Online Certificate Status Protocol\) URL. The check is best-effort \(it can succeed even when the URL does not work\), but a missing URL always throws an error.

Import your corporate CA into the Windows "Trusted Root Certification Authorities" store:

You can also use `certmgr.msc` or `certlm.msc` to manage certificates manually. Git trusts what Windows trusts, so no file path is needed.

**2. OpenSSL**

This is the standard Git SSL backend. It uses its own CA bundle stored at `C:/Program Files/Git/mingw64/etc/ssl/certs/ca-bundle.crt`.

If you use the OpenSSL channel, append your CA certificate to `C:/Program Files/Git/mingw64/etc/ssl/certs/ca-bundle.crt`.

This configuration only affects Git clone operations. Other steps or tasks will not use this certificate, and Git API requests will not use it either.

### Manual plugin installationDirect link to heading(manual-plugin-installation)

Some CI steps can run directly on the host. Harness automatically downloads required plugins, but manual installation is needed when your infrastructure lacks internet connectivity \(for example, behind a proxy or firewall\). Perform the following steps to install a plugin manually:
1. **Download the plugin** from its source \(for example, [drone-git v1.7.6](https://github.com/wings-software/drone-git/releases/tag/v1.7.6)\).
2. **Decompress**: `zstd.exe -d plugin-windows-amd64.zst -o plugin-windows-amd64.exe`
3. **Move to the plugins directory**:
* * *

## Manage the delegateDirect link to heading(manage-the-delegate)

Use the following commands to manage the delegate service.
- **Stop**: `.\delegate stop` \(the service auto-starts on system reboot\).
- **Uninstall**: `.\delegate uninstall` \(removes service registration, preserving config, logs, and binary\).
- **Upgrade**: Perform the following steps:
 1. **Download the new binary**: Replace the existing `delegate` file.
 2. **Stop the delegate**: `.\delegate stop`
 3. **Start the delegate**: `.\delegate start`
* * *

## Configure pipeline delegateDirect link to heading(configure-pipeline-delegate)

For the CI stages that you want to use Delegate 3.x with, `HARNESS_CI_INTERNAL_ROUTE_TO_RUNNER` and set it to `true`.

Then, as usual. Ensure that you have set **Local** as the **Infrastructure** and that the **Operating System** and **Architecture** match the delegate you installed.

## Delegate configurationDirect link to heading(delegate-configuration)

The `config.env` file is in one of the following locations:
- **Default**: `C:\HarnessDelegate\config.env`
- **Custom workdir**: `{workdir}\config.env`

For more information about configuration options that apply across all platforms \(including stage capacity limits, graceful shutdown, containerless steps, init scripts, log rotation, metrics, and token management\), see [Delegate Configuration Reference](../../../../../harness-platform/new-experience/harness-platform-resources/delegates/install-a-delegate/configure-delegate.md).

### Configure custom working directoryDirect link to heading(configure-custom-working-directory)

By default, the delegate stores its configuration files, logs, and cache in `C:\HarnessDelegate`. Use the `--workdir` flag during installation to change this location:

Or set the `HARNESS_WORKDIR` environment variable before running the binary directly:

The delegate automatically creates the directory and subdirectories. Ensure the delegate process has read/write permissions for this directory.

## TroubleshootingDirect link to heading(debugging)

This section describes how to find delegate logs.

### LogsDirect link to heading(logs)

You can find the delegate logs in the following locations:
- **Default**: `C:\HarnessDelegate\logs\delegate.log`
- **Custom workdir**: `{workdir}\logs\delegate.log`

**View logs in real time**:

## Upgrade the delegateDirect link to heading(upgrading-the-delegate)

Delegate 3.x has no automated upgrade mechanism. The upgrade process involves stopping the delegate, downloading the latest binary, and starting it again. Perform the following steps to upgrade the delegate:
1. **Stop the delegate**: `.\delegate stop`
2. **Download the latest binary** from , replacing the existing `delegate` file.
3. **Start the delegate**: `.\delegate start`

## Next stepsDirect link to heading(next-steps)
- [Delegate Configuration Reference](../../../../../harness-platform/new-experience/harness-platform-resources/delegates/install-a-delegate/configure-delegate.md)
- [Feature Parity](../../../../../harness-platform/new-experience/harness-platform-resources/delegates/feature-parity.md)
- [Delegate 3.x Overview](../../../../../harness-platform/new-experience/harness-platform-resources/delegates/delegate-overview.md)

| [Previous Install a Local Delegate on Linux](../../../../../harness-platform/new-experience/harness-platform-resources/delegates/install-a-delegate/install-delegate-linux.md) | [Next Install a Delegate on Kubernetes](../../../../../harness-platform/new-experience/harness-platform-resources/delegates/install-a-delegate/install-kubernetes-delegate.md) |

Last updated 11 days ago

Was this helpful?
```bash
Invoke-WebRequest -Uri "https://app.harness.io/public/shared/delegates/<VERSION>/delegate-windows-amd64.exe" -o delegate
```
```bash
.\delegate install --account=[Your Account ID] `
            --token=[Your Delegate Token] `
            --url=[Your Harness URL] `
            --name=[Your Delegate Name]
```
```bash
.\delegate install --account=[Your Account ID] `
         --token=[Your Delegate Token] `
         --url=[Your Harness URL] `
         --name=[Your Delegate Name] `
         --tags="production,windows"
```
```bash
.\delegate install --help
```
```
.\delegate start
```
```
.\delegate status
```
```powershell
Get-Service "harness-delegate"
```
```bash
Get-Content -Path "C:\HarnessDelegate\logs\delegate.log" -Tail 10 -Wait
```
```
PROXY_HOST=<PROXY_HOST>
PROXY_PORT=3128
PROXY_SCHEME=http
PROXY_USER=<PROXY_USER>
PROXY_PASSWORD=<PROXY_PASSWORD>
NO_PROXY="localhost,127.0.0.1,.corp.local,10.0.0.0/8"
```
```php
$env:HTTP_PROXY = "http://USER:PASSWORD@PROXY_HOST:PORT"
$env:HTTPS_PROXY = "http://USER:PASSWORD@PROXY_HOST:PORT"
$env:NO_PROXY  = "localhost,127.0.0.1,.corp.local,10.0.0.0/8"
```
```perl
setx /M HTTP_PROXY "http://USER:PASSWORD@PROXY_HOST:PORT"
setx /M HTTPS_PROXY "http://USER:PASSWORD@PROXY_HOST:PORT"
setx /M NO_PROXY  "localhost,127.0.0.1,.corp.local,10.0.0.0/8"
```
```
netsh winhttp set proxy proxy-server="http=PROXY_HOST:PORT;https=PROXY_HOST:PORT" bypass-list="localhost;127.0.0.1;*.corp.local"
```
```bash
Import-Certificate -FilePath "C:\path\corp-root.cer" -CertStoreLocation Cert:\LocalMachine\Root
```
```bash
git config --global http.sslBackend schannel
```
```bash
git config --global http.sslBackend openssl
```
```bash
New-Item -ItemType Directory -Force -Path "C:\HarnessDelegate\default\plugin\drone-git\"
Move-Item plugin-windows-amd64.exe "C:\HarnessDelegate\default\plugin\drone-git\"
```
```bash
.\delegate install --account=[Account ID] `
          --token=[Delegate Token] `
          --url=[Harness URL] `
          --name=[Your Delegate Name] `
          --workdir=C:\custom\path\to\workdir
```
```php
$env:HARNESS_WORKDIR="C:\custom\path\to\workdir"
.\delegate server --env-file config.env
```
```bash
Get-Content -Path "C:\HarnessDelegate\logs\delegate.log" -Tail 20 -Wait
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

**CLOSED BETA**

Delegate 3.x is in closed beta and available to selected users only. Access is determined by the product team. Go to [Feature Parity](../../../../../harness-platform/new-experience/harness-platform-resources/delegates/feature-parity.md) for current supported use cases.

This topic describes how to install the Harness Delegate on a Windows machine. The delegate runs under the LocalSystem account. For supported connectors, CI steps, secret managers, and module support by deployment type, go to [Feature Parity](../../../../../harness-platform/new-experience/harness-platform-resources/delegates/feature-parity.md), which is the single source of truth and is kept up to date as support expands.

To understand Delegate 3.x, including architecture and how it compares to the legacy delegate, go to the [Delegate 3.x Overview](../../../../../harness-platform/new-experience/harness-platform-resources/delegates/delegate-overview.md).