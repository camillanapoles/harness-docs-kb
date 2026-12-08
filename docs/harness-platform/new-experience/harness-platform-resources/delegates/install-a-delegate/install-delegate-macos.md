---
title: "install-delegate-macos"
path: /harness-platform/new-experience/harness-platform-resources/delegates/install-a-delegate/install-delegate-macos.md
depth: 5
in_degree: 6
out_degree: 6
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to .
- How to as a LaunchAgent or a LaunchDaemon.
- How to , , , and .
- How to and .
- How to to use the delegate.
- How to common Docker, Colima, and mount errors.

## Before you beginDirect link to heading(before-you-begin)
- A macOS machine with an **arm64** \(Apple Silicon\) or **amd64** \(Intel\) architecture.
- Your Account ID, Delegate Token, and Harness URL. Go to to find them.
- Access to Delegate 3.x. It is in closed beta and available to selected users only.
- `sudo` access and version 1.34.0 or later of the delegate, if you install the delegate as a LaunchDaemon.
- A Docker runtime, such as Docker Desktop, Rancher Desktop, or Colima, if you plan to run container-based CI steps.

## Quick referenceDirect link to heading(quick-reference)

The following table lists the commands you use most often.

Command

Description

`./delegate install`

Install and register the service

Start the delegate service

`./delegate stop`

Stop the service gracefully

Show delegate status and details

`./delegate uninstall`

Uninstall service \(preserves config/logs\)

The following table lists the important file locations for each service mode.

Mode

Config File

Logs

Service Definition

**LaunchAgent**

`~/.harness-delegate/config.env`

`~/.harness-delegate/logs/`

`~/Library/LaunchAgents/harness-delegate.plist`

**LaunchDaemon**

`/opt/harness-delegate/config.env`

`/opt/harness-delegate/logs/`

`/Library/LaunchDaemons/harness-delegate.plist`
* * *

## Get Harness credentialsDirect link to heading(get-harness-credentials)

Before installation, obtain your Account ID, Delegate Token, and Harness URL. Perform the following steps to get them:
1. **Open Delegate settings**: In the left navigation, go to **Resources** and select **Delegates**.
2. **Create a new delegate**: Click **\+ New Delegate** and select **Docker** as your delegate type.
3. **Copy the credentials** from the `docker run` command:
  - `ACCOUNT_ID`: Your Account ID.
  - `DELEGATE_TOKEN`: Your Delegate Token.
  - `MANAGER_HOST_AND_PORT`: Your Harness URL.

Keep these values ready. You will use them in the installation command.
* * *

## Download and install the delegateDirect link to heading(download-and-install-the-delegate)

Perform the following steps to download, install, start, and verify the delegate. Step 5 applies to the LaunchAgent service mode only.

**SERVICE MODES**

The macOS delegate supports two installation modes:
- **LaunchAgent \(user service\)**: Default mode. Runs when you are logged in. Go to to enable auto-login so it starts after reboots.
- **LaunchDaemon \(system service\)**: Available in version 1.34.0\+. Runs at system boot without a GUI session. Recommended for EC2 macOS instances or environments where security policies prohibit auto-login.

### Step 1: Download the binaryDirect link to heading(step-1-download-the-binary)

Replace `<VERSION>` with the latest version, for example, `3.5.0`.

For **arm64** \(Apple Silicon\):

For **amd64** \(Intel\):

The following example downloads version 3.5.0:

### Step 2: Install with credentialsDirect link to heading(step-2-install-with-credentials)

Run the install command with the credentials you obtained from the . Select the service mode that matches your environment.

**Option A: LaunchAgent \(user service\), default**

The delegate runs as a user-level service. It starts when you log in and stops when you log out.

**Option B: LaunchDaemon \(system service\), version 1.34.0\+**

The delegate runs as a system-level service that starts at boot without requiring a GUI session. This mode is recommended for EC2 macOS instances and environments where security policies prohibit auto-login.

All LaunchDaemon operations require `sudo` because the delegate interacts with the system domain \(`/Library/LaunchDaemons/`\) instead of the user domain. The `--user` flag specifies the macOS user account the delegate process runs as.

If you do not specify a name, the delegate defaults to `harness-delegate`.

Optionally, add tags for delegate selection. Tags are useful for routing specific pipelines to this delegate:

For LaunchDaemon mode, add `sudo`, `--mode=system`, and `--user`:

View all available installation options

Run the following command to list the options:

The following options are available:
- `--account`: Your Harness account ID **\(required\)**.
- `--token`: Delegate authentication token **\(required\)**.
- `--url`: Harness server URL **\(required\)**.
- `--name`: Custom delegate name \(default: `harness-delegate`\).
- `--tags`: Comma-separated tags for delegate selection \(optional\).
- `--mode`: Service mode. Use `system` for LaunchDaemon, or omit it for the default LaunchAgent \(optional, version 1.34.0\+\).
- `--user`: macOS user account the delegate process runs as \(required when `--mode=system`\).
- `--env-file`: Path to the config file \(default: `~/.harness-delegate/config.env`\).
- `--graceful-exit-timeout`: Shutdown timeout in seconds \(default: 300\).
- `--auto-restart-on-failure`: Auto-restart on failure \(default: true\).

The install command creates the following items.

For LaunchAgent mode:
- **Workspace directory**: `~/.harness-delegate`
- **Configuration file**: `~/.harness-delegate/config.env`
- **Service definition**: `~/Library/LaunchAgents/harness-delegate.plist`

For LaunchDaemon mode:
- **Workspace directory**: `/opt/harness-delegate`
- **Configuration file**: `/opt/harness-delegate/config.env`
- **Service definition**: `/Library/LaunchDaemons/harness-delegate.plist`

### Step 3: Start the serviceDirect link to heading(step-3-start-the-service)

A success message appears with the config location and log file path.

### Step 4: Verify the installationDirect link to heading(step-4-verify-installation)

Check the delegate status:

View logs in real time for LaunchAgent mode:

Go to **Resources** -> **Delegates** in the Harness UI. Your delegate appears with a **Connected** status.

### Step 5: Enable auto-login \(LaunchAgent only\)Direct link to heading(step-5-enable-auto-login-launchagent-only)

**SKIP FOR LAUNCHDAEMON**

If you installed the delegate as a LaunchDaemon \(system service\), skip this step. The daemon starts automatically at boot without requiring a user session.

The LaunchAgent delegate runs as a user service, so enable auto-login to ensure it starts after system reboots. Perform the following steps to enable auto-login:
1. Open **System Settings** \(or **System Preferences** on older macOS versions\).
2. Go to **Users & Groups**.
3. Click the lock icon and authenticate.
4. Select **Login Options**.
5. Set **Automatic login** to your user account.
* * *

## Additional configurationDirect link to heading(additional-configuration)

You can update the delegate settings, configure your Docker runtime for container-based CI steps, set a proxy, and install plugins manually.

### Update delegate settingsDirect link to heading(update-delegate-settings)

Perform the following steps to update the delegate settings.
1. **Stop the service**: `./delegate stop`
2. **Edit the config**: `nano ~/.harness-delegate/config.env`
3. **Start the service**: `./delegate start`
1. **Stop the service**: `sudo ./delegate stop`
2. **Edit the config**: `sudo nano /opt/harness-delegate/config.env`
3. **Start the service**: `sudo ./delegate start`

### Docker configuration for container-based stepsDirect link to heading(docker-configuration-for-container-based-steps)

If you plan to use Docker with container-based CI steps on macOS, configure your Docker runtime settings to avoid permission-related issues. The delegate requires proper filesystem access between your local machine and the Docker VM.

### Docker and Rancher DesktopDirect link to heading(docker-and-rancher-desktop)

For optimal compatibility, perform the following steps to configure your Docker or Rancher Desktop preferences:
1. **Filesystem mount type**: Select **reverse-sshfs** as your mount type. Go to **Preferences** -> **Virtual Machine** -> **Volumes** tab and select reverse-sshfs instead of 9p or virtiofs.
2. **Virtual machine type**: Select **QEMU** as your emulation type. Go to **Preferences** -> **Virtual Machine** -> **Emulation** tab and select QEMU instead of VZ \(Apple Virtualization framework\).

These settings ensure proper permission mapping between your local filesystem and the Docker VM. Without them, you may encounter "Permission denied" errors when running containerized steps.

### ColimaDirect link to heading(colima)

If you are using [Colima](https://github.com/abiosoft/colima) as your Docker runtime on macOS, start it with the following recommended settings:

This command ensures the VM uses QEMU emulation and sshfs mounts, which provide the correct filesystem permission mapping needed by the delegate. The `--mount ~:w` flag grants write access to your home directory, and `--mount /private/tmp:/private/tmp:w` mounts the engine's temporary directory so the delegate can read output files written by containerized steps.

**MOUNTING /PRIVATE/TMP IS REQUIRED**

Unlike Rancher Desktop, which automatically maps system directories into the VM, Colima only mounts your home directory by default. The delegate uses `/tmp/` \(which resolves to `/private/tmp/` on macOS\) to exchange output files between containerized steps and the host. Without this mount, pipelines that export output variables from container-based steps fail with an error like:

If you still encounter this error after adding the mount flag, SSH into the Colima VM and create the directory manually:

### Proxy configurationDirect link to heading(proxy-configuration)

The delegate inherits system-level proxies by default, but you can set a custom proxy through the delegate config. Edit the delegate's `config.env` file \(go to for the path based on your service mode\) and add:

Alternatively, set environment variables:

### Manual plugin installationDirect link to heading(manual-plugin-installation)

Some CI steps can run directly on the host. Harness automatically downloads required plugins, but manual installation is needed when your infrastructure lacks internet connectivity, for example, behind a proxy or firewall.

Perform the following steps to install a plugin manually:
1. **Download the plugin** from its source, for example, [drone-git v1.7.6](https://github.com/wings-software/drone-git/releases/tag/v1.7.6).
2. **Decompress the plugin**: `zstd -d plugin-darwin-arm64.zst` \(or `plugin-darwin-amd64.zst` for Intel\).
3. **Move the plugin to the plugins directory**:
* * *

## Manage the delegateDirect link to heading(manage-the-delegate)

Use the following commands to manage the delegate service:
- **Stop**: Run `./delegate stop` to gracefully shut down the delegate. It waits up to five minutes for tasks to complete. Use `sudo ./delegate stop` for LaunchDaemon mode.
- **Uninstall**: Run `./delegate uninstall` to remove the service registration. This command preserves the config, logs, and binary.
- **Upgrade**: Perform the following steps:
 1. **Download the new binary**: Replace the existing `delegate` file.
 2. **Stop the delegate**: `./delegate stop`
 3. **Start the delegate**: `./delegate start`
* * *

## Configure pipeline delegateDirect link to heading(configure-pipeline-delegate)

For the CI stages that you want to use Delegate 3.x with, `HARNESS_CI_INTERNAL_ROUTE_TO_RUNNER` and set it to `true`.

Then, as usual. Ensure that you set **Local** as the **Infrastructure** and that the **Operating System** and **Architecture** match the delegate you installed.

**HELPER BINARY FOR CONTAINER STEPS**

For container steps, the delegate downloads a helper binary \(`hcli-linux`\) to `~/harness/bin/hcli-linux`, or to `/tmp/harness/bin/hcli-linux` if `HOME` is not set. The recommended `colima start` command \(go to the to review the mount configuration\) mounts both locations, so it is covered.

If you run the delegate as a **LaunchDaemon** \(system service\), `HOME` may be unset. Set it in `/Library/LaunchDaemons/harness-delegate.plist` under `EnvironmentVariables`:

Then reload the service:

## Delegate configurationDirect link to heading(delegate-configuration)

The `config.env` file location depends on your service mode:
- **LaunchAgent \(default\)**: `~/.harness-delegate/config.env`
- **LaunchDaemon**: `/opt/harness-delegate/config.env`
- **Custom workdir**: `{workdir}/config.env`

Go to the [Delegate Configuration Reference](../../../../../harness-platform/new-experience/harness-platform-resources/delegates/install-a-delegate/configure-delegate.md) for configuration options that apply across all platforms, including stage capacity limits, graceful shutdown, containerless steps, init scripts, log rotation, metrics, and token management.

### Configure custom working directoryDirect link to heading(configure-custom-working-directory)

By default, the delegate stores its configuration files, logs, and cache in a standard location. The default locations are:
- **LaunchAgent**: `~/.harness-delegate`
- **LaunchDaemon**: `/opt/harness-delegate`

To configure a custom working directory, use the `--workdir` flag during installation:

Or set the `HARNESS_WORKDIR` environment variable before running the binary directly:

The delegate automatically creates the directory and subdirectories. Ensure the delegate process has read and write permissions for this directory.

## DebuggingDirect link to heading(debugging)

Use the delegate logs to diagnose installation and runtime issues.

### LogsDirect link to heading(logs)

You can find the delegate logs in the following locations:
- **LaunchAgent \(default\)**: `~/.harness-delegate/logs/delegate.log`
- **LaunchDaemon**: `/opt/harness-delegate/logs/delegate.log`
- **Custom workdir**: `{workdir}/logs/delegate.log`

To view logs in real time for LaunchAgent mode, run the following command:

## Upgrade the delegateDirect link to heading(upgrading-the-delegate)

Delegate 3.x has no automated upgrade mechanism. The upgrade process involves stopping the delegate, downloading the latest binary, and starting it again.

Perform the following steps to upgrade the delegate:
1. **Stop the running delegate.**
2. **Download the latest binary** from the , replacing the existing `delegate` file.
3. **Start the delegate.**

## TroubleshootingDirect link to heading(troubleshooting)

The following sections describe common Docker, Colima, and mount errors and how to resolve them.

### Docker client not initializedDirect link to heading(docker-client-not-initialized)

If your Local \(Docker\) infrastructure stages fail with a **"docker client is not initialized"** error, the delegate is likely using the wrong Docker socket path. This commonly occurs when using Rancher Desktop as your Docker runtime, where the Docker socket symlink must be recreated after every restart.

Identify the correct Docker socket path for your runtime:

This command outputs a table showing each configured Docker context and its socket endpoint:

Find the context that matches your active Docker runtime \(marked with `*`\), and copy its `DOCKER ENDPOINT` value. Then add it to `config.env`:

Replace the path with the correct socket endpoint for your setup. Restart the delegate for the change to take effect.

**RANCHER DESKTOP USERS**

If you are using Rancher Desktop and see this error after restarting it, the Docker socket symlink may need to be recreated:

### Output variable errors with ColimaDirect link to heading(output-variable-errors-with-colima)

If a pipeline step running inside a container exports an output variable and you see an error like the following:

The delegate writes output `.env` files to `/tmp/engine/` on the host, which resolves to `/private/tmp/engine` on macOS. Colima only mounts your home directory into the underlying Lima VM by default, so the host cannot read files written by the container to this path.

Restart Colima with an explicit mount for the engine directory:

If the error persists, the `/private` directory may not exist inside the Linux VM. Create it manually:

Go to the under Additional configuration for full Colima configuration details.

### Bind mount error: hcli-linux not foundDirect link to heading(bind-mount-error-hcli-linux-not-found)

**APPLIES TO DELEGATE 3.X RUNNER**

This applies only to **Delegate 3.x \(runner\)** with **Local** as the build infrastructure.

A container-based step fails at startup with the following error:

The delegate downloads a helper binary \(`hcli-linux`\) and bind-mounts it into the step container. This error means the binary is on a host path the Docker VM cannot see.

To fix this error, start Colima with the recommended mounts so the binary's location is visible:

**ALREADY MOUNTED ONLY /PRIVATE/TMP/ENGINE?**

If you previously applied the fix in , replace the narrower `--mount /private/tmp/engine:/private/tmp/engine:w` with `--mount /private/tmp:/private/tmp:w`. The broader path covers both errors.

If the file is on a mounted path but the container still cannot see it, your VM's file sharing \(`virtiofs` with the `vz` VM type\) may be failing. Switch to QEMU and sshfs as shown above.

If you cannot change the VM configuration, first set `HOME` \(go to to find the `EnvironmentVariables` plist snippet\). Then place the binary directly inside the VM at that same home path. Repeat this only if you delete and recreate the VM \(`colima delete`\):

Use `<arch>` = `amd64` \(Intel\) or `arm64` \(Apple Silicon\), matching your VM \(check with `colima status`\).

## Next stepsDirect link to heading(next-steps)
- Go to [Feature Parity](../../../../../harness-platform/new-experience/harness-platform-resources/delegates/feature-parity.md) to review supported connectors, CI steps, secret managers, and modules.
- Go to the [Delegate 3.x Overview](../../../../../harness-platform/new-experience/harness-platform-resources/delegates/delegate-overview.md) to review its architecture and how it compares to the legacy delegate.
- Go to the [Linux](../../../../../harness-platform/new-experience/harness-platform-resources/delegates/install-a-delegate/install-delegate-linux.md) and [Windows](../../../../../harness-platform/new-experience/harness-platform-resources/delegates/install-a-delegate/install-delegate-windows.md) installation guides for other platforms.
- Go to the [Delegate Configuration Reference](../../../../../harness-platform/new-experience/harness-platform-resources/delegates/install-a-delegate/configure-delegate.md) to configure options that apply across all platforms.

| [Previous Install a Delegate](../../../../../harness-platform/new-experience/harness-platform-resources/delegates/install-a-delegate.md) | [Next Install a Local Delegate on Linux](../../../../../harness-platform/new-experience/harness-platform-resources/delegates/install-a-delegate/install-delegate-linux.md) |

Last updated 11 days ago

Was this helpful?
```bash
curl -L "https://app.harness.io/public/shared/delegates/<VERSION>/delegate-darwin-arm64" -o delegate
chmod +x delegate
```
```bash
curl -L "https://app.harness.io/public/shared/delegates/<VERSION>/delegate-darwin-amd64" -o delegate
chmod +x delegate
```
```bash
curl -L "https://app.harness.io/public/shared/delegates/3.5.0/delegate-darwin-arm64" -o delegate
```
```bash
./delegate install --account=[Your Account ID] \

          --token=[Your Delegate Token] \

          --url=[Your Harness URL] \

          --name=[Your Delegate Name]
```
```bash
sudo ./delegate install --account=[Your Account ID] \

            --mode=system \

            --user=[Your macOS Username]
```
--tags="production,macos"
```
```bash
./delegate install --help
```
```
./delegate start
```
```
sudo ./delegate start
```
```
./delegate status
```
```bash
tail -f ~/.harness-delegate/logs/delegate.log
```
```bash
tail -f /opt/harness-delegate/logs/delegate.log
```
```bash
colima start --vm-type qemu --mount-type sshfs --cpu 8 --memory 20 --mount ~:w --mount /private/tmp:/private/tmp:w
```
```
stat /tmp/engine/<hash>-output.env: no such file or directory
```
```bash
colima ssh -- sudo mkdir -p /private/tmp/engine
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
mkdir -p ~/.harness-delegate/default/plugin/drone-git/
mv plugin-darwin-* ~/.harness-delegate/default/plugin/drone-git/
chmod +x ~/.harness-delegate/default/plugin/drone-git/plugin-darwin-*
```
```
<key>HOME</key>
<string>/Users/<your-macos-username></string>
```
```
sudo launchctl unload /Library/LaunchDaemons/harness-delegate.plist
sudo launchctl load /Library/LaunchDaemons/harness-delegate.plist
```
```bash
./delegate install --account=[Account ID] \

--token=[Delegate Token] \

--url=[Harness URL] \

--workdir=/custom/path/to/workdir
```
```bash
export HARNESS_WORKDIR=/custom/path/to/workdir
./delegate server --env-file config.env
```
```
docker context ls
```
```
NAME DESCRIPTION DOCKER ENDPOINT ERROR
default Current DOCKER_HOST based configuration unix:///var/run/docker.sock
desktop-linux Docker Desktop unix:///Users/myUser/.docker/run/docker.sock
rancher-desktop * Rancher Desktop moby context unix:///Users/myUser/.rd/docker.sock
```
```
DOCKER_HOST="unix:///Users/myUser/.rd/docker.sock"
```
```bash
sudo rm /var/run/docker.sock
sudo ln -s ~/.rd/docker.sock /var/run/docker.sock
```
```bash
colima start --vm-type qemu --mount-type sshfs --mount ~:w --mount /private/tmp/engine:/private/tmp/engine:w
```
```
invalid mount config for type "bind": bind source path does not exist:
/tmp/harness/bin/hcli-linux
```
```bash
colima start --vm-type qemu --mount-type sshfs --cpu 8 --memory 20 \

--mount ~:w --mount /private/tmp:/private/tmp:w
```
```bash
colima ssh -- sudo mkdir -p /Users/<your-macos-username>/harness/bin
colima ssh -- sudo curl -L \

https://storage.googleapis.com/harness-ti/hcli/latest/hcli-linux-<arch> \

-o /Users/<your-macos-username>/harness/bin/hcli-linux
colima ssh -- sudo chmod +x /Users/<your-macos-username>/harness/bin/hcli-linux
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

**CLOSED BETA**

Delegate 3.x is in closed beta and available to selected users only. Access is determined by the product team. Go to [Feature Parity](../../../../../harness-platform/new-experience/harness-platform-resources/delegates/feature-parity.md) for supported use cases.

This topic describes how to install the Harness Delegate on a macOS machine. Go to the [Linux](../../../../../harness-platform/new-experience/harness-platform-resources/delegates/install-a-delegate/install-delegate-linux.md) and [Windows](../../../../../harness-platform/new-experience/harness-platform-resources/delegates/install-a-delegate/install-delegate-windows.md) installation guides for other platforms. For supported connectors, CI steps, secret managers, and module support by deployment type, go to [Feature Parity](../../../../../harness-platform/new-experience/harness-platform-resources/delegates/feature-parity.md), the single source of truth, which is kept up to date as support expands.

Go to the [Delegate 3.x Overview](../../../../../harness-platform/new-experience/harness-platform-resources/delegates/delegate-overview.md) to review its architecture and how it compares to the legacy delegate.