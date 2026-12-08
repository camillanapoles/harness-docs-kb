---
title: "traceable-cli-release-notes"
path: /release-notes/runtime-protection-agent/waap-release-notes/2025/traceable-cli-release-notes.md
depth: 4
in_degree: 1
out_degree: 2
images_b64: 0
---
## 2.2.0 — 16^th^ DecemberDirect link to heading(id-2.2.0-16th-december)

Traceable CLI 2.2.0 release provides the following updates:

### UpdatesDirect link to heading(updates)

#### Rich Text Output for Tables and Scan ReportsDirect link to heading(rich-text-output-for-tables-and-scan-reports)
- Improved log readability by rendering tables and scan reports using rich text formatting.

#### Preflight Warning for Newer CLI VersionsDirect link to heading(preflight-warning-for-newer-cli-versions)
- Added a preflight check that warns users when a newer CLI version is available.

#### Added Enricher Class for Custom AttributesDirect link to heading(added-enricher-class-for-custom-attributes)
- Added an enricher class that enables the creation of custom attributes using special operators.

#### Usage Metrics ReportingDirect link to heading(usage-metrics-reporting)
- Added support for sending usage metrics, such as CPU, memory, and disk utilization, to the platform.

#### Random Port Assignment for Postman ScansDirect link to heading(random-port-assignment-for-postman-scans)
- Updated Postman scans to use a random port when starting a proxy.

#### Deprecated Subcommands and OptionsDirect link to heading(deprecated-subcommands-and-options)
- Deprecated several subcommands and options to streamline the CLI and prepare for future improvements.

#### Dependency UpdatesDirect link to heading(dependency-updates)
- Updated the internal dependencies for improved stability and compatibility.

### Resolved IssuesDirect link to heading(resolved-issues)

#### Custom Plugins Not LoadingDirect link to heading(custom-plugins-not-loading)
- Resolved an issue where custom plugins were not being loaded correctly during scan execution.

#### Scan Hooks Not ExecutingDirect link to heading(scan-hooks-not-executing)
- Resolved an issue where scan hooks were not loaded or executed in certain cases.

#### Config File Log Level Not AppliedDirect link to heading(config-file-log-level-not-applied)
- Resolved an issue where the log level specified in the configuration file was not being honored.

#### Request Body Attribute DeletionDirect link to heading(request-body-attribute-deletion)
- Resolved an issue that occurred when all attributes in a request body were deleted, causing unexpected behavior.

#### JWT Token Expiry Plugin AttributeDirect link to heading(jwt-token-expiry-plugin-attribute)
- Resolved an issue where the JWT Token Expiry plugin added additional attributes unintentionally.
* * *

## 2.1.1 — 26^th^ NovemberDirect link to heading(id-2.1.1-26th-november)

Traceable CLI 2.1.1 release provides the following updates:

### UpdatesDirect link to heading(updates-1)

#### TLS Heartbleed Plugin BehaviorDirect link to heading(tls-heartbleed-plugin-behavior)
- Improves the TLS Heartbleed plugin by adding new attributes to expose TLS results, ensuring the plugin reports APIs as not vulnerable when tests fail, rather than emitting a generic error.
* * *

## 2.1.0 — 20^th^ NovemberDirect link to heading(id-2.1.0-20th-november)

Traceable CLI 2.1.0 release provides the following updates:

### UpdatesDirect link to heading(updates-2)

#### Introduced Preflight CommandDirect link to heading(introduced-preflight-command)
- Introduced a new `traceable preflight` command that runs setup and environment checks for the runner. These preflight checks are also executed automatically when the runner starts.

#### Added Custom Plugin YAML HelpersDirect link to heading(added-custom-plugin-yaml-helpers)
- Added helper operations for custom plugin YAML files, including: `add_header`, `set_header`, `delete_header`, `add_cookie`, `set_cookie`, `delete_cookie`, `add_body_param`, `set_body_param`, `delete_body_param`, `set_path_param`, `delete_path_param`, `add_query_param`, `set_query_param`, `delete_query_param`, `set_url`, `set_hostname`, `set_port`, and `set_scheme`. These helpers simplify request mutations by removing the need to write verbose mutation blocks.

#### AI Plugin AuthoringDirect link to heading(ai-plugin-authoring)
- Improved support for writing AI-based plugins by allowing you to specify only the injection point, context prompts, and attack prompts. The wrapper generates the required tests automatically based on the configuration, reducing the need to write verbose plugin logic.

#### Improved SOAP Scan SupportDirect link to heading(improved-soap-scan-support)
- Improved handling and compatibility of SOAP-based scans.

### Resolved IssuesDirect link to heading(resolved-issues-1)

#### Test Execution Regression FixDirect link to heading(test-execution-regression-fix)
- Resolved a regression introduced in version 2.0.3, where tests were not being executed for some scans.
* * *

## 2.0.3 — 18^th^ NovemberDirect link to heading(id-2.0.3-18th-november)

Traceable CLI 2.0.3 release provides the following updates:

### UpdatesDirect link to heading(updates-3)

#### Automatic Runner Name GenerationDirect link to heading(automatic-runner-name-generation)
- Added automatic generation of a random runner name derived from the system hostname when `--runner-name` is not provided.

#### Ctrl\+C HandlingDirect link to heading(ctrlc-handling)
- Improved the shutdown behavior so that entering `Ctrl+C` twice now forcefully exits a runner process.

#### Consistent Token and Server Flag Help MessagesDirect link to heading(consistent-token-and-server-flag-help-messages)
- Ensured that the `--token`, `-h`, and `--traceable-server` flags have consistent help messages and short flags across commands.

#### Validated Log Level FlagsDirect link to heading(validated-log-level-flags)
- Improved validation for the `-l`, `--loglevel` flag to restrict values to supported log levels.

#### Version Command ExecutionDirect link to heading(version-command-execution)
- Improved the `traceable version` command so that it no longer initializes CLI components and exits immediately after printing the version.

#### Banner Display BehaviorDirect link to heading(banner-display-behavior)
- Improved the display behavior so that the Traceable ASCII banner is no longer printed for the `version` command or when using the `--help` flag.

### Resolved IssuesDirect link to heading(resolved-issues-2)

#### Configuration Fetch and Parse Regression FixDirect link to heading(configuration-fetch-and-parse-regression-fix)
- Resolved a regression introduced in version 2.0.2, where the CLI configuration returned by the Traceable platform was not fetched or parsed correctly.

#### Authentication Handling FixDirect link to heading(authentication-handling-fix)
- Resolved an issue where the runner attempted RPC calls even when credentials were not configured. Commands requiring authentication now fail properly when credentials are missing.
* * *

## 2.0.2 — 14^th^ NovemberDirect link to heading(id-2.0.2-14th-november)

Traceable CLI 2.0.2 release provides the following updates:

### UpdatesDirect link to heading(updates-4)

#### Dependency UpdatesDirect link to heading(dependency-updates-1)
- Updated internal dependency versions to ensure compatibility and improved stability.

### Resolved IssuesDirect link to heading(resolved-issues-3)

#### Custom Authentication Hook CompilationDirect link to heading(custom-authentication-hook-compilation)
- Resolved an issue where custom authentication hooks could not be compiled and executed from the platform.

CLI v1 \(Latest Update: 17th November\)

## 1.13.2 — 17^th^ NovemberDirect link to heading(id-1.13.2-17th-november)

Traceable CLI 1.13.2 release provides the following updates:

### UpdatesDirect link to heading(updates-5)

#### Improved SOAP Scan SupportDirect link to heading(improved-soap-scan-support-1)
- Improved support for SOAP-based scans to improve stability and compatibility across environments.

### Resolved IssuesDirect link to heading(resolved-issues-4)

#### Scan Heartbeat Failure FixDirect link to heading(scan-heartbeat-failure-fix)
- Resolved an issue where scans stopped with a “scan heartbeat failure” during intermittent connectivity with the Traceable platform.
* * *

## 1.13.0 — 12^th^ SeptemberDirect link to heading(id-1.13.0-12th-september)

Traceable CLI 1.13.0 release provides the following updates:

### UpdatesDirect link to heading(updates-6)

#### GraphQL Variable MutationsDirect link to heading(graphql-variable-mutations)
- The CLI now supports mutating `enum`, `boolean`, and `int` variable types for GraphQL requests, expanding the scope of testing for API schemas.

#### GraphQL Query Parsing EnhancementsDirect link to heading(graphql-query-parsing-enhancements)
- Added support for recursive selection in GraphQL query parsing, improving test coverage and accuracy for nested query structures.

#### Prehook Call for Heartbleed ScanDirect link to heading(prehook-call-for-heartbleed-scan)
- Introduced a prehook call specifically for Heartbleed vulnerability scan to enhance the scan workflow and readiness.

### Resolved IssuesDirect link to heading(resolved-issues-5)

#### Test Count Accuracy FixesDirect link to heading(test-count-accuracy-fixes)
- Resolved an issue causing inaccurate test counts in both local and remote plugins, ensuring test results are tracked correctly across executions.
* * *

## 1.12.7 — 11^th^ AugustDirect link to heading(id-1.12.7-11th-august)

Traceable CLI 1.12.7 release provides the following updates:

### UpdatesDirect link to heading(updates-7)

#### Added jwcrypto Import to CLI BinaryDirect link to heading(added-jwcrypto-import-to-cli-binary)
- Added `jwcrypto` to the CLI binary imports to support authentication hooks that rely on cryptographic operations. This ensures that the hooks function correctly without requiring external dependencies.

### Resolved IssuesDirect link to heading(resolved-issues-6)

#### Pre-hook Execution for heartbleed PluginsDirect link to heading(pre-hook-execution-for-heartbleed-plugins)
- Resolved an issue where the `heartbleed` plugin did not execute pre-hooks. The plugin now runs pre-hooks as expected, ensuring correct behavior during execution.
* * *

## 1.12.6 — 31^st^ JulyDirect link to heading(id-1.12.6-31st-july)

Traceable CLI 1.12.6 release provides the following updates:

### Resolved IssuesDirect link to heading(resolved-issues-7)

#### Test Count Handling for CLI Security Header PluginsDirect link to heading(test-count-handling-for-cli-security-header-plugins)
- Resolved an issue where CLI security header plugins did not send a final test result when no issues were detected. A final *Not Vulnerable* status is now sent to the platform to ensure accurate test counts and result visibility.
* * *

## 1.12.5 — 28^th^ JulyDirect link to heading(id-1.12.5-28th-july)

Traceable CLI 1.12.5 release provides the following updates:

### Resolved IssuesDirect link to heading(resolved-issues-8)

#### Fix for Retest Scan FlowDirect link to heading(fix-for-retest-scan-flow)
- Resolved an issue in the retest scan flow where an unnecessary call to the scan API caused duplicate test scans to be created. This redundant call has been removed to ensure cleaner and more accurate retest executions.
* * *

## 1.12.4 — 21^st^ JulyDirect link to heading(id-1.12.4-21st-july)

Traceable CLI 1.12.4 release provides the following updates:

### Resolved IssuesDirect link to heading(resolved-issues-9)

#### Fix for Incorrect Vulnerability Marking in Baseline TestsDirect link to heading(fix-for-incorrect-vulnerability-marking-in-baseline-tests)
- Resolved a bug where baseline test results for RCE, SQLi, NoSQLi, and RegexDoS were incorrectly marked as vulnerable. This issue led to a spike in false positives. This fix restores accurate evaluation of baseline test outcomes.
* * *

## 1.12.3 — 16^th^ JulyDirect link to heading(id-1.12.3-16th-july)

Traceable CLI 1.12.3 release provides the following updates:

### UpdatesDirect link to heading(updates-8)

#### Support for Traceable Token as Kubernetes Secret in Helm ChartDirect link to heading(support-for-traceable-token-as-kubernetes-secret-in-helm-chart)
- The CLI runner Helm chart now supports referencing the Traceable API token as a Kubernetes secret. You can specify the secret name and key in the `values.yml` file for improved security. For more information, see .

#### Removed Docker Support for manylinux2014 CLI VersionDirect link to heading(removed-docker-support-for-manylinux2014-cli-version)
- Traceable CLI no longer publishes Docker images for the `manylinux2014` build. This change discontinues support for the Docker version of this CLI variant starting with this release.

### Resolved IssuesDirect link to heading(resolved-issues-10)

#### Fix for Improper XML Body ParsingDirect link to heading(fix-for-improper-xml-body-parsing)
- Resolved a bug where inline XML bodies were not parsed correctly in certain cases. The update ensures that both inline and multi-line XML payloads are handled accurately across all supported patterns.
* * *

## 1.12.2 — 12^th^ JuneDirect link to heading(id-1.12.2-12th-june)

Traceable CLI 1.12.2 release provides the following updates:

### UpdatesDirect link to heading(updates-9)

#### Support for DependsOn Attribute in Plugin Class ListDirect link to heading(support-for-dependson-attribute-in-plugin-class-list)
- Added support for the `DependsOn` attribute in the plugin class list. This resolves issues where plugins were being incorrectly shown as failed in the Plugins table due to missing class references.

#### Crawler Anchor Enhancements for DAST Web ScansDirect link to heading(crawler-anchor-enhancements-for-dast-web-scans)
- Updated the crawler to follow anchor links even when they are not visible on the page. This improves the overall coverage in DAST Web scans.

#### Exception Handling for Policy Configuration IssuesDirect link to heading(exception-handling-for-policy-configuration-issues)
- Added a new exception class to handle errors related to invalid or misconfigured policies. This helps improve error traceability during scan execution.

### Resolved IssuesDirect link to heading(resolved-issues-11)

#### parseattributes Method Not FoundDirect link to heading(parseattributes-method-not-found)
- Resolved an issue where calling an unimplemented `parse_attributes` method caused failures while testing custom plugins.

#### Retest Scan CommandDirect link to heading(retest-scan-command)
- Resolved an issue where an incorrect option name prevented the `retest scan` command from executing successfully.
* * *

## 1.12.1 — 2^nd^ JuneDirect link to heading(id-1.12.1-2nd-june)

Traceable CLI 1.12.1 release provides the following updates:

### UpdatesDirect link to heading(updates-10)

#### Support for Scanning SOAP APIsDirect link to heading(support-for-scanning-soap-apis)
- Traceable CLI now supports running *XAST Live* and *XAST Replay* scans on SOAP APIs. As part of this scanning, Traceable parses the XML body of APIs and updates plugins to detect vulnerabilities \(issues\) in the traffic.
* * *

## 1.12.0 — 27^th^ MayDirect link to heading(id-1.12.0-27th-may)

Traceable CLI 1.12.0 release provides the following updates:

### UpdatesDirect link to heading(updates-11)

#### DAST Web Scan Support via CLIDirect link to heading(dast-web-scan-support-via-cli)
- Traceable CLI now supports DAST Web scans that crawl web applications, discover API endpoints, and execute security tests. You can configure these scans using the following configurations:
Configuration
Description
`--crawler-seed-urls`
A comma-separated list of seed URLs that Traceable should crawl for discovering APIs.
`--crawler-username`
The username Traceable should use for logging in to the seed URLs.
`--crawler-password`
The password corresponding to the username.
DAST Web scans are supported only in operating systems with `glibc v2.28` or higher.

#### Compatibility CLI for Older glibc VersionsDirect link to heading(compatibility-cli-for-older-glibc-versions)
- A new CLI binary \(`traceable-cli-manylinux2014`\) is now available for systems using `glibc v2.17`. This version supports all CLI features except DAST Web scans, ensuring continued support for legacy systems while providing the latest updates in the CLI.

#### HTTP/2 Protocol SupportDirect link to heading(http-2-protocol-support)
- The Traceable CLI now supports scanning APIs over the HTTP/2 protocol. This ensures compatibility with modern API deployments.

#### Enhanced Negative Response CodesDirect link to heading(enhanced-negative-response-codes)
- Introduced new negative response codes for improved error visibility during test execution:
Response Code
Description
`-5`
Connection Failure
`-6`
Test Chain Failure
`-7`
Default for unknown errors; previously `0`

#### Runner Liveness MonitoringDirect link to heading(runner-liveness-monitoring)
- A runner now fails its liveness check if it does not send a successful heartbeat API call within 60 minutes. This helps ensure early detection and recovery of unhealthy and unresponsive runners.

#### Availability of Trace ID in Test ResultsDirect link to heading(availability-of-trace-id-in-test-results)
- Traceable now includes a `trace_id` field in the test results of a scan. This helps you correlate the incoming traffic across the Traceable platform and simplify debugging in case of any issues.

#### Stored Cross-Site Scripting \(XSS\) DetectionDirect link to heading(stored-cross-site-scripting-xss-detection)
- Traceable CLI now detects cross-site scripting \(XSS\) issues, enabling enhanced security coverage in API testing.

#### contains dict Operator in Response ChecksDirect link to heading(contains-dict-operator-in-response-checks)
- You can now use the `contains dict` operator for validating nested key-value structures in API response bodies.

#### gRPC Client Version UpdateDirect link to heading(grpc-client-version-update)
- Downgraded the CLI’s gRPC client version to `1.67.1` for improved stability and compatibility.

#### Regex Logic ImprovementsDirect link to heading(regex-logic-improvements)
- Improved the regex matching logic to reduce false positives and enhance accuracy across plugins.
* * *

## 1.11.3 — 21^st^ AprilDirect link to heading(id-1.11.3-21st-april)

Traceable CLI 1.11.3 release provides the following updates:

### UpdatesDirect link to heading(updates-12)

#### sendRequest Parameter in Custom YAML PluginsDirect link to heading(sendrequest-parameter-in-custom-yaml-plugins)
- Added a `sendRequest` parameter to the Test Object function in Custom YAML plugins. This allows you to define whether Traceable should execute or skip the request for evaluation-only test logic.

### Resolved IssuesDirect link to heading(resolved-issues-12)

#### Purge Configuration HandlingDirect link to heading(purge-configuration-handling)
- Resolved an issue where the Traceable platform’s surge configuration was not applied as expected. The purge settings are now correctly applied during scan execution.

#### Runner Busy Check DisabledDirect link to heading(runner-busy-check-disabled)
- Disabled the runner busy check logic to prevent premature scan termination and ensure scan stability.
* * *

## 1.11.2 — 11^th^ AprilDirect link to heading(id-1.11.2-11th-april)

Traceable CLI 1.11.2 release provides the following updates:

### UpdatesDirect link to heading(updates-13)

#### Proactive Runner ResilienceDirect link to heading(proactive-runner-resilience)
- Added support for enabling automatic self-healing for runners by setting the environment variable `TRACEABLE_SELF_HEAL=True`. This feature identifies failures while running plugins or uploading results and restarts the affected processes.

#### Fail-Early Detection for Stuck ScansDirect link to heading(fail-early-detection-for-stuck-scans)
- Implemented a logic to detect scans that remain in a stuck state for an extended period and automatically restart the runner process.

#### Runner Auto-Respawn via SystemdDirect link to heading(runner-auto-respawn-via-systemd)
- Added restart attributes to the runner’s `systemd` service configuration to automatically respawn the process as part of resilience improvements.

#### Test Execution and Skipped Test VisibilityDirect link to heading(test-execution-and-skipped-test-visibility)
- Added periodic logging of the plugin and test statistics, including the number of skipped tests \(`TestsSkipped`\). This helps explain scenarios where fewer tests are executed than generated due to unreachable APIs, usually caused by network connectivity issues.

### Resolved IssuesDirect link to heading(resolved-issues-13)

#### gRPC Version Mismatch FixDirect link to heading(grpc-version-mismatch-fix)
- Resolved an issue where gRPC client-server version mismatches in Traceable CLI version 1.11.0 caused the runner to get stuck in a busy state.

#### gRPC Startup Warnings FixDirect link to heading(grpc-startup-warnings-fix)
- Resolved gRPC-related warnings that appeared during runner or CLI startup.

#### Zombie Runner After Scan DeletionDirect link to heading(zombie-runner-after-scan-deletion)
- Addressed an issue where deleting an active scan from the Traceable platform left the runner in a zombie state for an extended duration.

#### POSIX Multiprocessing Bug FixDirect link to heading(posix-multiprocessing-bug-fix)
- Resolved several multiprocessing-related issues on POSIX-based systems that impacted runner stability.
* * *

## 1.11.1 — 25^th^ MarchDirect link to heading(id-1.11.1-25th-march)

Traceable CLI 1.11.1 release provides the following updates:

### UpdatesDirect link to heading(updates-14)

#### Support for Non-Default Service AccountsDirect link to heading(support-for-non-default-service-accounts)
- Added support for deploying Traceable CLI in Kubernetes using a non-default service account.

#### Log File Purging ValidationDirect link to heading(log-file-purging-validation)
- Implemented a validation to ensure at least one log file is left post-purging, assuring the availability of the most recent logs.

#### Kubernetes Liveness Probe for RunnersDirect link to heading(kubernetes-liveness-probe-for-runners)
- Added support for Kubernetes Liveness Probe to monitor runner health.

#### Logging for GRPC and HTTP StatsDirect link to heading(logging-for-grpc-and-http-stats)
- Introduced periodic logging of GRPC and HTTP call metrics, including call count and average duration. You can enable this logging using the following environment variables:
Variable
Type \(Supported Values\)
Default Value
`GRPC_STATS_ENABLED`
Boolean \(True/False\)
False
`HTTP_STATS_ENABLED`
Boolean \(True/False\)
False
Using the above variables, Traceable can monitor the latency, if any, in your application testing.

### Resolved IssuesDirect link to heading(resolved-issues-14)

#### Fix for AST Headers in CLI PluginsDirect link to heading(fix-for-ast-headers-in-cli-plugins)
- Resolved an issue where AST headers were being included in test generation. This prevents false positives from being reported on those headers.

#### Fix for Runners Stuck in Busy StateDirect link to heading(fix-for-runners-stuck-in-busy-state)
- Addressed an issue where runners were getting stuck in the *Busy* state even when no scan was running.

| [Previous Product Release Note](../../../../release-notes/runtime-protection-agent/waap-release-notes/2025/product-release-note.md) | [Next 2024](../../../../release-notes/runtime-protection-agent/waap-release-notes/2024.md) |

Last updated 5 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Traceable publishes independent release updates for CLI V1 and V2. You can expand the sections below to view the latest changes for each version.

CLI v2 \(Latest Update: 16th December\)