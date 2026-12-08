---
title: "traceable-cli-release-notes"
path: /release-notes/runtime-protection-agent/waap-release-notes/2026/traceable-cli-release-notes.md
depth: 4
in_degree: 1
out_degree: 2
images_b64: 0
---
## 2.9.2 - 30^th^ NovemberDirect link to heading(id-2.9.2-30th-november)

RPA CLI 2.9.2 release provides the following updates:

### UpdatesDirect link to heading(updates)

#### Hardened base image for the CLI imageDirect link to heading(hardened-base-image-for-the-cli-image)
- Updated the CLI image to use a hardened Python 3.12.16 Alpine base image with OpenJDK 21.

#### Code analysis tarballDirect link to heading(code-analysis-tarball)
- Added the code analysis tarball to the published CLI release, which you can use to build a customized CLI image for code analysis.
* * *

## 2.9.1 - 26^th^ NovemberDirect link to heading(id-2.9.1-26th-november)

RPA CLI 2.9.1 release provides the following updates:

### UpdatesDirect link to heading(updates-1)

#### Brotli payload generator for CVE-2026-111497Direct link to heading(brotli-payload-generator-for-cve-2026-111497)
- Added the `cve_2026_111497_countdown_v1` binary body generator, which sends the base64 payload supplied by the Harness RPA platform in the same way as the `raw_base64` generator.
* * *

## 2.9.0 - 24^th^ NovemberDirect link to heading(id-2.9.0-24th-november)

RPA CLI 2.9.0 release provides the following updates:

### UpdatesDirect link to heading(updates-2)

#### Supervised mode for the runnerDirect link to heading(supervised-mode-for-the-runner)
- Added supervised mode for the runner, which you can use to restart the runner from the Harness RPA platform.

#### nginx HTTP/2 exposure detectionDirect link to heading(nginx-http-2-exposure-detection)
- Added the `nginx_http2_exposure` TLS plugin to detect nginx servers affected by `CVE-2026-123007` \(v1.9.5-v1.30.6 and v1.31.0-v1.31.8\). Servers running a fixed nginx version are not reported.

#### Raw binary request bodies in pluginsDirect link to heading(raw-binary-request-bodies-in-plugins)
- Added support for sending raw binary request bodies from plugins without the standard UTF-8 body encoding, including `brotli-compressed`, malformed `brotli`, and raw base64 payloads.

### Resolved IssuesDirect link to heading(resolved-issues)

#### Security updates for the CLI imageDirect link to heading(security-updates-for-the-cli-image)
- Upgraded the glibc and Temurin components in the CLI image to address `CVE-2026-97399` and `CVE-2026-114938` \(Java4Shell\), respectively.
* * *

## 2.8.7 - 16^th^ NovemberDirect link to heading(id-2.8.7-16th-november)

RPA CLI 2.8.7 release provides the following updates:

### UpdatesDirect link to heading(updates-3)

#### NTLM and Negotiate authentication supportDirect link to heading(ntlm-and-negotiate-authentication-support)
- Added support for NTLM and Negotiate authentication in authentication hooks.

#### Longer default HTTP client timeoutDirect link to heading(longer-default-http-client-timeout)
- Increased the default HTTP client request timeout from 10 seconds to 60 seconds.

### Resolved IssuesDirect link to heading(resolved-issues-1)

#### Security updates for bundled componentsDirect link to heading(security-updates-for-bundled-components)
- Updated the CLI, Code Analysis, zlib, glibc, Log4j, and PyInstaller components to address available security fixes.
- Addressed `CVE-2026-85091` and `CVE-2026-49844`.
* * *

## 2.8.6 - 3^rd^ NovemberDirect link to heading(id-2.8.6-3rd-november)

RPA CLI 2.8.6 release provides the following updates:

### UpdatesDirect link to heading(updates-4)

#### Code scans wait for the OpenAPI specificationDirect link to heading(code-scans-wait-for-the-openapi-specification)
- Updated code scans, including the `code-scan` GitHub action, to finish only after the repository's OpenAPI specification is ready, so that later DAST scans test the latest APIs.

### Resolved IssuesDirect link to heading(resolved-issues-2)

#### Missing APIs in Python code scansDirect link to heading(missing-apis-in-python-code-scans)
- Resolved an issue where Python repositories without a recognized project file were not scanned and Flask routes were not discovered.

#### Code scan failures reported as errorsDirect link to heading(code-scan-failures-reported-as-errors)
- Resolved an issue where failed code scans reported 0 APIs instead of returning an error.
* * *

## 2.8.5 - 31^st^ OctoberDirect link to heading(id-2.8.5-31st-october)

RPA CLI 2.8.5 release provides the following updates:

#### Enhanced JWT authentication checksDirect link to heading(enhanced-jwt-authentication-checks)
- Restricted JWT security tests to endpoints that return HTTP 401 or 403 when the JWT token is removed.
- Reduced false positives on unauthenticated and non-standard endpoints.

### Resolved IssuesDirect link to heading(resolved-issues-3)

#### Compression library security enhancementsDirect link to heading(compression-library-security-enhancements)
- Upgraded the bundled `brotli` library in the CLI to version 1.2.1 to address `CVE-2026-111497` .
* * *

## 2.8.4 - 23^rd^ OctoberDirect link to heading(id-2.8.4-23rd-october)

RPA CLI 2.8.4 release provides the following updates:

### UpdatesDirect link to heading(updates-5)

#### Obsolete bundled dependenciesDirect link to heading(obsolete-bundled-dependencies)
- Removed two bundled dependencies, `playwright` and `beautifulsoup4`, that are no longer shipped by the CLI.

### Resolved IssuesDirect link to heading(resolved-issues-4)

#### Python runtime security enhancementsDirect link to heading(python-runtime-security-enhancements)
- Upgraded the CLI Python runtime to version 3.12.15, addressing `CVE-2026-19445`, `CVE-2026-4519`, `CVE-2026-19553`, and `CVE-2026-82049`.

#### PyJWT security and stability improvementsDirect link to heading(pyjwt-security-and-stability-improvements)
- Upgraded PyJWT to version 2.15.0, addressing `CVE-2026-101918`.
- Resolved a crash in JWT algorithm confusion tests when token headers could not be decoded and improved error visibility for JWKS fetch failures.
* * *

## 2.8.3 - 1^st^ OctoberDirect link to heading(id-2.8.3-1st-october)

RPA CLI 2.8.3 release provides the following updates:

### UpdatesDirect link to heading(updates-6)

#### Attribute option for code scansDirect link to heading(attribute-option-for-code-scans)
- Added a repeatable `--attribute key=value` option to `traceable code scan`, allowing repository snapshots to include custom metadata such as compliance tags and application identifiers.

#### Faster attribute lookups during test executionDirect link to heading(faster-attribute-lookups-during-test-execution)
- Improved attribute lookup performance during test execution for endpoints with many request or response attributes.

### Resolved IssuesDirect link to heading(resolved-issues-5)

#### Attribute parsing for root-level JSON array bodiesDirect link to heading(attribute-parsing-for-root-level-json-array-bodies)
- Resolved an issue where test mutations and assertions against array elements produced incorrect or missing results when a request or response body was a JSON array at the root level.

#### Incorrect attribute key resolution for common field namesDirect link to heading(incorrect-attribute-key-resolution-for-common-field-names)
- Resolved an issue where field names starting with certain letters, such as `e`, `m`, `a`, `d`, `t`, `u`, resolved to the wrong key and were silently missed during test evaluation.
* * *

## 2.8.2 - 16^th^ SeptemberDirect link to heading(id-2.8.2-16th-september)

RPA CLI 2.8.2 release provides the following updates:

### UpdatesDirect link to heading(updates-7)

#### Different proxy servers per domain in Postman scansDirect link to heading(different-proxy-servers-per-domain-in-postman-scans)
- Added support for Postman scans to send traffic through different proxy servers based on domain patterns in domain mapping configuration, with support for proxy servers that require authentication.

### Resolved IssuesDirect link to heading(resolved-issues-6)

#### Reference extracted values in test expressionsDirect link to heading(reference-extracted-values-in-test-expressions)
- Resolved an issue where values extracted from JWT tokens \(such as expiration and issued-at claims\) could not be referenced in test, mutation, or configuration expressions.

#### Regex-based deletion mutationsDirect link to heading(regex-based-deletion-mutations)
- Resolved an issue where regex-based deletions could incorrectly add the `mutated` prefix twice, causing the mutation to target the wrong attribute.
* * *

## 2.8.1 - 9^th^ SeptemberDirect link to heading(id-2.8.1-9th-september)

RPA CLI 2.8.1 release provides the following updates:

### UpdatesDirect link to heading(updates-8)

#### AWS SDK dependency bundledDirect link to heading(aws-sdk-dependency-bundled)
- Added the AWS SDK for Python to the CLI for authentication hooks that use it.

### Resolved IssuesDirect link to heading(resolved-issues-7)

#### Scan thread stalls during memory cleanupDirect link to heading(scan-thread-stalls-during-memory-cleanup)
- Resolved an issue where forced automatic memory cleanup stalled scan threads under high-memory conditions.

#### Scan failures on non-standard cookie namesDirect link to heading(scan-failures-on-non-standard-cookie-names)
- Resolved an issue where cookies with names that are not RFC compliant, such as those from CDN s or third-party services, caused scans to crash.

#### Memory not released between tests during scan runsDirect link to heading(memory-not-released-between-tests-during-scan-runs)
- Resolved an issue where memory from tests was not released, reducing peak memory usage during long scans.
* * *

## 2.8.0 - 1^st^ SeptemberDirect link to heading(id-2.8.0-1st-september)

RPA CLI 2.8.0 release provides the following updates:

### UpdatesDirect link to heading(updates-9)

#### Runtime scan overrides configurationDirect link to heading(runtime-scan-overrides-configuration)
- Added CLI options overriding API specification configurations, target URL, and authentication hooks directly from the CLI for a scan during runtime.

#### Identifying final results in chain testsDirect link to heading(identifying-final-results-in-chain-tests)
- Added a flag to chain test results indicating whether a result is final or an intermediate step.

#### Scan queueing on runnersDirect link to heading(scan-queueing-on-runners)
- Added the `traceable scan queue` command to queue a scan on a runner by ID, name, or label.

#### Authentication hook support for Postman reachability trafficDirect link to heading(authentication-hook-support-for-postman-reachability-traffic)
- Added authentication hook support for Postman reachability requests, enabling authenticated reachability results to be captured.

#### CI build metadata for scansDirect link to heading(ci-build-metadata-for-scans)
- Added CLI options for attaching CI pipeline context to scan runs.

#### CA certificate support through Kubernetes secretsDirect link to heading(ca-certificate-support-through-kubernetes-secrets)
- Added support in the Helm chart for mounting a CA certificate from a Kubernetes secret.

#### Parallel download of reachability test suitesDirect link to heading(parallel-download-of-reachability-test-suites)
- Reduced wait time by downloading test suites through multiple parallel workers.

#### Console output stream separationDirect link to heading(console-output-stream-separation)
- Updated the RPA CLI to write console output to stderr and version output to stdout, enabling clean output capture in CI pipelines.

#### Python 3.12 runtime and dependency updatesDirect link to heading(python-3.12-runtime-and-dependency-updates)
- Updated the RPA CLI runtime to Python 3.12.

### Resolved issuesDirect link to heading(resolved-issues-8)

#### Security header false positivesDirect link to heading(security-header-false-positives)
- Resolved an issue where the X-Frame-Options plugin mishandled multi-origin header formats.
- Resolved an issue where X-XSS-Protection was flagged as a misconfiguration even when block mode was not required.

#### TLS Not Implemented plugin false positives on internal hostsDirect link to heading(tls-not-implemented-plugin-false-positives-on-internal-hosts)
- Resolved an issue where localhost, loopback, and link-local addresses produced false positive vulnerability findings.

#### JWT Algorithm Confusion results for endpoints with multiple JWT attributesDirect link to heading(jwt-algorithm-confusion-results-for-endpoints-with-multiple-jwt-attributes)
- Resolved an issue where the JWT Algorithm Confusion plugin silently dropped results for endpoints with more than one JWT attribute.

#### Actionable errors for failed specification file uploadsDirect link to heading(actionable-errors-for-failed-specification-file-uploads)
- Resolved an issue where spec file upload failures failed silently instead of surfacing an actionable error.

#### Helm chart thread count overrideDirect link to heading(helm-chart-thread-count-override)
- Resolved an issue where the Helm chart passed a hardcoded thread count even when no value was configured, overriding the thread count set on the Traceable platform.

#### Dependency rule ordering for OpenAPI reachability scansDirect link to heading(dependency-rule-ordering-for-openapi-reachability-scans)
- Resolved an issue where API exclusions in dependency rules were silently ignored.
- Resolved an issue where dependency rule ordering was not being honored for OAS specifications.
* * *

## 2.7.0 - 10^th^ JulyDirect link to heading(id-2.7.0-10th-july)

RPA CLI 2.7.0 release provides the following updates:

### UpdatesDirect link to heading(updates-10)

#### Vulnerability detection methodology for custom pluginsDirect link to heading(vulnerability-detection-methodology-for-custom-plugins)
- Added automatic reporting of whether a custom plugin's detection methodology is active or passive, based on the plugin type configured in the Traceable platform.

#### Connection error visibility in threshold messagesDirect link to heading(connection-error-visibility-in-threshold-messages)
- Improved error threshold messages to include the actual connection error that triggered the threshold, making it easier to diagnose scan connectivity issues.

#### Human-readable dependent test failure messagesDirect link to heading(human-readable-dependent-test-failure-messages)
- Improved dependent test failure messages to show human-readable status names, along with the actual test ID, instead of internal identifiers and raw enum values.

#### Test result classification for errors and skipsDirect link to heading(test-result-classification-for-errors-and-skips)
- Improved classification of skipped and errored tests to report more specific reasons, improving filtering and diagnostics in scan reports.

### Resolved IssuesDirect link to heading(resolved-issues-9)

#### Nested array handling in the request bodyDirect link to heading(nested-array-handling-in-the-request-body)
- Resolved an issue where request bodies containing nested arrays were not properly reconstructed for test mutations, which could cause incorrect payloads to be sent.

#### X-XSS-Protection header false positiveDirect link to heading(x-xss-protection-header-false-positive)
- Resolved an issue where the X-XSS-Protection security header plugin incorrectly flagged headers as invalid when values contained spaces around directives.

#### Collaborator-based test timeout handlingDirect link to heading(collaborator-based-test-timeout-handling)
- Resolved an issue where collaborator assertion tests were reported as errors when the request timed out, instead of being correctly marked as awaiting asynchronous verification.

#### gRPC error detail reportingDirect link to heading(grpc-error-detail-reporting)
- Resolved an issue where incorrect error details were reported due to the wrong field being extracted from the gRPC error code tuple.

#### Plugin run duration in test resultsDirect link to heading(plugin-run-duration-in-test-results)
- Resolved an issue where the plugin run duration was not included in the terminal test details when the recorded duration was zero.
* * *

## 2.6.1 - 12^th^ JuneDirect link to heading(id-2.6.1-12th-june)

RPA CLI 2.6.1 release provides the following updates:

### UpdatesDirect link to heading(updates-11)

#### mTLS authentication hook supportDirect link to heading(mtls-authentication-hook-support)
- Added support for mTLS using authentication hooks, allowing client certificates to be configured per-host.

#### Inline encoding support for custom YAML pluginsDirect link to heading(inline-encoding-support-for-custom-yaml-plugins)
- Added support for declaring encodings directly within custom YAML test plugin definitions. The RPA CLI now validates configured encoding types to ensure correct test execution.

#### Plugin execution duration in test resultsDirect link to heading(plugin-execution-duration-in-test-results)
- Added plugin execution duration to test results, providing visibility into the time taken by each plugin during scan execution.

#### Optimized security header plugin executionDirect link to heading(optimized-security-header-plugin-execution)
- Improved security header plugin execution by caching results per API endpoint, preventing redundant checks across multiple requests to the same endpoint.

### Resolved IssuesDirect link to heading(resolved-issues-10)

#### Scan orchestrator gRPC stream errorDirect link to heading(scan-orchestrator-grpc-stream-error)
- Resolved an issue where the scan orchestrator could enter an infinite loop when gRPC stream errors occurred during scan state refresh, causing scans to hang indefinitely.

#### Heartbleed TLS plugin false positiveDirect link to heading(heartbleed-tls-plugin-false-positive)
- Resolved an issue where an incorrect server hello assertion check in the Heartbleed TLS plugin could result in false positive vulnerability findings.

#### gRPC error detail reportingDirect link to heading(grpc-error-detail-reporting-1)
* * *

## 2.6.0 - 20^th^ MayDirect link to heading(id-2.6.0-20th-may)

RPA CLI 2.6.0 release provides the following updates:

### UpdatesDirect link to heading(updates-12)

#### Resume support for interrupted scansDirect link to heading(resume-support-for-interrupted-scans)
- Added support for resuming interrupted scans, allowing runners to continue previously errored or aborted scans.

#### Payload encoding support for test mutationsDirect link to heading(payload-encoding-support-for-test-mutations)
- Added payload encoding support for test mutations, including URL, Base64, HTML, Unicode, Hex, random case, homoglyph, zero-width character, and leet speak encodings.

### Resolved IssuesDirect link to heading(resolved-issues-11)

#### Improved test duration calculationDirect link to heading(improved-test-duration-calculation)
- Resolved an issue where the test duration reported only the response time. The test duration now includes all stages of text execution.

#### Thread resource cleanupDirect link to heading(thread-resource-cleanup)
- Resolved a resource leak where completed processes and thread holders were not cleared between scan cycles, preventing stale state accumulation.

#### Parent test chain isolationDirect link to heading(parent-test-chain-isolation)
- Resolved an issue where the parent test results chain was merged across different plugins, causing incorrect chain data in uploaded results.
* * *

## 2.5.1 - 23^rd^ AprilDirect link to heading(id-2.5.1-23rd-april)

RPA CLI 2.5.1 release provides the following updates:

### UpdatesDirect link to heading(updates-13)

#### Automatic scan abort on unrecoverable runner failuresDirect link to heading(automatic-scan-abort-on-unrecoverable-runner-failures)
- Added automatic scan abort when unrecoverable failures occur during runner startup, ensuring scans move to the *Aborted* state instead of remaining stuck in the *Scheduled* state.

#### Domain mapping configuration patternDirect link to heading(domain-mapping-configuration-pattern)
- Updated domain mapping configuration to use a new list-based pattern format and resolved an issue where regex-based client configurations defined in `config.py` were not applied correctly.

### Resolved IssuesDirect link to heading(resolved-issues-12)

#### Request body UTF-8 encodingDirect link to heading(request-body-utf-8-encoding)
- Resolved an issue where request bodies were not properly encoded to UTF-8 before being sent, which caused failures for certain content types.

#### Multithreading throughputDirect link to heading(multithreading-throughput)
- Resolved issues in multithreading that could affect scan throughput.
* * *

## 2.5.0 - 9^th^ AprilDirect link to heading(id-2.5.0-9th-april)

RPA CLI 2.5.0 release provides the following updates:

### UpdatesDirect link to heading(updates-14)

#### JWT plugin exclusion controlsDirect link to heading(jwt-plugin-exclusion-controls)
- Improved JWT plugin exclusions by introducing regex-based controls for headers and parameters, enabling more precise input evaluation during testing.

#### Adaptive scan executionDirect link to heading(adaptive-scan-execution)
- Improved scan stability by enabling automatic adaptation to system memory pressure, ensuring reliable execution for large or long-running scans.

#### Connection reliability improvementsDirect link to heading(connection-reliability-improvements)
- Improved connection stability through enhancements to gRPC communication and HTTP client handling.

#### Automatic disk cleanupDirect link to heading(automatic-disk-cleanup)
- Improved disk management by automatically removing test scan files after processing, reducing disk usage and eliminating manual cleanup.

#### Parallel result uploadingDirect link to heading(parallel-result-uploading)
- Improved result upload performance with multi-threaded processing, increasing throughput and reducing completion time for large scans.

#### Refined gRPC timeout configurationDirect link to heading(refined-grpc-timeout-configuration)
- Improved timeout handling by replacing a single timeout configuration with separate settings for control and data channels.
- Improved reliability across varying network conditions by setting `timeout_control`to *30* seconds and `timeout_data` to *120* seconds,

### Resolved IssuesDirect link to heading(resolved-issues-13)

#### Remote configuration consistencyDirect link to heading(remote-configuration-consistency)
- Resolved an issue where remote configuration changes did not take effect between consecutive scans.

#### Environment detection consistencyDirect link to heading(environment-detection-consistency)
- Resolved inconsistencies in containerized environment detection, ensuring accurate and reliable CPU and memory usage reporting.

#### Idle timeout handling during reachabilityDirect link to heading(idle-timeout-handling-during-reachability)
- Resolved an issue where idle timeouts triggered incorrectly during reachability tests and while results were still uploading.
- Resolved an issue where scans terminated prematurely; scans now complete the reachability phase reliably.

#### Accurate reachability status reportingDirect link to heading(accurate-reachability-status-reporting)
- Resolved an issue where unreachable endpoints were reported as *Error* instead of *Not Reachable.*

#### Memory usage optimizationDirect link to heading(memory-usage-optimization)
- Resolved memory leaks related to scan processing and chained test cases.
* * *

## 2.4.4 - 24^th^ MarchDirect link to heading(id-2.4.4-24th-march)

RPA CLI 2.4.4 release provides the following updates:

### UpdatesDirect link to heading(updates-15)

#### Faster scans with parallel reachability testingDirect link to heading(faster-scans-with-parallel-reachability-testing)
- Introduced multi-threaded reachability testing for replay and live scans, enabling parallel execution and reducing overall scan time.

#### Enhanced gRPC-to-HTTP error mappingDirect link to heading(enhanced-grpc-to-http-error-mapping)
- Improved protocol accuracy by adding support for previously unmapped gRPC error codes, including `UNKNOWN`, `DEADLINE_EXCEEDED`, `UNIMPLEMENTED`, `INTERNAL`, `UNAVAILABLE`, and `DATA_LOSS`.

### Resolved IssuesDirect link to heading(resolved-issues-14)

#### Reliable result and log deliveryDirect link to heading(reliable-result-and-log-delivery)
- Resolved an issue where test results and scan logs were not consistently flushed, eliminating potential data loss.

#### Correct client Stats logging behaviorDirect link to heading(correct-client-stats-logging-behavior)
- Resolved an issue causing gRPC and HTTP client stats to be logged on every request. Logging now correctly follows the configured interval.
* * *

## 2.4.3 - 10^th^ MarchDirect link to heading(id-2.4.3-10th-march)

RPA CLI 2.4.3 release provides the following updates:

### UpdatesDirect link to heading(updates-16)

#### Clearer logging and better controlDirect link to heading(clearer-logging-and-better-control)
- Added split logging in hook testing to separate customer-facing errors from system logs for faster troubleshooting.
- Introduced API-based filtering to provide precise control over traffic inspection and test execution.

#### Enhanced XML support and smarter assertionsDirect link to heading(enhanced-xml-support-and-smarter-assertions)
- Improved XML parsing and strengthened AST-based assertion operators in XML payloads.
- Added support for OpenAPI-driven testing, including:
 - Security schemes for endpoint-specific token generation.
 - Server URLs for accurate targeting.
 - Request and response schemas for validation.
 - Parameters for improved coverage and consistency.

#### Improved scan lifecycle handlingDirect link to heading(improved-scan-lifecycle-handling)
- Updated scan behavior to transition `IDLE_TIME_OUT` when it exceeds the configured idle duration, ensuring predictable scan execution.

### Resolved IssuesDirect link to heading(resolved-issues-15)

#### Stronger detection and protocol accuracyDirect link to heading(stronger-detection-and-protocol-accuracy)
- Resolved weak algorithm reporting to improve detection reliability.
- Resolved double-encoding issues to ensure consistent payload interpretation.
- Corrected `HTTP/2` response code handling for accurate protocol behavior.
- Resolved root element parsing errors to improve request validation.

#### Payload processing and encodingDirect link to heading(payload-processing-and-encoding)
- Resolved double-encoding issues affecting payload processing.

#### Protocol handlingDirect link to heading(protocol-handling)
- Resolved `HTTP/2` response code handling issues.

#### Request validationDirect link to heading(request-validation)
- Resolved root element parsing errors impacting request validation.
* * *

## 2.4.2 - 11^th^ FebruaryDirect link to heading(id-2.4.2-11th-february)

RPA CLI 2.4.2 release provides the following updates:

### Resolved IssuesDirect link to heading(resolved-issues-16)

#### UTF-8 double encodingDirect link to heading(utf-8-double-encoding)
- Resolved an issue where certain values were being encoded twice during UTF-8 processing.
* * *

## 2.4.1 - 6^th^ FebruaryDirect link to heading(id-2.4.1-6th-february)

RPA CLI 2.4.1 release provides the following updates:

### UpdatesDirect link to heading(updates-17)

#### Added HTTP/2 API supportDirect link to heading(added-http-2-api-support)
- Added support for making API calls over HTTP/2.

#### Added HTTPS scheme support for client proxy configurationDirect link to heading(added-https-scheme-support-for-client-proxy-configuration)
- Added a `scheme` field for the client proxy configuration to support HTTPS proxy protocols.

#### Automatic config file creationDirect link to heading(automatic-config-file-creation)
- Added automatic creation of `config.yaml` when it is not present in the home directory.

### Resolved IssuesDirect link to heading(resolved-issues-17)

#### Data suppression handling for dotted header and cookie namesDirect link to heading(data-suppression-handling-for-dotted-header-and-cookie-names)
- Resolved an issue in the data suppression logic to handle headers and cookies containing dots in their names correctly.

#### Executable permission missing in tarball distributionsDirect link to heading(executable-permission-missing-in-tarball-distributions)
- Resolved an issue where the `traceable` binary lacked executable permissions in tarball-based distributions.

#### Scan abort after connection failuresDirect link to heading(scan-abort-after-connection-failures)
- Resolved an issue where scans were aborted after five consecutive connection failures with the Traceable platform.
* * *

## 2.4.0 - 2^nd^ FebruaryDirect link to heading(id-2.4.0-2nd-february)

RPA CLI 2.4.0 release provides the following updates:

### UpdatesDirect link to heading(updates-18)

#### OpenTelemetry \(OTEL\) logging supportDirect link to heading(opentelemetry-otel-logging-support)
- Added OpenTelemetry \(OTEL\) logging support to enable standardized telemetry export for logs and metrics.

#### Helm configuration managementDirect link to heading(helm-configuration-management)
- Added *ConfigMap* support in the Helm chart to allow externalized and declarative configuration management.

#### Log upload and backpressure handlingDirect link to heading(log-upload-and-backpressure-handling)
- Implemented staggered log emission to improve backpressure handling during high-throughput scenarios.

#### Resource metrics accuracyDirect link to heading(resource-metrics-accuracy)
- Normalized process-level CPU metrics to ensure accurate and comparable resource utilization reporting across environments.

#### Scan logging optimizationDirect link to heading(scan-logging-optimization)
- Removed DAST-based logging for replay and live scans to eliminate redundant telemetry and reduce overall log volume.

### Resolved IssuesDirect link to heading(resolved-issues-18)

#### Dictionary value serializationDirect link to heading(dictionary-value-serialization)
- Resolved an encoding issue where dictionary values passed as strings were not correctly serialized before processing.

#### Local hook executionDirect link to heading(local-hook-execution)
- Resolved an issue where locally configured hooks were not being loaded during runtime.
* * *

## 2.3.0 - 15^th^ JanuaryDirect link to heading(id-2.3.0-15th-january)

RPA CLI 2.3.0 release provides the following updates:

### UpdatesDirect link to heading(updates-19)

#### Improved JWT algorithm confusion scan pre-checksDirect link to heading(improved-jwt-algorithm-confusion-scan-pre-checks)
- Added a pre-check to the JWT algorithm confusion scan to skip API endpoints that do not validate JWT signatures, reducing false positives and improving scan efficiency.

### Resolved IssuesDirect link to heading(resolved-issues-19)

#### Scan log retention flag namesDirect link to heading(scan-log-retention-flag-names)
- Resolved an issue where incorrect scan log retention flag names \(`--scan-max-retention-count` and `--scan-max-retention-days`\) were used in the `install.sh` script.

#### gRPC client configurationDirect link to heading(grpc-client-configuration)
- Resolved a configuration error that occurred when setting gRPC client options without explicitly specifying a timeout.
* * *

## 2.2.1 - 2^nd^ JanuaryDirect link to heading(id-2.2.1-2nd-january)

RPA CLI 2.2.1 release provides the following updates:

### UpdatesDirect link to heading(updates-20)

#### Added memory backpressure handlingDirect link to heading(added-memory-backpressure-handling)
- Added memory backpressure handling to prevent out-of-memory errors during large or long-running scans.

#### Introduced request and response YAML wrapperDirect link to heading(introduced-request-and-response-yaml-wrapper)
- Introduced a YAML wrapper for request and response configuration, enabling more flexible definition of test attributes.

### Resolved IssuesDirect link to heading(resolved-issues-20)

#### Scan log uploadDirect link to heading(scan-log-upload)
- Resolved an issue where some scan logs were not uploaded correctly to the platform.

#### Proxy configuration via environment variablesDirect link to heading(proxy-configuration-via-environment-variables)
- Resolved an issue where proxy settings defined through environment variables were not consistently applied.

#### Header and cookie encodingDirect link to heading(header-and-cookie-encoding)
- Resolved an issue where special characters caused corruption in header and cookie encodings.

| [Previous 2026](../../../../release-notes/runtime-protection-agent/waap-release-notes/2026.md) | [Next Product Release Notes 2026](../../../../release-notes/runtime-protection-agent/waap-release-notes/2026/product-release-note-2026.md) |

Last updated 5 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This page contains release notes for Harness RPA \(Runtime Protection Agent\) CLI v2. CLI v1 remains supported but no longer receives feature updates or enhancements.