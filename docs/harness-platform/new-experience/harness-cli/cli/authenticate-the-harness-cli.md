---
title: "authenticate-the-harness-cli"
path: /harness-platform/new-experience/harness-cli/cli/authenticate-the-harness-cli.md
depth: 4
in_degree: 17
out_degree: 3
images_b64: 0
---
### What you will learn in this topicDirect link to heading(what-you-will-learn-in-this-topic)

By the end of this page, you will know how to:
- Log in and create your first profile.
- Log in through your browser with single sign-on \(SSO\), and refresh or inspect an SSO token.
- Pass credentials through environment variables for CI and scripts.
- Create, list, switch, and remove named profiles.
- Set a default organization and project for a profile.
- Print the active auth context and API token for use in other tooling.
- Enable tab-completion for Bash and Zsh.
- Troubleshoot a browser login flow with SSO debug logging.

### Before you beginDirect link to heading(before-you-begin)
- **Harness CLI installed:** To install the CLI, review [Install and upgrade](../../../../harness-platform/new-experience/harness-cli/cli/overview.md).
- **API key:** A Harness Personal Access Token \(PAT\) or Service Account token. Generate one from **My Profile** > **API Keys** or from a Service Account in the Harness UI.

### Log inDirect link to heading(log-in)

Run the login command to authenticate your CLI:

This command launches an interactive TUI wizard to collect your API URL, PAT or SAT token, account ID, and optional default organization and project. The CLI stores credentials and profile configuration locally for future use.

Confirm your authentication:

To authenticate through a browser with SSO instead of a PAT or SAT token, review .

### Named profilesDirect link to heading(named-profiles)

To create a profile for a different account or environment, pass the `--profile` flag:

### Non-interactive loginDirect link to heading(non-interactive-login)

Log in without an interactive prompt by passing all values as flags. This is the recommended approach for CI pipelines:

For a fully non-interactive login, pass the API URL and token together:

The CLI resolves credentials in the following order: `--profile`, `HARNESS_API_KEY`, `HARNESS_PROFILE`, CI runner auto-detection, and the default profile in `~/.harness/config.yaml`. The first valid source is used.

### Login with SSODirect link to heading(login-with-sso)

Add `--sso` to authenticate through your browser with OAuth2 instead of pasting a token. Where the operating system provides a keychain, the CLI stores the resulting tokens there rather than on disk.

### Check SSO token statusDirect link to heading(check-sso-token-status)

Show the token expiry and refresh status for the active profile.

### Refresh SSO tokenDirect link to heading(refresh-sso-token)

Exchange the stored refresh token for a new access token. Run this when an SSO access token has expired but the session is still valid.

### TroubleshootingDirect link to heading(troubleshooting)

If a browser login does not complete, emit SSO auth debug events and retry the login.

### Set environment variablesDirect link to heading(set-environment-variables)

For CI pipelines, Docker containers, and automated scripts, set these environment variables instead of logging in interactively:

Variable

Description

`HARNESS_API_KEY`

API token. Takes precedence over any saved profile.

`HARNESS_ACCOUNT`

Account ID. Required together with `HARNESS_API_KEY` for environment variable auth.

`HARNESS_PROFILE`

Name of the saved profile to use. Same effect as `--profile <name>`.

`HARNESS_ORG`

Default org for commands that need one. Overridden by `--org`.

`HARNESS_DEFAULT_PROJECT`

Default project for commands that need one. Overridden by `--project`.

`HARNESS_API_URL`

Override the API URL. Typically only needed for self-hosted Harness deployments.

When `HARNESS_API_KEY` is set, it takes precedence over any saved profile. To review the full list of environment variables including output and behavior controls, review .

Environment variables are typically the preferred authentication method for CI/CD pipelines and other automated environments because they avoid storing credentials on disk.

### Manage profilesDirect link to heading(manage-profiles)

A profile is a named set of credentials and default organization and project settings. Most teams maintain separate profiles for development, staging, and production environments.

#### List and inspectDirect link to heading(list-and-inspect)

#### Switch between profilesDirect link to heading(switch-between-profiles)

Use a profile for a single command:

Pin a profile for the entire shell session:

### Set a default organization and projectDirect link to heading(set-a-default-organization-and-project)

Set the default organization and project for a profile so you do not need to pass them on every command:

Run `harness auth setscope` without flags to launch an interactive picker.

### Log outDirect link to heading(log-out)

Remove a profile and its stored credentials:

### Export the auth contextDirect link to heading(export-the-auth-context)

Two commands print the active credentials so that other tooling can consume them.

#### Print environment variablesDirect link to heading(print-environment-variables)

Print the environment variables for the current auth context. Add `--export` to produce output you can pass to `eval`.

#### Print the API tokenDirect link to heading(print-the-api-token)

Print the active API token to stdout. Use this to pipe the token into another tool, such as `curl`.

`harness auth token` writes a live credential to stdout. Do not log its output or store it in a file that is committed to version control.

### Configuration filesDirect link to heading(configuration-files)

The CLI stores its configuration in two local files.
- The `~/.harness/config.yaml` file stores profiles, account IDs, default org and project.
- The `~/.harness/credentials` file stores API tokens per profile. These tokens are never logged or printed.

Override the config directory with the `HARNESS_CONFIG_HOME` environment variable.

### Shell completionsDirect link to heading(shell-completions)

Tab-completion covers actions, resources, flags, and live identifiers fetched from the API.

#### ZshDirect link to heading(zsh)

Add to `.zshrc` for persistence:

#### BashDirect link to heading(bash)

Add to `.bashrc` for persistence:

Shell completion supports actions, resources, identifiers, flags, and valid flag values. Resource identifiers are retrieved dynamically from the Harness API.

### Related articlesDirect link to heading(related-articles)

Continue with the following pages to go deeper on CLI usage.
- [Supported resources and actions](../../../../harness-platform/new-experience/harness-cli/cli/supported-resources-and-actions.md): Review every supported resource and action.
- [Global flags and output](../../../../harness-platform/new-experience/harness-cli/cli/global-flags-and-output-formats.md): Understand output formats, filtering, and pagination.

| [Previous Install and Upgrade](../../../../harness-platform/new-experience/harness-cli/cli/install-and-upgrade.md) | [Next Supported resources and actions](../../../../harness-platform/new-experience/harness-cli/cli/supported-resources-and-actions.md) |

Last updated 7 days ago

Was this helpful?
```
harness auth login
```
```
harness auth status
```
```bash
harness auth login --profile staging
harness auth login --profile prod
```
--profile ci \

--api-url app.harness.io \

--api-token "$HARNESS_API_KEY" \

--account "$HARNESS_ACCOUNT" \

--org default \

--project my_project
```
```php
harness auth login --api-url "$HARNESS_API_URL" --api-token "$HARNESS_API_KEY"
```
```bash
harness auth login --sso
harness auth login --sso --profile prod
```
```bash
harness auth sso_status --profile prod
```
```
harness auth sso_refresh
```
```
harness debug sso-log
```
```
export HARNESS_API_KEY=pat.xxxxxxxxxxxxxxxxxx
export HARNESS_ACCOUNT=ZJL7VBAhRq6Pf9G4f5OqLg
export HARNESS_ORG=default
export HARNESS_PROJECT=my_project

harness list pipeline
```
```bash
harness auth profiles # List every saved profile
harness auth status # Show the active profile
harness auth status --profile staging # Inspect a specific profile
```
```bash
harness list pipeline --profile prod
```
```
export HARNESS_PROFILE=prod
harness list pipeline # Uses the prod profile
```
```bash
harness auth setscope --org my-org --project my-project
harness auth setscope --org my-org --project my-project --profile staging
```
```bash
harness auth logout
harness auth logout --profile staging
```
```bash
harness auth env
eval "$(harness auth env --export)"
```
```bash
harness auth token
curl -H "x-api-key: $(harness auth token)" <harness_api_url>
```
```
source <(harness completion zsh)
```
```bash
echo 'source <(harness completion zsh)' >> ~/.zshrc
```
```
source <(harness completion bash)
```
```bash
echo 'source <(harness completion bash)' >> ~/.bashrc
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Log in to the Harness CLI, manage named profiles, set up authentication for CI, and enable shell completions.

The Harness CLI must be authenticated before it can access Harness resources. You can authenticate interactively for local development, use environment variables in automated environments, or manage multiple accounts and environments with named profiles.