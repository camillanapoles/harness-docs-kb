---
title: "Replace the <traceable-api-token> and <traceable-server> placeholders with the actual values"
path: /web-application-and-api-protection/api-security-testing/ast-basics-and-workflow/runners-and-cli/cli-pre-checks-and-installation.md
depth: 4
in_degree: 8
out_degree: 6
images_b64: 0
---
## What you will learn in this topicDirect link to heading(what-will-you-learn-in-this-topic)

By the end of this topic, you will be able to understand:
- The steps to install the CLI on your system.
- The commands and options available after installation.
* * *

## Before you beginDirect link to heading(before-you-begin)

Make a note of the following before you install the CLI:
- Make sure that the software and hardware requirements are met. Go to [Software and Hardware Requirements](../../../../web-application-and-api-protection/api-security-testing/ast-basics-and-workflow/runners-and-cli/software-and-hardware-requirements.md) for details.
- Make sure you generate a platform access token. Go to [Public APIs](../../../../web-application-and-api-protection/settings/public-apis.md) for details.
- Make sure you have administrative-level access. Go to [Role-Based Access Control \(RBAC\)](../../../../web-application-and-api-protection/settings/configuration/teams/role-based-access-control-rbac.md) for details.
* * *

## Steps to install the CLIDirect link to heading(steps-to-install-the-cli)
1. Download the latest package and installation script:
```
curl -0 https://downloads.traceable.ai/cli/release/v2/install.sh
```
2. Execute the command below to install the CLI:
```
bash install.sh --service --token <traceable-api-token> --server <traceable-server>
# Replace the <traceable-api-token> and <traceable-server> placeholders with the actual values
```
3. Execute the following command to perform pre-checks:
```
traceable preflight
```
As part of the above command, Traceable checks the status of the following components:
  - OS version
  - User info
  - Write access
  - Disk capacity
  - Memory capacity
  - CPU capacity
  - Fork capabilities
  - Internet connectivity
  - Traceable server reachability
4. Execute the following command to verify the CLI installation:
```
traceable version
```
To upgrade the CLI, repeat the steps above. Re-running the script replaces the binary in place and preserves your configuration, credentials, and hooks.
* * *

## Traceable commands and optionsDirect link to heading(traceable-commands-and-options)

Traceable provides the following commands and options that you can use with the CLI:

| Core command     | Command                                                                 | Sub-command            | Flags                                                           |
| --------------------- | ---------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------- | ------------------------------------------------------------------------------------------------------------------------- |
| `ast`         | `hook`                                                                  | `test`               | `--hook-file`                                                       |
| `plugins`       | -                                                                    | general CLI options         |                                                              |
| `scan`        | `initAndRun`                                                               | `-n` / `--scan-name` override flags |                                                              |
| `queue`        | `-n` / `--scan-name` `--scan-id` `--runner-ids` `--runner-name` `--runner-labels` `--wait` `--wait-timeout` `--exit-code` override flags |                   |                                                              |
| `report`       | `--id` `--output-format` `--output-file` `--wait` `--exit-code`                                     |                   |                                                              |
| `getEvaluationResult` | `--id`                                                                  |                   |                                                              |
| `code`        | `apis`                                                                  | -                 | `-cp` / `--code-path` `-cl` / `--code-language` `-bp` / `--binary-path` `-ml` / `--memory-limit` `-a` / `--artifact-path` |
| `login`        | -                                                                    | -                 | `--clean` `--config-file`                                                 |
| `preflight`      | -                                                                    | -                 | `-c` / `--check`                                                     |
| `runner`       | `start`                                                                 | -                 | `--runner-name` `--runner-labels` `--environment-ids`                                   |
| `stop`        | -                                                                    | general CLI options         |                                                              |
| `version`       | -                                                                    | -                 | -                                                            |

`-n` / `--scan-name` and `--scan-id` are mutually exclusive, and you must provide at least one of them. Go to [Run a Scan from the CLI](../../../../web-application-and-api-protection/api-security-testing/ast-basics-and-workflow/run-scan-from-cli.md) to learn about how the scan commands fit together in a pipeline and the exit codes they return.

### General CLI optionsDirect link to heading(general-cli-options)

In addition to the flags in the table above, the following options are available on every command. They control how the CLI connects to the platform and how much it logs per invocation, and they take precedence over the equivalent values in `config.yaml`. The following table describes the available options:

Flag

Description

`--config-file <path>`

The custom configuration file path.

`--set-config <key=value>`

Sets an arbitrary configuration value by its fully qualified name.

`-l` /`--loglevel <level>`

The log verbosity. The supported values are DEBUG, INFO, WARNING, and ERROR.

`--token <token>`

The platform access token.

`-h` / `--traceable-server <url>`

The platform URL.

For the proxy, TLS, and log retention settings that these options do not cover, configure the `clients` and `logging` sections of `config.yaml` directly. Go to for details.

### Scan override flagsDirect link to heading(scan-override-flags)

The override flags act on scan runs from the CLI. They can change the target URL, authentication, or API specification of a single scan run without editing the scan on the platform. Go to for details.

| [Previous Runners Dashboard](../../../../web-application-and-api-protection/api-security-testing/ast-basics-and-workflow/runners-and-cli/understanding-runners-dashboard.md) | [Next Traceable CLI Config](../../../../web-application-and-api-protection/api-security-testing/ast-basics-and-workflow/runners-and-cli/traceable-cli-config.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The Traceable CLI is a core component used to initiate scans, perform validations, and interact with the Traceable platform. Its behavior and reliability depend on the underlying system being correctly set up and accessible.