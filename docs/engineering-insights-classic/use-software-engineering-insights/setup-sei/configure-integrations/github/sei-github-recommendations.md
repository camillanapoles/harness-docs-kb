---
title: "sei-github-recommendations"
path: /engineering-insights-classic/use-software-engineering-insights/setup-sei/configure-integrations/github/sei-github-recommendations.md
depth: 5
in_degree: 7
out_degree: 6
images_b64: 0
---
### Key widgetsDirect link to heading(key-widgets)

#### Measure Trellis ScoresDirect link to heading(measure-trellis-scores)

[Trellis Scores](../../../../../engineering-insights-classic/use-software-engineering-insights/analytics-and-reporting/productivity/trellis-scores/sei-trellis-scores-overview.md) are a proprietary productivity metric developed by SEI to provide a holistic view of team and individual performance in software development. These scores are derived from a combination of key performance factors, including , , , , , and .

Using GitHub data, the Trellis widgets help measure essential metrics across these factors, such as Rework, Coding Days, Lines of Code, Cycle Time, and more. Follow the resources below to set up a Trellis profile and use the Trellis widgets for viewing insights into your engineering team’s performance.
- [Create Trellis profile](../../../../../engineering-insights-classic/use-software-engineering-insights/setup-sei/sei-profiles/trellis-profile.md)
#### Measure DORADirect link to heading(measure-dora)

For teams working on DevOps, DORA metrics like Lead Time for Changes and Mean Time to Restore \(MTTR\) are important. If your team uses GitHub as the SCM, the widgets below can help identify delays in delivery or recovery from issues.
#### Developer contributionsDirect link to heading(developer-contributions)

Monitor individual contributions to understand how often developers are committing code and contributing to the codebase. These metrics can highlight engagement, focus areas, and workload distribution among team members. The following widgets are commonly used:
#### Pull request activityDirect link to heading(pull-request-activity)

Use SCM PR widgets to analyze the flow of PRs through your repositories, assess PR lead time, and understand team collaboration during reviews. These widgets help identify bottlenecks, improve efficiency, and ensure code quality through better collaboration.
#### Code rework and qualityDirect link to heading(code-rework-and-quality)

Understanding rework is essential to improving code quality and maintaining high standards in development. The tracks rework volumes over time, helping teams identify which areas of code are more prone to revisions and need improvement.

The GitHub integration in Harness SEI supports numerous other SCM widgets. For more recommendations or to explore additional SCM reports, contact [Harness Support](../../../../../engineering-insights-classic/troubleshooting-and-resources/sei-support.md) for guidance.

| [Previous Connect with GitHub Enterprise Server](../../../../../engineering-insights-classic/use-software-engineering-insights/setup-sei/configure-integrations/github/sei-github-enterprise-server.md) | [Next Metadata](../../../../../engineering-insights-classic/use-software-engineering-insights/setup-sei/configure-integrations/github/sei-github-datasheet.md) |

Last updated 6 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

**GITHUB COMMIT INGESTION UPDATE \(RESOLVED\)**

A GitHub Events API change temporarily impacted ingestion of non-PR commits in Harness SEI.

The issue has been resolved, and missing commits have been backfilled for all healthy, non-satellite integrations. Some integrations may require token updates before backfill can complete.

Go to [GitHub Commit Ingestion Update](../../../../../engineering-insights-classic/use-software-engineering-insights/setup-sei/configure-integrations/github/commit-ingestion.md) for more details.

For engineering leaders, the SEI GitHub integration is essential for analyzing activity in your GitHub repositories, providing insights into contributions, collaboration, and process efficiency. The SCM widgets in SEI can be used with the GitHub integration to enable leaders to monitor developer productivity, track rework, and identify trends in pull requests \(PRs\) and code reviews.

This page includes use cases for some of the most popular widgets used to measure developer metrics with the GitHub integration.