---
title: "sei-azure-devops-recommendations"
path: /engineering-insights-classic/use-software-engineering-insights/setup-sei/configure-integrations/azure-devops/sei-azure-devops-recommendations.md
depth: 5
in_degree: 1
out_degree: 9
images_b64: 0
---
### Key widgetsDirect link to heading(key-widgets)

#### Measure Trellis ScoresDirect link to heading(measure-trellis-scores)

[Trellis Scores](../../../../../engineering-insights-classic/use-software-engineering-insights/analytics-and-reporting/productivity/trellis-scores/sei-trellis-scores-overview.md) are a proprietary productivity metric developed by SEI to provide a holistic view of team and individual performance in software development. These scores are derived from a combination of key performance factors, including , , , , , and .

Using Azure Repos data, the Trellis widgets help measure essential metrics across these factors, such as Rework, Coding Days, Lines of Code, Cycle Time, and more. Follow the resources below to set up a Trellis profile and use the Trellis widgets for viewing insights into your engineering team’s performance.
- [Create Trellis profile](../../../../../engineering-insights-classic/use-software-engineering-insights/setup-sei/sei-profiles/trellis-profile.md)
#### Measure DORADirect link to heading(measure-dora)

For teams working on DevOps, DORA metrics like Lead Time for Changes and Mean Time to Restore \(MTTR\) are important. If your team uses Azure Repos as the SCM or Azure Boards as the issue management the widgets below can help identify delays in delivery or recovery from issues.
#### Business alignmentDirect link to heading(business-alignment)

A measure of how effectively engineering efforts contribute to strategic business outcomes, such as customer satisfaction, adoption, and operational efficiency. Use the Azure Boards integration to set up a Business Alignment profile within SEI, and use the Business Alignment widget to track key alignment metrics.
- [Create Business Alignment profile](../../../../../engineering-insights-classic/use-software-engineering-insights/setup-sei/sei-profiles/business-alignment-profile.md)
- [Configure the Business Alignment widget](../../../../../engineering-insights-classic/use-software-engineering-insights/analytics-and-reporting/sei-business-alignment.md)

#### Sprint activity trackingDirect link to heading(sprint-activity-tracking)

Use these widgets to measure crucial sprint metrics, like Velocity and Predictability, providing insight into how consistently teams deliver within a sprint.
#### Track hygieneDirect link to heading(track-hygiene)

Hygiene refers to how well the team manages and tracks ongoing work, which supports effective planning. Good hygiene practices reflect a team’s discipline in tracking issues, addressing backlogs, and planning future work. Use these widgets to pinpoint areas that need attention, identify process bottlenecks, and ensure work management practices align with the team’s goals.
- [Hygiene report](../../../../../engineering-insights-classic/use-software-engineering-insights/analytics-and-reporting/hygiene-metrics.md)
- [Issues report](../../../../../engineering-insights-classic/use-software-engineering-insights/analytics-and-reporting/efficiency/issues-reports.md)
- [Issues Backlog Trend report](../../../../../engineering-insights-classic/use-software-engineering-insights/analytics-and-reporting/efficiency/issues-reports.md)
- [Issue Resolution Time report](../../../../../engineering-insights-classic/use-software-engineering-insights/analytics-and-reporting/efficiency/issues-reports.md)

#### Developer contributionsDirect link to heading(developer-contributions)

Monitor individual contributions to understand how often developers are committing code and contributing to the codebase. These metrics can highlight engagement, focus areas, and workload distribution among team members. The following widgets are commonly used:
#### Pull request activityDirect link to heading(pull-request-activity)

Use SCM PR widgets to analyze the flow of PRs through your repositories, assess PR lead time, and understand team collaboration during reviews. These widgets help identify bottlenecks, improve efficiency, and ensure code quality through better collaboration.
#### Code rework and qualityDirect link to heading(code-rework-and-quality)

Understanding rework is essential to improving code quality and maintaining high standards in development. The tracks rework volumes over time, helping teams identify which areas of code are more prone to revisions and need improvement.

The Azure DevOps integration in Harness SEI supports numerous other widgets. For more recommendations or to explore additional reports, contact [Harness Support](../../../../../engineering-insights-classic/troubleshooting-and-resources/sei-support.md) for guidance.

| [Previous Boards Metadata](../../../../../engineering-insights-classic/use-software-engineering-insights/setup-sei/configure-integrations/azure-devops/sei-azure-boards-datasheet.md) | [Next Pipelines Metadata](../../../../../engineering-insights-classic/use-software-engineering-insights/setup-sei/configure-integrations/azure-devops/sei-azure-pipelines-datasheet.md) |

Last updated 6 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This page includes use cases for some of the most popular widgets used to measure developer metrics with the Azure DevOps integration.