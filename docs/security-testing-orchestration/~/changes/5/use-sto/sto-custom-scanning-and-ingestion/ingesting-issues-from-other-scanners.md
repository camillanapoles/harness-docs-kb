---
title: "ingesting-issues-from-other-scanners"
path: /security-testing-orchestration/~/changes/5/use-sto/sto-custom-scanning-and-ingestion/ingesting-issues-from-other-scanners.md
depth: 6
in_degree: 9
out_degree: 5
images_b64: 2
---
### Pipeline example for ingesting data from an unsupported schema into STODirect link to heading(pipeline-example-for-ingesting-data-from-an-unsupported-schema-into-sto)

The following pipeline shows an end-to-end ingestion workflow. The pipeline consist of a Security stage with two steps:
1. A Run step that generates a JSON data file `/shared/scan_results/example.json` in the format described above.
2. A Custom Ingest step that ingests and normalizes the data from `/shared/scan_results/example.json`.

![][img-1]

### jq filtersDirect link to heading(jq-filters)

You can use `jq` filters to transform scanner results into the format needed for ingestion. Find the specific filter for your scanner below. Save this filter to a file \(e.g., `my_filter.jq`\). Then, process the scan results by passing the filter file and the results file to `jq` like this:

This command uses the filter to generate the correctly formatted output.

| [Previous Ingest SARIF scan results](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-custom-scanning-and-ingestion/ingest-sarif-data.md) | [Next Security Issues](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-security-issues.md) |

Last updated 1 month ago

Was this helpful?
```
"meta":
   { ... },
   "issues": [
    { "issue-1" : "data" },
    { "issue-2" : "data" },
    { "issue-3" : "data" }
}
```
```
{
  "issueName": "Example Issue",
  "issueDescription": "Description here...",
  "_raw": {
    "scannerVersion": "2.5.1",
    "ruleId": "CUSTOM-001",
    "customMetric": 42,
    "tags": ["security", "injection", "web"],
    "anyOtherField": "Scanners can include any additional custom data here"
  }
}
```
```
{
  "issueName": "hardcode_tmp_directory",
  "referenceIdentifiers": [
   {
     "type": "cwe",
     "id": "79"
   }
  ],
  "_rawIssueCwe": {
   "id": 377,
   "link": "https://cwe.mitre.org/data.definitions/377.html"
  },
  "_rawMoreInfo": "https://bandit.readthedocs.io/en/1.7.4/plugins/b108_hardcoded_tmp_directory.html",
  "_rawColOffset": 31
}
```
```
pipeline:
 projectIdentifier: myProject
 orgIdentifier: default
 tags: {}
 stages:
  - stage:
    name: custom-scan-stage
    identifier: customscanstage
    type: SecurityTests
    spec:
     cloneCodebase: false
     execution:
      steps:
       - step:
         type: Run
         name: generate-scan-data
         identifier: Run_1
         spec:
          connectorRef: CONTAINER_IMAGE_REGISTRY_CONNECTOR
          image: alpine:latest
          shell: Sh
          command: |-
           cat <<EOF >> /shared/scan_results/example.json
           {
             "meta":{
              "key":[
                "issueName"
              ],
              "subproduct":"MyCustomScanner"
             },
             "issues":[
              {
                "subproduct":"MyCustomScanTool",
                "issueName":"Cross Site Scripting",
                "issueDescription":"Lorem ipsum...",
                "fileName":"homepage-jobs.php",
                "remediationSteps":"Fix me fast.",
                "risk":"high",
                "severity":8,
                "status":"open",
                "referenceIdentifiers":[
                 {
                   "type":"cwe",
                   "id":"79"
                 }
                ]
              }
             ]
           }
           EOF
           ls /shared/scan_results
           cat /shared/scan_results/example.json
       - step:
         type: CustomIngest
         name: ingest-scan-data
         identifier: CustomIngest_1
         spec:
          mode: ingestion
          config: default
          target:
           name: external-scanner-test
           type: repository
           variant: main
          advanced:
           log:
            level: info
          ingestion:
           file: /shared/scan_results/example.json
     sharedPaths:
      - /shared/scan_results
     caching:
      enabled: false
      paths: []
     platform:
      os: Linux
      arch: Amd64
     runtime:
      type: Cloud
      spec: {}
 identifier: custom_ingestion_JSON_test
 name: custom ingestion JSON test
```
```bash
jq -f my_filter.jq scanner_output.json > formatted_results.json
```
```
{
 "meta": {
  "subproduct": "CrowdStrike Falcon",
  "key": ["issueName"]
 },
 "issues": [
  .Vulnerabilities[] | {
   "subproduct": "CrowdStrike Falcon",
   "issueName": .Vulnerability.CVEID?,
   "issueDescription": .Vulnerability.Details.description?,
   "fileName": "\(.ImageInfo.Repository?):\(.ImageInfo.Tag?)",
   "remediationSteps": (
    if .Vulnerability.FixedVersions? != null and (.Vulnerability.FixedVersions? | length) > 0 then
     "Upgrade to: " + (.Vulnerability.FixedVersions? | join(", "))
    else
     null
    end
   ),
   "risk": .Vulnerability.Details.severity?,
   "severity": (.Vulnerability.Details.cvss_v3_score.base_score? | tonumber? // null),
   "status": "open",
   "referenceIdentifiers": [
    {
     "type": "cve",
     "id": .Vulnerability.CVEID?
    }
   ]
  }
 ]
}
```
```
{
 meta: {
  key: [
   "issueName"
  ],
  subproduct: "mend v3 sca"
 },
 issues: (
  [
   .. |
   select(type == "object" and .vulnerabilities? != null) |
   .vulnerabilities[] |
   {
    subproduct: "mend v3 sca",
    issueName: .name,
    issueDescription: (if .description then .description else "No description provided" end),
    fileName: (input_filename // "unknown"),
    remediationSteps: (.topFix.fixResolution // "No remediation steps provided"),
    risk: (
     if .severity == "HIGH" or .severity == "CRITICAL" then "high"
     elif .severity == "MEDIUM" then "medium"
     else "low"
     end
    ),
    severity: (
     if .score then .score
     elif .severity == "CRITICAL" then 9
     elif .severity == "HIGH" then 7
     elif .severity == "MEDIUM" then 5
     else 3
     end
    ),
    status: (issue.status // "open"),
    referenceIdentifiers: [
     {
      type: (if (.name | startswith("CVE-")) then "cve"
         elif (.name | startswith("CWE-")) then "cwe"
         else "other" end),
      id: (if (.name | startswith("CVE-")) then (.name | .[4:])
        elif (.name | startswith("CWE-")) then (.name | .[4:])
        else .name end)
     }
    ]
   }
  ] | unique_by(.issueName + .fileName)
 )
}
```
```php
def get_reference_identifiers(issue_type):
 [
  (if issue_type.cwe != null and issue_type.cwe.url != "" then [{type: "cwe", id: (issue_type.cwe.url | split("/")[-1] | split(".")[0])}] else [] end),
  (issue_type.references // [] | map({type: "reference", id: .}) | map(select(.id != ""))),
  (if issue_type.pcidss != null and issue_type.pcidss.title != "" then [{type: "pcidss", id: issue_type.pcidss.title}] else [] end),
  (if issue_type.nist != null and issue_type.nist.url != "" then [{type: "nist", id: issue_type.nist.url}] else [] end),
  (if issue_type.hipaa != null and issue_type.hipaa.title != "" then [{type: "hipaa", id: issue_type.hipaa.title}] else [] end),
  (if issue_type.hitrust != null and issue_type.hitrust.title != "" then [{type: "hitrust", id: issue_type.hitrust.title}] else [] end),
  (if issue_type.owasp != null and issue_type.owasp.url != "" then [{type: "owasp", id: issue_type.owasp.url}] else [] end),
  (if issue_type.owasp2021 != null and issue_type.owasp2021.url != "" then [{type: "owasp2021", id: issue_type.owasp2021.url}] else [] end),
  (if issue_type.capec != null and issue_type.capec.url != "" then [{type: "capec", id: issue_type.capec.url}] else [] end),
  (if issue_type.sansTop25 != null and issue_type.sansTop25.title != "" then [{type: "sansTop25", id: issue_type.sansTop25}] else [] end)
 ] | add;

def transform_issue(language; issue):
 {
  subproduct: language,
  issueName: issue.type.name,
  issueDescription: issue.type.description,
  fileName: (issue.Findings // [] | map(.sharedStep.File) | .[0] // "Unknown"),
  remediationSteps: (issue.type.recommendation | join("; ")),
  risk: issue.type.risk | ascii_downcase,
  severity: (issue.type.risk | ascii_downcase |
   if . == "high" then 8
   elif . == "medium" then 5
   elif . == "low" then 2
   else 0 end),
  status: (issue.status // "open"),
  referenceIdentifiers: get_reference_identifiers(issue.type)
 };

{
 meta: {
  key: ["issueName"],
  subproduct: "mend v3 SAST"
 },
 issues: [
  .[] | .results[] | . as $outer |
  $outer.results[] | transform_issue($outer.language; .)
 ]
}
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

You can ingest custom issues from any scanning tool. STO supports a generic JSON format for ingesting data from unsupported scanners that cannot publish to SARIF.

#### Important notes for importing data from unsupported scanners into STODirect link to heading(important-notes-for-importing-data-from-unsupported-scanners-into-sto)
- This workflow is intended for scanners that have no supported integration in STO. Harness recommends that you always use the documented workflow for supported scanners. For a list of all STO-supported scanners, go to [What's supported](../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/sto-whats-supported/sto-deployments.md) and click **Harness STO scanner support** to expand.
- [SARIF](https://docs.oasis-open.org/sarif/sarif/v2.1.0/sarif-v2.1.0.md) is an open data format supported by many scan tools. If your scanner supports this format, publish your results to SARIF. For more information, go to [Ingest SARIF results](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-custom-scanning-and-ingestion/ingest-sarif-data.md).
- For STO to ingest your scan results, the ingestion file must match the specified below.

#### Required steps to ingest data from unsupported scanners into STODirect link to heading(required-steps-to-ingest-data-from-unsupported-scanners-into-sto)
1. Add a shared path such as `/shared/scan_results` to the stage. Go to **Overview** > **Shared Paths** in the visual editor, or add it to the YAML like this:
```
     - stage:
spec:
sharedPaths:
        - /shared/scan_results
```
2. Generate your issues data in the described below and then save it in the shared folder.
You might want to set up a Run step to generate your scans automatically whenever the pipeline runs. Go to [Ingest Scan Results into an STO Pipeline](../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/ingest-scan-results-into-an-sto-pipeline.md) for an example.
3. Add a **Custom Ingest** step and configure the scanner to ingest the results of the scan. For information about how to configure this step, go to [Custom Ingest settings reference](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-custom-scanning-and-ingestion/custom-ingest-reference.md).

#### JSON data format referenceDirect link to heading(json-data-format-reference)

The following example illustrates the required format for your data. This comprehensive example shows all supported fields:

```
{
  "meta": {
    "key": ["issueName"],
    "subproduct": "MyCustomScanner"
  },
  "issues": [
    {
      "issueType": "SAST",
      "issueName": "Complete Example Issue",
      "issueDescription": "This is a comprehensive example showing every possible field in the RefinedIssue class.",
      "subproduct": "MyCustomScanner",
      "referenceIdentifiers": [
        {
          "type": "cve",
          "id": "2023-12345"
        },
        {
          "type": "cwe",
          "id": "79"
        },
        {
          "type": "ghsa",
          "id": "xxxx-yyyy-zzzz"
        }
      ],
      "cvssVector": "CVSS:3.1/AV:N/AC:L/PR:N/UI:R/S:C/C:L/I:L/A:N",
      "cvssVersion": "CVSS v3.1",
      "cvss": 6.1,
      "baseScore": 6.1,
      "exploitabilityScore": 2.8,
      "impactScore": 2.7,
      "epss": 0.45,
      "confidence": "High",
      "effort": "Medium",
      "originalSeverity": "High",
      "severity": 8.0,
      "remediationSteps": "Fix me fast by applying the latest security patch.",
      "referenceUrls": "https://example.com/advisory,https://nvd.nist.gov/vuln/detail/CVE-2023-12345",
      "fileName": "homepage-jobs.php",
      "lineNumber": 127,
      "endLine": 130,
      "startCol": 8,
      "linesOfCodeImpacted": 4,
      "codeSnippet": "```php\necho $_GET['input'];\n// More vulnerable code here\n```",
      "libraryName": "vulnerable-lib",
      "licenseName": "MIT",
      "currentVersion": "1.2.3",
      "upgradeVersion": "1.2.4",
      "author": "Library Author",
      "fixAvailable": true,
      "imageRegistry": "docker.io/mycompany/webapp",
      "imageTag": "v2.1.0",
      "dockerManifestDigest": "sha256:abcdef1234567890abcdef1234567890abcdef1234567890abcdef1234567890",
      "dockerIndexDigest": "sha256:1234567890abcdef1234567890abcdef1234567890abcdef1234567890abcdef",
      "imageLayerId": "sha256:layer1234567890abcdef",
      "host": "https://api.example.com",
      "ip": "192.0.2.100",
      "port": 8443,
      "path": "/api/v1/users",
      "method": "POST",
      "project": "MyProjectName",
      "_raw": {
        "scannerVersion": "2.5.1",
        "ruleId": "CUSTOM-001",
        "customMetric": 42,
        "tags": ["security", "injection", "web"],
        "anyOtherField": "Scanners can include any additional custom data here"
      }
    }
  ]
}
```
- The `issueType` field can be one of: `SAST`, `DAST`, `SCA`, `IAC`, `SECRET`, `MISCONFIG`, `BUG_SMELLS`, `CODE_SMELLS`, `CODE_COVERAGE`, `EXTERNAL_POLICY`.

The basic schema includes a `“meta”` section, which requires the following:
- `“key”`
The name of the attribute used to deduplicate multiple occurrences of an issue. In the example data file above, `"key"` = `"issueName"`. Thus if the data includes multiple occurrences of an issue with the same `"issueName"`, the pipeline combines these occurrences into one issue. The resulting issue includes a list of all occurrences and the data for each individual occurrence.
The key used for deduplication must be a Harness field. Do not try to deduplicate based on non-Harness fields.
- `“subproduct”`
The scan tool name to apply to the overall issue. The product will be "Custom", so specifying a subproduct like "MyScanner" will display as "Custom - MyScanner" in the Harness UI \(in scanner dropdowns, etc.\).

The full JSON takes the form:

**Required fields**

**Name**

**Format**

**Description**

`issueName`

String

Name of vulnerability, license issue, compliance issue, etc.

`issueDescription`

String \(long\)

Description of vulnerability, license issue, compliance issue, etc. Supports Markdown formatting, which will be rendered in the Harness UI.

`subProduct`

The scan tool name to apply to the individual occurrence of the issue. Displays as "Custom - \[subProduct\]" in the Harness UI.

`severity`

Float

CVSS 3.0 score \(a number from 1.0-10.0\).

**Other supported fields**

`issueType`

Type of issue. Valid values: `SAST`, `DAST`, `SCA`, `IAC`, `SECRET`, `MISCONFIG`, `BUG_SMELLS`, `CODE_SMELLS`, `CODE_COVERAGE`, `EXTERNAL_POLICY`.

`referenceIdentifiers`

Array

An array of vulnerability identifiers, such as `cve`, `cwe`, `ghsa`, etc. Note that the `type` value must be lowercase. Example: `"referenceIdentifiers": [{"type": "cve", "id": "2023-12345"}, {"type": "cwe", "id": "79"}]`

`remediationSteps`

Remediation instructions, often provided by the scan tool.

`referenceUrls`

Comma-separated list of reference URLs for the vulnerability.

`cvss`

The CVSS score value.

`cvssVector`

The full CVSS vector string. Example: `"CVSS:3.1/AV:N/AC:L/PR:N/UI:R/S:C/C:L/I:L/A:N"`

`cvssVersion`

The CVSS version used. Example: `"CVSS v3.1"`

`baseScore`

The CVSS base score.

`exploitabilityScore`

The CVSS exploitability sub-score.

`impactScore`

The CVSS impact sub-score.

`epss`

The Exploit Prediction Scoring System \(EPSS\) score \(0.0-1.0\).

`originalSeverity`

The original severity as reported by the scanner. Example: `High`, `Medium`, `Low`, `Critical`.

`confidence`

Confidence level of the finding. Example: `High`, `Medium`, `Low`.

`effort`

The estimated effort required to remediate. Example: `Low`, `Medium`, `High`.

`fileName`

The file where the issue was found.

`lineNumber`

Integer

The starting line number of the issue.

`endLine`

The ending line number of the issue.

`startCol`

The starting column number of the issue.

`linesOfCodeImpacted`

The number of lines of code affected by the issue.

`codeSnippet`

A code snippet showing the vulnerable code. Supports Markdown code blocks.

`libraryName`

The name of the vulnerable library or dependency.

`currentVersion`

The current version of the vulnerable library.

`upgradeVersion`

The recommended version to upgrade to for remediation.

`fixAvailable`

Boolean

Indicates whether a fix is available for the vulnerability.

`licenseName`

The license of the library. Example: `MIT`, `Apache-2.0`.

`author`

The author or maintainer of the library.

`imageRegistry`

The container image registry and repository. Example: `docker.io/mycompany/webapp`

`imageTag`

The container image tag. Example: `v2.1.0`

`dockerManifestDigest`

The SHA256 digest of the Docker manifest.

`dockerIndexDigest`

The SHA256 digest of the Docker index.

`imageLayerId`

The ID of the image layer where the issue was found.

`imageNamespace`

Logical metadata field for image namespace.

`host`

The target host URL. Example: `https://api.example.com`

`ip`

The target IP address.

`port`

The target port number.

`path`

The URL path where the issue was found. Example: `/api/v1/users`

`method`

The HTTP method used. Example: `GET`, `POST`, `PUT`, `DELETE`.

`url`

The full URL where the issue was found.

`project`

Logical metadata field that can be used for tracking of project\(s\).

`product`

Logical metadata field that can be used for tracking of product\(s\).

`scanSeverity`

The severity as reported by the scan tool.

`scanStatus`

Recommended for measuring scan duration and status.

`tags`

Logical metadata tags for describing asset owners, teams, business units, etc.

`link`

A link to additional information about the issue.

**Custom fields**

You can add custom fields to an issue to include scanner specific data that isn't covered by the standard fields. There are two approaches:

**Option 1: Use the**`_raw`**object**

You can include a `_raw` object in your issue to store any additional custom data. This is the recommended approach for grouping related custom fields:

**Option 2: Use**`_raw`**prefix for individual fields**

Alternatively, you can add the prefix `_raw` to individual field names:

You cannot use any of the **Reserved keywords** for custom field names.

The custom fields will get grouped together at the end of the issue details like this:

![][img-2]

**Reserved keywords for Harness STO JSON schema**

The following keywords are reserved and cannot be used in your JSON file:
- `alertRulesets`
- `customerId`
- `discoveryIssueId`
- `discoveryRunTime`
- `discoveryTimespan`
- `ignore`
- `ignoreRulesets`
- `jobId`
- `policyId`
- `policyName`
- `refinementVersion`
- `remediationRunTime`
- `remediationTimespan`
- `runTime`
- `scenarioId`
- `severityCode`
- `target`
- `targetId`

<!-- BASE64_IMAGES_START -->
[img-1]: data:image/png;base64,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
[img-2]: data:image/png;base64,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
