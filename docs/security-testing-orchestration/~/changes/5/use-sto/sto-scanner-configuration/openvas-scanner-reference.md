---
title: "openvas-scanner-reference"
path: /security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/openvas-scanner-reference.md
depth: 6
in_degree: 11
out_degree: 13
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

### Custom Scan step settings for OpenVAS scansDirect link to heading(custom-scan-step-settings-for-openvas-scans)

#### Scanner settingsDirect link to heading(scanner-settings)

These settings are required for most scanners. For more information, go to the reference for the scanner integration you're setting up.
The scanner name. This is required for all Custom Scan steps.

**Key**

**Value**

The target type to scan.

The [scan mode](../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/sto-workflows-overview.md) to use.

Specify the type of scan to run when `policy_type` is `orchestratedScan`.

Specify one of the following.

Run a default scan:

Run a host discovery scan on the network:

Run a network discovery scan:

Run a full and very deep discovery scan:

Run a system discovery scan on the network:

#### Target and variantDirect link to heading(target-and-variant)

Every Custom Scan step needs a [target and baseline](../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/targets-and-baselines.md).
A user-defined label for the code repository, container, application, or configuration to scan. Specify a unique, descriptive name. This makes it much easier to navigate your scan results in the STO UI.

A [user-defined label](../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/targets-and-baselines.md) for the branch, tag, or other target variant to scan.

#### Product accessDirect link to heading(product-access)

These settings are available to access your OpenVAS SaaS instance when `policy_type` is `orchestratedScan`.

You should [create Harness text secrets](../../../../../../harness-platform/use-harness-platform/secrets/add-use-text-secrets.md) for your encrypted passwords/tokens and reference them using the format `<+secrets.getValue("my-access-token")>`.

**Product access keys**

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

| [Previous Nmap \(Network Mapper\) step configuration](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/nmap-scanner-reference.md) | [Next OpenAI Codex Security step configuration](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/openai-codex-security-step-configuration.md) |

Last updated 1 month ago

Was this helpful?
```
product_name
```
```
openvas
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
ingestionOnly
```
```
product_config_name
```
```
default
```
```
host-discovery
```
```
network-discovery
```
```
full-and-very-deep
```
```
openvas-system-discovery
```
```
target_name
```
```
target_variant
```
```
product_domain
```
```
product_app_id
```
```
product_access_token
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

You can scan your application instances and ingest results from [OpenVAS](https://www.openvas.org/).