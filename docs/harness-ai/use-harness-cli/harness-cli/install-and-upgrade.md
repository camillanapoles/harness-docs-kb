---
title: "or"
path: /harness-ai/use-harness-cli/harness-cli/install-and-upgrade.md
depth: 3
in_degree: 18
out_degree: 2
images_b64: 0
---
# or
source ~/.bashrc
```
```
irm https://raw.githubusercontent.com/harness/cli/main/install.ps1 | iex
```
```php
# Non-interactive install
$env:HARNESS_NONINTERACTIVE=1; irm https://raw.githubusercontent.com/harness/cli/main/install.ps1 | iex

# Core binary only, non-interactive
$env:HARNESS_NONINTERACTIVE=1; $env:HARNESS_CORE_ONLY=1; irm https://raw.githubusercontent.com/harness/cli/main/install.ps1 | iex
```
```bash
brew install --cask harness/tap/harness-cli
```
```bash
brew upgrade --cask harness/tap/harness-cli
```
```bash
# Install only the core CLI
curl -fsSL https://raw.githubusercontent.com/harness/cli/main/install.sh | \

sh -s -- --core

# Install to a custom location without prompts
curl -fsSL https://raw.githubusercontent.com/harness/cli/main/install.sh | \

sh -s -- --non-interactive --install-dir /usr/local/bin
```
```bash
harness install cli # upgrade to latest
harness install cli --version v1.2.3 # install a specific version
harness install cli --check # print the resolved version without installing
harness install cli --force # reinstall even if already up to date
harness install cli --core-only # upgrade core binary only, skip module updates
```
```
harness install module <module_name>
harness install plugin <plugin_name>
```
```
harness install module har
```
```
harness list module
harness list plugin
harness get plugin <plugin_name>
```
```
harness install plugin har # by name
harness install plugin harness/cli # GitHub org/repo
harness install plugin https://example.com/my-plugin.tar.gz # remote URL
harness install plugin ./my-plugin.tar.gz # local archive
harness install plugin all # reinstall all installed plugins
```
```
harness list plugin
harness get plugin <name>
```
```
harness debug update_check
```
```bash
rm "$(command -v harness)" "$(command -v harness-har)" 2>/dev/null
```
```bash
rm -rf ~/.harness
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The Harness CLI is distributed as a self-contained binary for macOS, Linux \(amd64 and arm64\), and Windows. This guide explains how to install, upgrade, and uninstall the CLI.
* * *

## What you will learn in this topicDirect link to heading(what-you-will-learn-in-this-topic)

By the end of this guide, you will be able to:
- Install the Harness CLI on macOS, Linux, or Windows using the automated installer, Homebrew, or a release archive.
- Customize the installation for CI/CD systems, containers, and non-standard installation paths.
- Upgrade to the latest release or install a specific version.
- Install or upgrade an individual module or external plugin.
- Inspect what an in-place upgrade would do before you run it.
- Install or upgrade CLI modules and plugins.
- Remove the CLI and its local configuration.
* * *

## Before you beginDirect link to heading(before-you-begin)

Make sure you have:
- macOS, Linux \(amd64 or arm64\), or Windows.
- Bash or Zsh \(macOS/Linux\), or PowerShell \(Windows\).
- Network access to download binaries and release metadata.
* * *

### Install the CLIDirect link to heading(install-the-cli)

**OPEN SOURCE**

**The Harness CLI is open source.**
- View the source code on [GitHub](https://github.com/harness/cli).
- For the complete list of supported commands, see the [command reference](https://github.com/harness/cli/wiki/Command-Reference).
- Download specific versions from the [releases](https://github.com/harness/cli/releases) page.

We welcome contributions. To report bugs or request features, open an [issue](https://github.com/harness/cli/issues). To contribute code, submit a [pull request](https://github.com/harness/cli/pulls).

#### macOS and LinuxDirect link to heading(macos-and-linux)

Run the installer:

The installer:
- Installs the `harness` and `harness-har` binaries to `~/.local/bin`.
- Adds the installation directory to your `PATH` if necessary.
- Configures shell completions for supported shells.

Verify the installation:

If the `harness` command is not available immediately after installation, restart your shell or reload your shell configuration:

#### WindowsDirect link to heading(windows)

Run the installer in PowerShell:

The installer places the binaries in `%LOCALAPPDATA%\Programs\harness` and optionally adds them to `PATH`.

To customize the installation in PowerShell:

Windows installer flags: `-InstallDir`, `-Version`, `-Core`, `-NonInteractive`, `-NoVerify`.

For air-gapped or mirrored environments, set `HARNESS_INSTALL_BASE_URL` to point the Windows installer at an internal mirror before running it.

#### HomebrewDirect link to heading(homebrew)

If you use Homebrew on macOS, install the CLI with:

This installs the core binary only. To upgrade a Homebrew installation:
* * *

### Customize the installationDirect link to heading(customize-the-installation)

Pass installer options after `sh -s --`:

Flag

Description

`--install-dir <path>`

Installs the binaries to a custom directory.

`--core`

Installs only the `harness` binary.

`--non-interactive`

Suppresses prompts for automated environments such as CI/CD pipelines and containers.

`--no-verify`

Skips checksum verification after download.
* * *

### Install manuallyDirect link to heading(install-manually)

If you prefer not to use the installer, download the appropriate release archive from [GitHub Releases](https://github.com/harness/cli/releases), extract the archive, and place the binaries in a directory that is included in your `PATH`.
* * *

### Upgrade the CLIDirect link to heading(upgrade-the-cli)

The CLI can update itself without rerunning the installer:

`--version <v>`

Version to install. Defaults to `latest`.

Directory to install the core binary into. Defaults to `~/.local/bin`. Must match where the currently running `harness` binary lives; if it does not, the command exits with an error rather than installing a second copy elsewhere.

`--force`

Install even if the current version is already up to date.

`--check`

Print the resolved version without installing. Exits `1` if the version is not found.

`--core-only`

Upgrade the core binary only and skip module updates.
* * *

### Install and upgrade modules and pluginsDirect link to heading(install-and-upgrade-modules-and-plugins)

The Harness CLI is built around installable modules \(first-party\) and plugins \(third-party or custom\). Use `harness install module` and `harness install plugin` to manage them. Modules and external plugins ship as separate binaries that `harness` dispatches to transparently.

`harness install cli` upgrades the `harness` binary and every installed module in one shot. Add `--core-only` to upgrade the core binary and leave the modules untouched.

#### ModuleDirect link to heading(module)

For example, install the Artifact Registry module on its own:

To review what is installed:

#### PluginsDirect link to heading(plugins)

List and inspect installed plugins:
* * *

### Check what an upgrade would doDirect link to heading(check-what-an-upgrade-would-do)

Probe the release manifest and report the actions an in-place upgrade would take, without changing anything on disk.
* * *

### Uninstall the CLIDirect link to heading(uninstall-the-cli)

Remove the binaries:

Remove the CLI configuration directory:

Removing the configuration directory also deletes saved profiles, credentials, and CLI settings.
* * *

### Next stepsDirect link to heading(next-steps)

With the CLI installed, log in and set up a profile before you run your first command.
- [Authenticate](../../../harness-ai/use-harness-cli/harness-cli/authenticate.md): Log in and set up your first profile.
- [Harness CLI overview](../../../harness-ai/use-harness-cli/harness-cli/harness-cli-overview.md): Understand the command structure.

| [Previous Overview](../../../harness-ai/use-harness-cli/harness-cli/harness-cli-overview.md) | [Next Authenticate](../../../harness-ai/use-harness-cli/harness-cli/authenticate.md) |

Last updated 1 month ago

Was this helpful?
```bash
curl -fsSL https://raw.githubusercontent.com/harness/cli/main/install.sh | sh
```
```
harness version
```
```
source ~/.zshrc