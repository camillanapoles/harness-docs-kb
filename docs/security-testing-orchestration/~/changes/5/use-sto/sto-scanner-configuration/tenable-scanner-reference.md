---
title: "tenable-scanner-reference"
path: /security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/tenable-scanner-reference.md
depth: 6
in_degree: 11
out_degree: 14
images_b64: 0
---
### Workflow descriptionsDirect link to heading(workflow-descriptions)

Orchestration/extraction workflows

This workflow applies to scanner integrations that support [`orchestratedScan`](../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/run-an-orchestrated-scan-in-sto.md) or [`dataLoad`](../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/extraction-scans.md) scan modes.
1. Add a **Build** or **Security** stage to your pipeline.
2. If you're scanning a code repository, set up your [codebase](../../../../../../continuous-integration/use-harness-ci/use-harness-ci/codebase-configuration/create-and-configure-a-codebase.md).
3. Add a [Custom Scan](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-custom-scanning-and-ingestion/custom-scan-reference.md) step.
4. Review the for additional requirements and relevant information.
If you're setting up a scan on a Kubernetes or Docker build infrastructure, you need to add a to the stage.
5. Add the relevant `key:value` pairs to **Settings**.

Ingestion workflows

This workflow applies to scanner integrations that support Ingestion mode.
1. Add a Build or Security stage to your pipeline.
2. Add a Run step and set it up to save your scan results to a shared folder.
For more information, go to [Run an ingestion scan in an STO Pipeline](../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/ingest-scan-results-into-an-sto-pipeline.md).
3. Add a [Custom Scan](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-custom-scanning-and-ingestion/custom-scan-reference.md) step.
4. Review the for additional requirements and relevant information.
5. Add the relevant `key:value` pairs to **Settings**.

### Custom Scan step settings for Tenable scans in STODirect link to heading(custom-scan-step-settings-for-tenable-scans-in-sto)

The recommended workflow is to add a Custom Scan step to a Security or Build stage and then configure it as described below.

#### Scanner settingsDirect link to heading(scanner-settings)

These settings are all required.
**Key**

**Value**

The target type to scan.

Must be one of the following.

The [scan mode](../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/sto-workflows-overview.md) to use.

Use the legacy Nessus scan inside tenableIO:

#### Target and variantDirect link to heading(target-and-variant)

Every Custom Scan step needs a [target and baseline](../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/targets-and-baselines.md).
A user-defined label for the code repository, container, application, or configuration to scan. Specify a unique, descriptive name. This makes it much easier to navigate your scan results in the STO UI.

A [user-defined label](../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/targets-and-baselines.md) for the branch, tag, or other target variant to scan.

#### InstanceDirect link to heading(instance)

These settings apply to Custom Scan steps when both of these conditions are true:
1. The `policy_type` is `orchestratedScan` or `dataLoad`.
2. The `scan_type` is `instance`.
Domain of the application instance to scan. You can include the full path to the app in this field, or split the full path between the `instance_domain` and the `instance_path` settings. Example: `https://myapp.io/portal/us`

Path to append to the application instance domain, if you're splitting the full path between the `instance_domain` and the `instance_path` settings. For example, you might specify the domain as `https://myapp.io` and the path as `/portal/us`.

One of the following: `HTTPS` is the default.

The TCP port used by the scanned app.

The username for authenticating with the scanned app.

You should create a Harness text secret with your encrypted password and reference the secret using the format `<+secrets.getValue("container-access-id")>`. For more information, go to [Add and reference text secrets](../../../../../../harness-platform/use-harness-platform/secrets/add-use-text-secrets.md).

#### Product accessDirect link to heading(product-access)

These settings are available to access your Tenable instance when `policy_type` is `orchestratedScan`.

You should [create Harness text secrets](../../../../../../harness-platform/use-harness-platform/secrets/add-use-text-secrets.md) for your encrypted passwords/tokens and reference them using the format `<+secrets.getValue("my-access-token")>`.

**Product access keys**

#### Ingestion fileDirect link to heading(ingestion-file)

This setting applies to Custom Scan steps when the `policy_type` is [`ingestionOnly`](../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/ingest-scan-results-into-an-sto-pipeline.md).

The path to your scan results when running an [Ingestion scan](../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/ingest-scan-results-into-an-sto-pipeline.md), for example `/shared/scan_results/myscan.latest.sarif`.
- The data file must be in a for the scanner.
- The data file must be accessible to the scan step. It's good practice to save your scan results to a in your stage. In the visual editor, go to the stage where you're running the scan. Then go to **Overview** > **Shared Paths**. You can also add the path to the YAML stage definition like this:

#### Fail on SeverityDirect link to heading(fail-on-severity)

If the scan finds any vulnerability with the specified [severity level](../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/severities.md) or higher, the pipeline fails automatically. `NONE` means do not fail on severity.

For more information, go to:
- [STO workflows for blocking builds and PRs](../../../../../../security-testing-orchestration/~/changes/5/troubleshooting-and-resources/sto-use-cases/stop-builds-based-on-scan-results/stop-pipelines-overview.md).
- [Exemptions to override Fail on Severity thresholds for specific issues in STO](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-exempt-issues/exemption-workflows.md)

### Proxy settingsDirect link to heading(proxy-settings)

This step supports private network connectivity if you're using Harness Cloud infrastructure. For information on connectivity options, see [IP allowlisting](../../../../../../harness-platform/use-harness-platform/references/network-and-security/ip-allowlisting.md). When using proxy configurations, the `HTTPS_PROXY` and `HTTP_PROXY` variables are automatically set to route traffic through the secure tunnel. If there are specific addresses that you want to bypass the proxy, you can define those in the `NO_PROXY` variable. This can be configured in the **Settings** of your step.

If you need to configure a different proxy, you can manually set the `HTTPS_PROXY`, `HTTP_PROXY`, and `NO_PROXY` variables in the **Settings** of your step.

**Definitions of Proxy variables:**
- `HTTPS_PROXY`: Specify the proxy server for HTTPS requests, example `https://sc.internal.harness.io`
- `HTTP_PROXY`: Specify the proxy server for HTTP requests, example `http://sc.internal.harness.io`
- `NO_PROXY`: Specify the domains as comma-separated values that should bypass the proxy. This allows you to exclude certain traffic from being routed through the proxy.

| [Previous Sysdig step configuration](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/sysdig-scanner-reference.md) | [Next Veracode step configuration](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/veracode-scanner-reference.md) |

Last updated 1 month ago

Was this helpful?
```
product_name
```
```
tenableio
```
```
scan_type
```
```
instance
```
```
policy_type
```
```
orchestratedScan
```
```
dataLoad
```
```
ingestionOnly
```
```
product_config_name
```
```
legacy-web-application-scan
```
```
target_name
```
```
target_variant
```
```
instance_domain
```
```
instance_path
```
```
instance_protocol
```
```
HTTPS
```
```
HTTP
```
```
instance_port
```
```
instance_username
```
```
instance_password
```
```
product_domain
```
```
product_access_id
```
```
product_access_token
```
```
product_policy_id
```
```
product_scanner_id
```
```
product_template_uuid
```
```
ingestion_file
```
```
  - stage:
   spec:
    sharedPaths:
     - /shared/scan_results
```
```
fail_on_severity
```
```
CRITICAL
```
```
MEDIUM
```
```
LOW
```
```
INFO
```
```
NONE
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

You can scan your container images and application instances using [Tenable](https://docs.tenable.com/) and then ingest the results from Harness.