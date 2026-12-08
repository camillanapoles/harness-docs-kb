---
title: "troubleshooting"
path: /harness-platform/new-experience/harness-cli/cli/troubleshooting.md
depth: 4
in_degree: 4
out_degree: 5
images_b64: 0
---
## What you will learn in this topicDirect link to heading(what-you-will-learn-in-this-topic)

By the end of this page, you will know how to:
- Interpret CLI exit codes and error messages.
- Collect diagnostic information using debug logging.
- Resolve common authentication, scope, and network issues.
- Troubleshoot resource identifier, YAML validation, and version-related errors.

## Before you beginDirect link to heading(before-you-begin)
- **Harness CLI installed:** For installation steps, see [Install and upgrade](../../../../harness-platform/new-experience/harness-cli/cli/overview.md).

### Quick troubleshooting workflowDirect link to heading(quick-troubleshooting-workflow)

When a command fails unexpectedly:

## Re-run the command with debug loggingDirect link to heading(re-run-the-command-with-debug-logging)

Re-run the command with `--debug`.

## Verify authenticationDirect link to heading(verify-authentication)

Verify authentication with `harness auth status`.

3

## Confirm scope and contextDirect link to heading(confirm-scope-and-context)

Confirm the correct organization, project, and resource level.

4

## Verify the resource existsDirect link to heading(verify-the-resource-exists)

Verify that the resource exists using the corresponding `list` command.

5

## Check the CLI versionDirect link to heading(check-the-cli-version)

Check your CLI version with `harness --version`.

### Exit codesDirect link to heading(exit-codes)

The CLI uses standard exit codes to indicate command status. You can use these exit codes in scripts and automation workflows to detect failures and take corrective action.

Exit code

Meaning

`0`

Command completed successfully

`1`

Command failed due to an API, validation, or resource error

`2`

Invalid command usage, such as missing arguments or unsupported flags

`124`

Command exceeded the configured timeout value

### Collect diagnostic informationDirect link to heading(collect-diagnostic-information)

When a command fails unexpectedly, enable debug logging to view the underlying API requests and responses.

To enable debug logging for an entire shell session:

Debug output includes request URLs, payloads, response status codes, and API error messages, which can help identify the root cause of failures.

#### Debug helpersDirect link to heading(debug-helpers)

The `debug` commands report on the CLI itself rather than on a Harness resource.
- `harness debug update_check`: Probes the release manifest and reports what an in-place upgrade would do.
- `harness debug sso-log`: Emits SSO auth debug events, which is useful when a browser login flow does not complete.
- `harness debug miscfg`: Triggers a misconfigured command as a registry self-test. This is a development-only helper.

### Authentication issuesDirect link to heading(authentication-issues)

#### Unauthorized or invalid tokenDirect link to heading(unauthorized-or-invalid-token)

The API token is expired, revoked, invalid, or does not have permission to access the requested resource.

**Resolution**

## Re-authenticateDirect link to heading(re-authenticate)

Re-authenticate using a valid token.

## Verify the environment variableDirect link to heading(verify-the-environment-variable)

Verify that `HARNESS_API_KEY` contains the expected value if you use environment-variable authentication.

## Confirm token permissionsDirect link to heading(confirm-token-permissions)

Confirm that the token has permission to access the requested resource.

#### Profile not foundDirect link to heading(profile-not-found)

The specified profile does not exist in your local configuration.

## View available profilesDirect link to heading(view-available-profiles)

Run `harness auth profiles` to view available profiles.

## Verify the selected profileDirect link to heading(verify-the-selected-profile)

Verify the value passed through `--profile` or `HARNESS_PROFILE`.

## Create a profile if neededDirect link to heading(create-a-profile-if-needed)

Create a new profile if needed.

### Scope and context issuesDirect link to heading(scope-and-context-issues)

#### Organization or project is requiredDirect link to heading(organization-or-project-is-required)

The command targets a resource that requires organization and project context, but neither was provided through flags, profile defaults, or environment variables.

Pass the required scope explicitly:

Or configure defaults for your profile:

#### Resource not foundDirect link to heading(resource-not-found)

A resource may exist, but the CLI is querying a different account, organization, project, or resource level.

## Verify the organization and projectDirect link to heading(verify-the-organization-and-project)

Verify the organization and project.

## Verify the resource levelDirect link to heading(verify-the-resource-level)

Verify the resource level using `--level`.

## Inspect the request contextDirect link to heading(inspect-the-request-context)

Use `--debug` to inspect the request context.

## Confirm the resource existsDirect link to heading(confirm-the-resource-exists)

Confirm the resource exists with a corresponding `list` command.

### Network issuesDirect link to heading(network-issues)

#### Connection refused or timeoutDirect link to heading(connection-refused-or-timeout)

The CLI cannot reach the Harness API endpoint. This can occur because of firewall restrictions, VPNs, proxy configuration, or network connectivity issues.

## Verify network connectivityDirect link to heading(verify-network-connectivity)

Verify network connectivity.

## Confirm proxy configurationDirect link to heading(confirm-proxy-configuration)

If your environment uses a proxy, confirm the proxy variables are configured correctly.

## Verify the API URLDirect link to heading(verify-the-api-url)

For self-managed Harness deployments, verify the configured API URL.

Check the configured API URL:

#### TLS handshake failureDirect link to heading(tls-handshake-failure)

The CLI cannot establish a secure connection to the API endpoint. This is typically caused by missing or outdated CA certificates, or by corporate TLS interception.

## Update the certificate storeDirect link to heading(update-the-certificate-store)

Update the system certificate store.

## Add a custom certificate authorityDirect link to heading(add-a-custom-certificate-authority)

If your organization uses a custom certificate authority, add it to the system trust store.

## Retry the commandDirect link to heading(retry-the-command)

Retry the command after updating certificates.

### Resource and configuration issuesDirect link to heading(resource-and-configuration-issues)

#### Invalid YAMLDirect link to heading(invalid-yaml)

The YAML file supplied with `--file` or `-f` contains syntax errors or does not match the expected resource schema.

Export a known-good resource and compare it with your changes:

Use `--debug` to inspect API validation errors returned by the server.

#### Unknown command or unknown flagDirect link to heading(unknown-command-or-unknown-flag)

The command or flag may not exist in your installed CLI version.

Check your version and upgrade if necessary:

Review available commands:

### Upgrade issuesDirect link to heading(upgrade-issues)

#### Configuration migrationDirect link to heading(configuration-migration)

After a major CLI upgrade, configuration files may require migration. The CLI attempts to migrate configuration automatically.

Back up your configuration:

Then trigger migration by running any CLI command or re-authenticating:

### Get helpDirect link to heading(get-help)

If the issue persists:
- Run `harness <command> --help` to view command-specific usage and flags.
- Re-run the command with `--debug` and capture the output for troubleshooting.
- To confirm that the resource and action are supported, see [Supported resources and actions](../../../../harness-platform/new-experience/harness-cli/cli/supported-resources-and-actions.md).
- Contact Harness Support and include relevant error messages, debug output, and CLI version information.

### Related articlesDirect link to heading(related-articles)
- [Supported resources and actions](../../../../harness-platform/new-experience/harness-cli/cli/supported-resources-and-actions.md): Confirm which resources and actions the CLI supports.
- [Global flags and output](../../../../harness-platform/new-experience/harness-cli/cli/global-flags-and-output-formats.md): Review shared flags, output formats, and environment variables.
- [Authenticate](../../../../harness-platform/new-experience/harness-cli/cli/authenticate-the-harness-cli.md): Review profile and credential configuration.

| [Previous Feature Management & Experimentation](../../../../harness-platform/new-experience/harness-cli/cli/harness-cli-commands/fme.md) | [Next Pipelines](../../../../harness-platform/new-experience/harness-pipelines/overview.md) |

Last updated 7 days ago

Was this helpful?
```bash
harness list pipeline --debug
```
```
export HARNESS_DEBUG=1
harness list pipeline
```
```
harness debug update_check
harness debug sso-log
harness debug miscfg
```
```
harness auth login
harness auth status
```
```bash
harness auth profiles
harness auth login --profile staging
```
```bash
harness list pipeline --org my-org --project my-project
```
```bash
harness auth setscope --org my-org --project my-project
```
```bash
harness get secret my-secret --level account
harness get connector shared-github --level org --org platform

```
export HTTPS_PROXY=http://your-proxy
```
```bash
echo $HARNESS_API_URL
harness get account --debug
```
```
harness get pipeline deploy-prod > current.yaml
diff current.yaml my-changes.yaml
```
```bash
harness --version
harness install cli
```
```bash
harness --help
harness list noun --matrix
```
```bash
cp -r ~/.harness ~/.harness.backup
```
```
harness auth login
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Learn how to diagnose and resolve common Harness CLI errors, understand exit codes, and enable debug logging for detailed request information.

Use this page to diagnose and resolve common Harness CLI issues. Most problems fall into one of four categories: authentication failures, scope and context issues, network connectivity problems, or incorrect resource identifiers.