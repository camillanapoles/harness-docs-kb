---
title: "servicenow-import-set"
path: /harness-platform/new-experience/harness-pipelines/overview/overview-1/ticketing/servicenow-import-set.md
depth: 6
in_degree: 5
out_degree: 5
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to to a stage
- How to
- How to when you run the pipeline
- The complete for `serviceNowImportSet`
* * *

## Before you beginDirect link to heading(before-you-begin)
- **ServiceNow connector**: You need a ServiceNow connector configured in Harness. Go to [Add a ServiceNow connector](../../../../../../harness-platform/new-experience/harness-platform-resources/connectors/ticketing-systems/add-servicenow-connector.md) to create one.
* * *

## Add the stepDirect link to heading(add-the-step)

Perform the following steps to add the ServiceNow Import Set step to a stage:
1. In Pipeline Studio, select **Add \+** in the stage card to open the **Add step** panel.
2. In **Find steps**, enter **ServiceNow**.
3. Select **ServiceNow Import Set**.

The step panel opens. **Template version** is set to **Always use the stable version**.
* * *

## YAMLDirect link to heading(yaml)

The following example shows a ServiceNow Import Set step in a stage. Replace `account.my-servicenow-connector`, `imp_computer`, and the JSON body with your own values.
* * *

## Configure the stepDirect link to heading(configure-the-step)

### Required fieldsDirect link to heading(required-fields)

The following fields are required to configure the step.

Field

Description

**Name**

Display name for the step in the execution view.

**ServiceNow Connector**

The ServiceNow connector that authenticates to your ServiceNow instance. Select the connector first. **Staging Table** stays disabled until you do.

**Staging Table**

The staging table that receives the data, for example, `imp_user`. Select a table from the list that the connector loads, or enter the table name.

**JSON Body**

The JSON that the step posts to the staging table. Use the column names of the staging table as keys, for example, `{"staging_table_column_name":"column_value"}`. Select the expand icon in the field to edit a longer body.

### Optional configurationDirect link to heading(optional-configuration)

The following fields are optional.

YAML key

Default

**Id**

Generated from the name

Unique identifier of the step.

**Log Level**

`info`

Verbosity of step logs. Accepted values: `info`, `warn`, `error`, `debug`, `trace`.

### Advanced settingsDirect link to heading(advanced-settings)

The step supports the same advanced settings as any other step.

Setting

**Timeout duration**

Maximum time the step is allowed to run before Harness terminates it.

**On failure**

What Harness does when the step fails.

**Strategy**

Loop the step using a matrix, for, or while strategy.

**Conditional execution**

Skip the step based on a JEXL condition.

**Policy enforcement**

Evaluate the step against your governance policies.

Go to [Steps overview](../../../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1.md) for details on these settings.
* * *

## Runtime inputsDirect link to heading(runtime-inputs)

You can set any value as a runtime input, including **ServiceNow Connector**, **Staging Table**, and **JSON Body**. When you run the pipeline, the run form lists each runtime input and validates it before the pipeline starts.

Consider the following behavior:
- **All values at runtime**: You can set the connector, the staging table, and the JSON body as runtime inputs, and provide all of them when you run the pipeline.
- **Dependent values**: The list of staging tables depends on the connector. When the connector is a runtime input, Harness loads the staging tables after you provide the connector.
* * *

## View the import resultDirect link to heading(view-the-import-result)

After the pipeline runs, select the **ServiceNow Import Set** step in the execution view, and then select the **Output** tab to review the result of the import.
* * *

## YAML referenceDirect link to heading(yaml-reference)

The following table lists the supported keys for the `serviceNowImportSet` step.

Key

Required

Type

`connector`

Yes

string

Identifier of the ServiceNow connector. Use `account.`, `org.`, or no prefix for the matching scope.

Name of the staging table that receives the data, for example, `imp_computer`.

JSON that the step posts to the staging table.

No

Log verbosity: `info`, `warn`, `error`, `debug`, `trace`. Default: `info`.
* * *

## Next stepsDirect link to heading(next-steps)
- Go to [ServiceNow create step](../../../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1/ticketing/servicenow-create.md) to create a ticket from a pipeline.
- Go to [ServiceNow update step](../../../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1/ticketing/servicenow-update.md) to update a ticket from a pipeline.
- Go to [Add a ServiceNow connector](../../../../../../harness-platform/new-experience/harness-platform-resources/connectors/ticketing-systems/add-servicenow-connector.md) to set up the required connector.
- Go to [Steps overview](../../../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1.md) to review all step types.

| [Previous ServiceNow update step](../../../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1/ticketing/servicenow-update.md) | [Next Step YAML reference](../../../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1/steps.md) |

Last updated 4 days ago

Was this helpful?
```
pipeline:
 id: servicenow_import_set_pipeline
 name: ServiceNow Import Set Pipeline
 description: Imports data into ServiceNow.
 stages:
  - name: my-stage
   id: my_stage
   steps:
    - name: ServiceNow Import Set
     id: servicenow_import_set
     deploy:
      # Template that imports the data
      uses: serviceNowImportSet
      with:
       # Required. ServiceNow connector, with its scope prefix
       connector: account.my-servicenow-connector
       # Required. Staging table that receives the data
       staging_table: imp_computer
       # Required. JSON that the step posts to the staging table
       json_body: '{"staging_table_column_name": "column_value"}'
       # Optional. One of info, warn, error, debug, trace. Default is info
       log_level: info
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The **ServiceNow Import Set** step imports data into ServiceNow from a pipeline. You select a staging table and provide a JSON body. ServiceNow then uses the transform maps of that table to write the data to the target tables.