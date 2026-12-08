---
title: "sei-jenkins-use-cases"
path: /engineering-insights-classic/use-software-engineering-insights/setup-sei/configure-integrations/jenkins/sei-jenkins-use-cases.md
depth: 5
in_degree: 3
out_degree: 3
images_b64: 0
---
### Key widgetsDirect link to heading(key-widgets)

#### Measure deployment frequency and change failure rateDirect link to heading(measure-deployment-frequency-and-change-failure-rate)

For teams working on DevOps, DORA metrics like Deployment Frequency and Change Failure Rate are important. If your team uses Jenkins as the CI/CD tool, the following widgets can help you identify delays in delivery and monitor the effectiveness of your recovery from issues.
The SEI Jenkins integration does not support lead time tracking out of the box. To capture this metric, use the Custom CI/CD API to send artifact details into SEI. Go to [DORA CI/CD Correlation](../../../../../engineering-insights-classic/use-software-engineering-insights/analytics-and-reporting/efficiency/dora-metrics/dora-ci-cd-correlation.md) to configure the correlation.

#### Job and pipeline run frequencyDirect link to heading(job-and-pipeline-run-frequency)

Use these widgets to track the frequency of job and pipeline executions and observe success or failure trends over time. Tracking CI/CD job counts can help identify periods of high activity, recurring failures, and any anomalies in job runs.
#### Job/pipeline durationDirect link to heading(jobpipeline-duration)

Analyzing job duration can help to optimize build times and streamline CI/CD workflows. Duration widgets provide insights into the time taken for jobs to run, allowing teams to pinpoint jobs that could benefit from optimization.
| [Previous Config as Code settings](../../../../../engineering-insights-classic/use-software-engineering-insights/setup-sei/configure-integrations/jenkins/sei-jenkins-job-reporter-plugin.md) | [Next Jenkins Plugin](../../../../../engineering-insights-classic/use-software-engineering-insights/setup-sei/configure-integrations/jenkins/index.md) |

Last updated 6 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This page provides use cases for some of the most popular widgets available with the Jenkins integration, which help teams measure metrics such as job frequency, success rate, duration, and lead time, supporting continuous improvement in delivery workflows.