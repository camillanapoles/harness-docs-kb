---
title: "setting-a-github-status-check-on-pr-from-a-pipeline-status"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/setting-a-github-status-check-on-pr-from-a-pipeline-status.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

A common situation Administrators can hit is creating a pull request on Github with some Terraform changes that are run through pipelines. Administrators want to verify the Terraform changes cleanly and “plan” before applying them. An example is when someone has a typo, and the plan fails. Spinnaker has a solution for this.

The following blog shows how to add the status check to help notify the person making changes and help self-diagnose and prevent issues: [Enable GitHub Commit Status Echo Notifications](https://docs.armory.io/plugins/github-integration/commit-status-notifications/)

| [Previous Set Execution History Lookback](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/set-execution-history-lookback.md) | [Next Setting an SQL Cleanup Job for Clouddriver](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/setting-an-sql-cleanup-job-for-clouddriver.md) |

Last updated 1 month ago

Was this helpful?