---
title: "ingestion-file"
path: /security-testing-orchestration/~/changes/5/use-sto/harness-security-scanners/shared/custom-scan/ingestion-file.md
depth: 8
in_degree: 1
out_degree: 1
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This setting applies to Custom Scan steps when the `policy_type` is [`ingestionOnly`](../../../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/ingest-scan-results-into-an-sto-pipeline.md).

**Key**

```
ingestion_file
```
**Value**

The path to your scan results when running an [Ingestion scan](../../../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/ingest-scan-results-into-an-sto-pipeline.md), for example `/shared/scan_results/myscan.latest.sarif`.
- The data file must be in a for the scanner.
- The data file must be accessible to the scan step. It's good practice to save your scan results to a in your stage. In the visual editor, go to the stage where you're running the scan. Then go to **Overview** > **Shared Paths**. You can also add the path to the YAML stage definition like this:
```
   - stage:
spec:
sharedPaths:
      - /shared/scan_results
```
Last updated 1 month ago

Was this helpful?