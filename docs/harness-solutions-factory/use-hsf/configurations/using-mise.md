---
title: "using-mise"
path: /harness-solutions-factory/use-hsf/configurations/using-mise.md
depth: 3
in_degree: 5
out_degree: 3
images_b64: 0
---
### What is mise?Direct link to heading(what-is-mise)

[mise](https://mise.jdx.dev/) \(pronounced "meez", short for *mise en place*\) is a polyglot runtime and tool version manager. It manages the versions of tools like Terraform, OpenTofu, and other CLI utilities your project depends on, and ensures everyone on your team is running the exact same versions, regardless of what is installed on their local machine.

Think of it as a single tool that replaces `tfenv`, `tfswitch`, `asdf`, and similar per-tool version managers. Instead of managing versions separately for each tool, mise reads a single `.mise.toml` configuration file at the root of the repository and installs and activates the correct version of each tool automatically when you enter the directory.

**Why HSF uses mise:**
- Ensures consistent tool versions across local development, CI, and contributor environments without manual version pinning.
- Reduces "works on my machine" issues caused by mismatched Terraform or OpenTofu versions.
- One install, one config file: no need to manage separate version managers per tool.

### Before you beginDirect link to heading(before-you-begin)

Before setting up mise, confirm you have the following:
- A Unix-based environment \(macOS or Linux\). Windows users should use WSL2 or the DevContainer setup described in [Developer Environment Setup](../../../harness-solutions-factory/use-hsf/configurations/developer-env-setup.md).
- `git` installed and the repository cloned locally.
- A terminal with shell support for `bash`, `zsh`, or `fish`.

### Get startedDirect link to heading(get-started)
1. [Install mise](https://mise.jdx.dev/getting-started.md) and activate it in your shell.
2. From the root of the repository, run:

mise reads the `.mise.toml` file at the root of the repository and installs all required tool versions automatically.
1. Verify the correct versions are active:

If mise does not activate automatically when you enter the repository directory, run `mise trust` at the root of the repository to allow auto-activation.

| [Previous Local Testing Using Make](../../../harness-solutions-factory/use-hsf/configurations/local-testing-using-make.md) | [Next Configuring Stage Infrastructure](../../../harness-solutions-factory/use-hsf/configurations/configuring-stage-infra.md) |

Last updated 2 months ago

Was this helpful?
```
mise install
```
```
mise current
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This document explains what mise is, how it is used in the HSF repository, and how to get it configured in your local development environment.