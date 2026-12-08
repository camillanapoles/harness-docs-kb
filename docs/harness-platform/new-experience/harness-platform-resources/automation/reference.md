---
title: "reference"
path: /harness-platform/new-experience/harness-platform-resources/automation/reference.md
depth: 4
in_degree: 1
out_degree: 3
images_b64: 0
---
### SynopsisDirect link to heading(synopsis)

```bash
Harness CLI is a tool to interact with Harness Resources.

Find more information at: https://developer.harness.io/docs/

Usage:
 hc [command]

VERSION:
  1.0.0 (Built with go1.24.9)

Available Commands:
 artifact  Manage Harness Artifacts
 auth    Authentication commands for Harness CLI
 completion Generate the autocompletion script for the specified shell
 help    Help about any command
 registry  Manage Harness Artifact Registries
 upgrade   Upgrade hc to the latest version
 version   Print the version number of hc

Flags:
   --account string     Account (overrides saved config)
   --api-url string     Base URL for the API (overrides saved config)
   --format string      Format of the result (default "table")
 -h, --help          help for hc
   --org string       Org (overrides saved config)
   --profile string     Name of profile to capture. One of (none|cpu|heap|goroutine|threadcreate|block|mutex) (default "none")
   --profile-output string  Name of the file to write the profile to (default "profile.pprof")
   --project string     Project (overrides saved config)
   --token string      Authentication token (overrides saved config)
 -v, --verbose         Enable verbose logging to console

Use "hc [command] --help" for more information about a command.
```
### DescriptionDirect link to heading(description)

The new Harness CLI \(`hc`\) provides a modern, unified interface for managing Harness resources across the platform, with comprehensive support.

### CommandsDirect link to heading(commands)

`hc auth` - Manage authentication with Harness services \(login, logout, status\)

`hc registry` - Manage Harness Artifact Registries \(create, list, get, delete, migrate\)

`hc artifact` - Manage artifacts in Harness Artifact Registry \(list, push, pull, delete\)

`hc upgrade` - Upgrade hc to the latest version

`hc version` - Print the version number of hc

`hc completion` - Generate autocompletion scripts for your shell \(bash, zsh, fish, powershell\)

`hc help` - Show help for any command

### Global flagsDirect link to heading(global-flags)

`--account` - Account ID \(overrides saved config\)

`--api-url` - Base URL for the API \(overrides saved config\)

`--format` - Format of the result: `table` \(default\), `json`, or `yaml`

`--org` - Organization ID \(overrides saved config\)

`--profile` - Name of profile to capture: `none` \(default\), `cpu`, `heap`, `goroutine`, `threadcreate`, `block`, `mutex`

`--profile-output` - Name of the file to write the profile to \(default: `profile.pprof`\)

`--project` - Project ID \(overrides saved config\)

`--token` - Authentication token \(overrides saved config\)

`-h, --help` - Show help for hc

`-v, --verbose` - Enable verbose logging to console

### Local command optionsDirect link to heading(local-command-options)

#### 1. hc auth commandsDirect link to heading(id-1-hc-auth-commands)

#### 2. hc registry commandsDirect link to heading(id-2-hc-registry-commands)

**To review detailed examples and usage guides**, go to [Manage Artifacts & Registries](https://app.gitbook.com/s/6p7kagx6lOgVXV11Eevj/use-artifact-registry/artifact-registry-cli/manage-artifacts-registries).

#### 3. hc artifact commandsDirect link to heading(id-3-hc-artifact-commands)

#### 4. hc upgrade commandDirect link to heading(id-4-hc-upgrade-command)

#### 5. hc version commandDirect link to heading(id-5-hc-version-command)

#### 6. hc completion commandDirect link to heading(id-6-hc-completion-command)

### FilesDirect link to heading(files)

The CLI stores authentication credentials and configuration securely on your local machine after running `hc auth login`.

### AuthorDirect link to heading(author)

The Harness CLI v1 is developed and maintained by Harness, Inc.

### LicenseDirect link to heading(license)

Harness CLI is released under the terms of the [MIT License](https://github.com/harness/harness-cli/blob/develop/LICENSE).

### Related conceptsDirect link to heading(see-also)
- [Install and Configure Harness CLI](../../../../harness-platform/new-experience/harness-platform-resources/automation/install.md)
- [Harness CLI Examples](https://github.com/harness/harness-developer-hub/tree/main/3k-docs/platform/harness-platform-resources/automation/cli/examples.md)

| [Previous Install and Configure Harness CLI](../../../../harness-platform/new-experience/harness-platform-resources/automation/install.md) | [Next Git Experience](../../../../harness-platform/new-experience/harness-platform-resources/git-experience.md) |

Last updated 5 days ago

Was this helpful?
```
AVAILABLE COMMANDS:
  login    Login to Harness
  logout   Logout from Harness
  status   Check authentication status
```
```go
AVAILABLE COMMANDS:
  configure  Configure package manager clients
  delete   Delete a registry
  fw     Firewall and security commands
  get     Get registry details
  list    List all registries
  metadata  Manage registry metadata
  migrate   Start a migration based on configuration
```
```go
AVAILABLE COMMANDS:
  copy    Copy an artifact package version to another registry
  delete   Delete an artifact or specific version
  get     Get artifact details
  list    List all packages
  metadata  Manage artifact metadata
  pull    Pull artifacts from Harness Artifact Registry
  push    Push artifacts to Harness Artifact Registry
```
```bash
USAGE:
  hc upgrade [flags]

FLAGS:
  --pre-release  Include pre-release versions
```
```
USAGE:
  hc version
```
```
AVAILABLE COMMANDS:
  bash    Generate the autocompletion script for bash
  fish    Generate the autocompletion script for fish
  powershell Generate the autocompletion script for powershell
  zsh     Generate the autocompletion script for zsh
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

**DEPRECATION NOTICE**

**Harness CLI \(**`hc`**\) v1.x.x will be deprecated and will reach end of life in a future release**.

We recommend migrating to the new version of [**Harness CLI**](../../../../harness-platform/use-harness-cli/harness-cli/harness-cli-overview.md) to continue receiving the latest features, improvements, and official support.

Documentation containing information about all available commands and options within the Harness CLI v1 \(`hc`\) utility tool.