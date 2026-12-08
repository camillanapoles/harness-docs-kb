---
title: "stop-pipelines-overview"
path: /security-testing-orchestration/~/changes/5/troubleshooting-and-resources/sto-use-cases/stop-builds-based-on-scan-results/stop-pipelines-overview.md
depth: 7
in_degree: 19
out_degree: 5
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Harness STO has the following features that enable you to stop Harness pipelines and CI builds if your scan results match your failure criteria.
- [Fail on Severity](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-exempt-issues/exemption-workflows.md)
Every STO scan step has a `fail_on_severity` setting that fails the step if a scan detects issues with the specified severity or higher. You can also create exemptions \("Ignore rules"\) for specific issues to override this behavior.
- [Governance policies](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/enforce-sto-policies-for-governance/create-opa-policies.md)
You can use Harness Policy as Code to write and enforce policies against your security tests, and to block your pipelines if a security test has any issues that violate those policies. STO includes a set of predefined templates for blocking pipelines based on issue severity, reference ID, CVE age, title, and number of occurrences.
- Git triggers
You can set up Git triggers for your STO pipeline that block external builds if the pipeline fails. This functionality supports workflows such as:
 - Trigger an STO pipeline that detects vulnerabilities and blocks merging when a pull request targets a protected branch and/or updates specific files in the repo.
 - Include a keyword in a review comment to trigger a new scan if a previous pipeline execution failed.
 - Set branch protection rules that block pull requests if the STO pipeline fails.
The following topics provide hands-on examples:
 - [GitHub triggers to block pull requests](../../../../../../../security-testing-orchestration/~/changes/5/troubleshooting-and-resources/sto-use-cases/stop-builds-based-on-scan-results/github-triggers.md)
 - [GitLab triggers to block merge requests](../../../../../../../security-testing-orchestration/~/changes/5/troubleshooting-and-resources/sto-use-cases/stop-builds-based-on-scan-results/gitlab-triggers.md)

| [Previous Block builds and pull/merge requests](../../../../../../../security-testing-orchestration/~/changes/5/troubleshooting-and-resources/sto-use-cases/stop-builds-based-on-scan-results.md) | [Next GitHub triggers to block pull requests](../../../../../../../security-testing-orchestration/~/changes/5/troubleshooting-and-resources/sto-use-cases/stop-builds-based-on-scan-results/github-triggers.md) |

Last updated 1 month ago

Was this helpful?