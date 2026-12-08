---
title: "install-delegate-windows"
path: /harness-platform/use-harness-platform/delegates/delegate-3x-closed-beta/install-a-delegate/install-delegate-windows.md
depth: 5
in_degree: 1
out_degree: 6
images_b64: 0
---
### Quick referenceDirect link to heading(quick-reference)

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

**Important file locations:**

Item

Path

**Config File**

`C:\HarnessDelegate\config.env`

**Logs**

`C:\HarnessDelegate\logs\`

**Service Definition**

Windows Service Control Manager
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


Keep these values ready, you'll use them in the installation command.
* * *

### Download and install the delegateDirect link to heading(download-and-install-the-delegate)

#### Step 1: Download the BinaryDirect link to heading(step-1-download-the-binary)

Open **PowerShell as Administrator**:
- Press **Windows Key \+ X**
- Select **"Windows PowerShell \(Admin\)"** or **"Terminal \(Admin\)"**

Replace `<VERSION>` with the latest version \(e.g., `3.9.0`\):

In Command Prompt, use: `curl -L "https://app.harness.io/public/shared/delegates/<VERSION>/delegate-windows-amd64.exe" -o delegate`

#### Step 2: Install with CredentialsDirect link to heading(step-2-install-with-credentials)

Run the install command with the credentials you obtained from the :

If you do not specify a name, the delegate defaults to `harness-delegate`.

**Optional: Add tags for delegate selection**

Tags are useful for routing specific pipelines to this delegate:

View all available installation options
- `--account`**:** Your Harness account ID **\(required\)**
- `--token`**:** Delegate authentication token **\(required\)**
- `--url`**:** Harness server URL **\(required\)**
- `--name`**:** Custom delegate name \(default: `harness-delegate`\)
- `--tags`**:** Comma-separated tags for delegate selection \(optional\)
- `--env-file`**:** Path to config file \(default: `C:\HarnessDelegate\config.env`\)
- `--auto-restart-on-failure`**:** Auto-restart on failure \(default: true\)

**What this command creates:**
- **Workspace directory:** `C:\HarnessDelegate`
- **Configuration file:** `C:\HarnessDelegate\config.env`
- **Windows service:** Registered in Service Control Manager

#### Step 3: Start the ServiceDirect link to heading(step-3-start-the-service)

You should see a success message with the config location and log file path.

#### Step 4: Verify InstallationDirect link to heading(step-4-verify-installation)

Check the delegate status:

Or use Windows native commands:

Navigate to **Project Settings** > **Delegates** in the Harness UI. You should see your delegate with a **Connected** status.
* * *

### Additional configurationDirect link to heading(additional-configuration)

#### Update Delegate SettingsDirect link to heading(update-delegate-settings)
1. **Stop the service:** `.\delegate stop`
2. **Edit the config:** `notepad C:\HarnessDelegate\config.env`
3. **Start the service:** `.\delegate start`

#### Proxy ConfigurationDirect link to heading(proxy-configuration)

The delegate inherits system-level proxies by default, but you can set a custom proxy through the delegate config. There are several ways to configure this:

**1. Delegate Config \(Recommended\)**

Edit `C:\HarnessDelegate\config.env` and add:

**2. Per-session \(current PowerShell only\)**

**3. Persistent \(system-wide\) for all processes**

Run in elevated PowerShell:

**4. Optional \(WinHTTP stack for some Windows services\)**

**POWERSHELL VERSION COMPATIBILITY**

PowerShell versions below 7 do not support environment proxy configurations such as `http_proxy`, which the delegate sets, and only work with WinHTTP proxy configurations. Windows 2019 and 2022 ship with PowerShell 5.1, which means the Run step will not work until the WinHTTP proxy is manually configured or PowerShell is upgraded to 7\+.

Go to [Configure Delegate Proxy Settings](../../../../../harness-platform/use-harness-platform/delegates/delegate/manage-delegates/proxy/configure-delegate-proxy-settings.md) to configure the proxy.

#### Certificate ConfigurationDirect link to heading(certificate-configuration)

The delegate and containerless steps use the system-level trust store for HTTPS connectivity. Import the CA to the system store using this command:

#### Git Operations with Custom CertificatesDirect link to heading(git-operations-with-custom-certificates)

For Git operations, two different SSL channels can be used:

**1. SChannel \(Recommended\)**

The native Windows provider integrates with the Windows Certificate Store. Windows performs a revocation check on certificates, so it fails if the cert lacks a CRL/OSCP URL. The check is best-effort \(even if the URL is not working it may succeed\), but a missing URL always throws an error.

Import your corporate CA into the Windows "Trusted Root Certification Authorities":

You can also use `certmgr.msc` or `certlm.msc` to manage certificates manually. Git trusts what Windows trusts, so no file path is needed.

**2. OpenSSL**

This is the standard Git SSL backend. It uses its own CA bundle stored at `C:/Program Files/Git/mingw64/etc/ssl/certs/ca-bundle.crt`.

If using the OpenSSL channel, append your CA certificate to `C:/Program Files/Git/mingw64/etc/ssl/certs/ca-bundle.crt`.

This configuration only affects Git clone operations. Other steps or tasks will not use this certificate, and Git API requests will not use it either.

#### Manual Plugin InstallationDirect link to heading(manual-plugin-installation)

Some CI steps can run directly on the host. Harness automatically downloads required plugins, but manual installation is needed when your infrastructure lacks internet connectivity \(e.g., behind a proxy or firewall\).
1. **Download the plugin** from its source \(e.g., [drone-git v1.7.6](https://github.com/wings-software/drone-git/releases/tag/v1.7.6)\).
2. **Decompress:** `zstd.exe -d plugin-windows-amd64.zst -o plugin-windows-amd64.exe`
3. **Move to the plugins directory:**
* * *

### Manage the delegateDirect link to heading(manage-the-delegate)

Use the following commands to stop, uninstall, or upgrade the delegate:
- **Stop:** `.\delegate stop`, the service auto-starts on system reboot.
- **Uninstall:** `.\delegate uninstall`, removes service registration \(preserves config, logs, and binary\).
- **Upgrade:**
 1. **Download the new binary:** Replace the existing `delegate` file.
 2. **Stop the delegate:** `.\delegate stop`
 3. **Start the delegate:** `.\delegate start`
* * *

### Configure pipeline delegateDirect link to heading(configure-pipeline-delegate)

For the CI stages that you want to use Delegate 3.x with, `HARNESS_CI_INTERNAL_ROUTE_TO_RUNNER` and set it to `true`.

Then, as usual. Ensure that you have set **Local** as the **Infrastructure** and that the **Operating System** and **Architecture** match the delegate you installed.

### Delegate configurationDirect link to heading(delegate-configuration)

The `config.env` file location:
- **Default:** `C:\HarnessDelegate\config.env`
- **Custom workdir:** `{workdir}\config.env`

For configuration options that apply across all platforms, including stage capacity limits, graceful shutdown, containerless steps, init scripts, log rotation, metrics, and token management, go to the [Delegate Configuration Reference](../../../../../harness-platform/use-harness-platform/delegates/delegate-3x-closed-beta/install-a-delegate/configure-delegate.md).

#### Configure Custom Working DirectoryDirect link to heading(configure-custom-working-directory)

By default, the delegate stores its configuration files, logs, and cache in `C:\HarnessDelegate`.

Use the `--workdir` flag during installation:

Or set the `HARNESS_WORKDIR` environment variable before running the binary directly:

The delegate automatically creates the directory and subdirectories. Ensure the delegate process has read/write permissions for this directory.

### DebuggingDirect link to heading(debugging)

#### LogsDirect link to heading(logs)

You can find the delegate logs in the following locations:
- **Default:** `C:\HarnessDelegate\logs\delegate.log`
- **Custom workdir:** `{workdir}\logs\delegate.log`

**View logs in real time:**

### Upgrading the delegateDirect link to heading(upgrading-the-delegate)

There is currently no automated upgrade mechanism for Delegate 3.x. The upgrade process involves stopping the delegate, downloading the latest binary, and starting it again.
1. **Stop the delegate:** `.\delegate stop`
2. **Download the latest binary** from the , replacing the existing `delegate` file.
3. **Start the delegate:** `.\delegate start`

| [Previous Install a Local Delegate on Linux](../../../../../harness-platform/use-harness-platform/delegates/delegate-3x-closed-beta/install-a-delegate/install-delegate-linux.md) | [Next Install a Delegate on Kubernetes](../../../../../harness-platform/use-harness-platform/delegates/delegate-3x-closed-beta/install-a-delegate/install-kubernetes-delegate.md) |

Last updated 1 month ago

Was this helpful?
```bash
Invoke-WebRequest -Uri "https://app.harness.io/public/shared/delegates/<VERSION>/delegate-windows-amd64.exe" -OutFile delegate.exe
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
PROXY_HOST=3.139.239.136
PROXY_PORT=3128
PROXY_SCHEME=http
PROXY_USER=proxy_user
PROXY_PASSWORD=password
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

Delegate 3.x is currently in closed beta and available only to select users. Access is determined by the product team. Go to [Feature Parity](../../../../../harness-platform/use-harness-platform/delegates/delegate-3x-closed-beta/feature-parity.md) for current supported use cases.

This guide walks you through installing the Harness Delegate on a Windows machine. The delegate runs under the LocalSystem account. Skip to the to watch video instructions instead. For supported connectors, CI steps, secret managers, and module support by deployment type, go to the [Feature Parity](../../../../../harness-platform/use-harness-platform/delegates/delegate-3x-closed-beta/feature-parity.md) page, the single source of truth, kept up to date as support expands.

Go to the [Delegate 3.x Overview](../../../../../harness-platform/use-harness-platform/delegates/delegate-3x-closed-beta/delegate-overview.md) to review its architecture and how it compares to the legacy delegate.