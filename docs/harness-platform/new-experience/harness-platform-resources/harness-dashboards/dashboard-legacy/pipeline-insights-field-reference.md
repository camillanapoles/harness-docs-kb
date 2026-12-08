---
title: "pipeline-insights-field-reference"
path: /harness-platform/new-experience/harness-platform-resources/harness-dashboards/dashboard-legacy/pipeline-insights-field-reference.md
depth: 5
in_degree: 3
out_degree: 3
images_b64: 0
---
### OverviewDirect link to heading(overview)

The Step Executions explore has been deprecated. Please use Step Executions v2 instead.

Dashboards using the old Step Executions explore will continue to function; however, we strongly recommend switching to Step Executions v2, which displays all executed steps rather than only six selected steps.

Pipeline Insights provides three main data explores:
- **Pipeline Executions**: High-level pipeline run data
- **Stage Executions**: Individual stage performance within pipelines
- **Step Executions v2**: Granular step-level execution details

Each explore contains **Dimensions** \(attributes for grouping and filtering\) and **Measures** \(calculated metrics for analysis\).

### Pipeline ExecutionsDirect link to heading(pipeline-executions)

Track overall pipeline performance, success rates, and execution patterns.

#### DimensionsDirect link to heading(dimensions)

Field

Description

**Duration**

Total time taken for the pipeline execution

**End Time**

When the pipeline finished \(available as date, month, quarter, time, year, week\)

**Error Message**

Error details for failed pipeline runs

**Execution ID**

Unique identifier for each pipeline execution

**Name**

Pipeline name

**Pipeline ID**

Unique identifier for the pipeline definition

**Pipeline URL**

Direct link to the pipeline in Harness UI

**Start Time**

When the pipeline run began \(available as date, month, quarter, time, year, week\)

**Status**

Execution outcome \(Success, Failed, etc.\)

#### MeasuresDirect link to heading(measures)

Statistical analysis of execution times \(Average, 10th, 25th, 75th, 80th, 90th, 95th percentiles\)

**Execution Count**

Total number of pipeline executions in the selected time period

**Failure Rate**

Percentage of executions that failed \(includes Failed, Aborted, Rejected, Error, Expired, Discontinuing statuses\)

**Last Execution Time**

Most recent execution timestamp for the pipeline

**Success Rate**

Percentage of executions that completed successfully
* * *

### Stage ExecutionsDirect link to heading(stage-executions)

Analyze individual stage performance within your pipelines.

#### DimensionsDirect link to heading(dimensions-1)

Time taken for the stage execution

When the stage completed \(available as date, month, quarter, time, year, week\)

Unique identifier for the stage execution

**Is Evaluated**

Whether conditional evaluation was performed \(Yes/No\)

**Is Input Configured**

Whether the stage had configured input parameters \(Yes/No\)

**Is Rollback**

Whether this is a rollback stage \(Yes/No\)

Stage display name

Parent pipeline identifier

**Pipeline Status**

Status of the parent pipeline after this stage

**Stage ID**

Unique identifier for the stage definition

When the stage began execution \(available as date, month, quarter, time, year, week\)

Stage execution outcome \(Succeeded, Failed, etc.\)

**Type**

Stage category \(Approval, Deployment, Custom, etc.\)

**When Condition**

Conditional logic that determined if the stage should run

#### MeasuresDirect link to heading(measures-1)

Statistical analysis of stage execution times \(Average, 10th, 25th, 75th, 80th, 90th, 95th percentiles\)

Total number of stage executions

Percentage of stage executions that failed \(includes Failed, Aborted, Rejected, Error, Expired, Discontinuing statuses\)

Most recent stage execution timestamp

**Stage Count**

Number of stages across all pipeline runs in the selected scope

Percentage of stage executions that completed successfully

**Total Pipeline Runs**

Total pipeline executions in the selected scope \(useful for context and normalization\)
* * *

### Step ExecutionsDirect link to heading(step-executions)

Examine detailed step-level execution data for granular analysis.

#### DimensionsDirect link to heading(dimensions-2)

Time taken for the individual step execution

When the step completed \(available as date, month, quarter, time, year, week\)

Unique identifier for the step execution

Step display name

Parent pipeline identifier \(for tracing back to pipeline level\)

**Stage Execution ID**

Parent stage execution identifier

When the step began execution \(available as date, month, quarter, time, year, week\)

Step execution outcome \(Success, Failed, Skipped, etc.\)

**Step ID**

Unique identifier for the step definition

Step category \(script, plugin, approval, etc.\)

#### MeasuresDirect link to heading(measures-2)

Statistical analysis of step execution times \(Average, 10th, 25th, 75th, 80th, 90th, 95th percentiles\)

Total number of step executions in the selected scope

Percentage of step executions that failed \(includes Failed, Aborted, Rejected, Error, Expired, Discontinuing statuses\)

Most recent step execution timestamp

**Step Count**

Total number of steps across all pipelines \(useful for aggregate analysis\)

Percentage of step executions that completed successfully
* * *

### Account Context FieldsDirect link to heading(account-context-fields)

These fields provide organizational context and are available across all explores.

**Account ID**

Your Harness account identifier

**Organization ID**

Organization identifier within your account

**Project ID**

Project identifier for scoping data
* * *

### Usage TipsDirect link to heading(usage-tips)
- **Time-based Analysis**: Use Start Time and End Time dimensions with different granularities \(date, week, month, quarter, year\) for trend analysis
- **Performance Monitoring**: Combine Duration measures with percentile breakdowns to identify performance outliers
- **Success Tracking**: Use Success Rate and Failure Rate measures to monitor pipeline reliability
- **Hierarchical Analysis**: Link Pipeline ID → Stage Execution ID → Step Execution ID to drill down from high-level trends to specific issues
- **Filtering**: Use Status dimensions to focus on specific execution outcomes
- **Comparative Analysis**: Use Execution Count measures to understand volume patterns across different time periods

### Related ResourcesDirect link to heading(related-resources)
- [Harness Pipeline Documentation](../../../../../docs/platform/pipelines/index.md)
- [Dashboard Creation Guide](../../../../../harness-platform/new-experience/in-harness-new-experience/dashboards.md)
- [CCM Analytics Example](../../../../../docs/cloud-cost-management/use-ccm-cost-reporting/use-ccm-dashboards/ccm-explore/index.md)

| [Previous Use Dashboard Intelligence by AI](../../../../../harness-platform/new-experience/harness-platform-resources/harness-dashboards/dashboard-legacy/use-dashboard-intelligence-by-ai.md) | [Next Download dashboard data](../../../../../harness-platform/new-experience/harness-platform-resources/harness-dashboards/dashboard-legacy/download-dashboard-data.md) |

Last updated 5 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Pipeline Insights offers a comprehensive set of data fields that organizations can use to construct sophisticated dashboards, generate detailed reports, and perform advanced analytics on their CI/CD pipeline metrics.