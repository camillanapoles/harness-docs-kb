---
title: "servicenow-create"
path: /harness-platform/new-experience/harness-pipelines/overview/overview-1/ticketing/servicenow-create.md
depth: 6
in_degree: 5
out_degree: 6
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to to a stage
- How to
- How to and why the
- How to
- How to when you run the pipeline
- The complete for `serviceNowCreate`
* * *

## Before you beginDirect link to heading(before-you-begin)
- **ServiceNow connector**: You need a ServiceNow connector configured in Harness. Go to [Add a ServiceNow connector](../../../../../../harness-platform/new-experience/harness-platform-resources/connectors/ticketing-systems/add-servicenow-connector.md) to create one.
* * *

## Add the stepDirect link to heading(add-the-step)

Perform the following steps to add the ServiceNow Create Ticket step to a stage:
1. In Pipeline Studio, select **Add \+** in the stage card to open the **Add step** panel.
2. In **Find steps**, enter **ServiceNow**.
3. Select **ServiceNow Create Ticket**.

The step panel opens. **Template version** is set to **Always use the stable version**.
* * *

## YAMLDirect link to heading(yaml)

The following example shows a ServiceNow Create Ticket step that sets the ticket fields. It uses the **Fields** option of **Create Ticket**. Replace `account.my-servicenow-connector`, the ticket type, and the field values with your own.

Each entry under `fields` maps a ServiceNow field name to its value, for example, `assigned_to: jsmith`. The fields that you can set depend on the ticket type.

To create the ticket from a form template instead, set `create_ticket_options` to `Form Template` and set `form_template` to the template name:
* * *

## Configure the stepDirect link to heading(configure-the-step)

### Required fieldsDirect link to heading(required-fields)

The following fields are required to configure the step.

Field

Description

**Name**

Display name for the step in the execution view.

**ServiceNow Connector**

The ServiceNow connector that authenticates to your ServiceNow instance. Select the connector first. **Ticket Type** stays disabled until you do.

**Ticket Type**

The ServiceNow ticket type, which is the ServiceNow table, for example, `change_request`, `incident`, or a custom table such as `sn_ai_governance_assessment_request`.

### Optional configurationDirect link to heading(optional-configuration)

The following fields are optional.

YAML key

Default

**Id**

Generated from the name

Unique identifier of the step.

**Create Ticket**

`create_ticket_options`

**Fields**

How to create the ticket. Select **Fields**, **Form Template**, or **Standard Template**. Go to for the template options.

**Configure fields**

None

ServiceNow fields to set on the new ticket. Go to for details.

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

## Configure fieldsDirect link to heading(configure-fields)

With **Create Ticket** set to **Fields**, select **Configure fields** to choose the ServiceNow fields to set on the ticket. The button shows how many fields you configured, for example, **Configure fields \(0\)** when none are set.

### Fields depend on the ticket typeDirect link to heading(fields-depend-on-the-ticket-type)

The **Ticket Type** value decides which fields **Configure fields** lists. Each ServiceNow table has its own fields, so a different ticket type lists different fields. Select the ticket type before you configure the fields.

For example, with the ticket type `sn_ai_governance_assessment_request`, you can set fields such as `assigned_to` and `asset`. Another ticket type lists a different set of fields.

You can set the value of each field in one of two ways:

Value type

Behavior

**Fixed value**

Harness uses the same value on every run.

**Runtime input**

Harness asks for the value when you run the pipeline.

Specify each field by its ServiceNow field name, not its label.
* * *

## Create a ticket from a templateDirect link to heading(create-a-ticket-from-a-template)

Set **Create Ticket** to a template option to fill the ticket from a template that already exists in ServiceNow.

Option

**Form Template**

Creates the ticket from a ServiceNow form template. Enter the name of the form template.

**Standard Template**

Creates the ticket from a ServiceNow standard template.
* * *

## Runtime inputsDirect link to heading(runtime-inputs)

You can set any value as a runtime input, including **Ticket Type** and the fields that Harness loads from ServiceNow. When you run the pipeline, the run form lists each runtime input and validates it before the pipeline starts.

Consider the following behavior:
- **Dynamic inputs**: Values that load their options from ServiceNow, such as the ticket type and the field options, can be runtime inputs. Harness loads the options when you run the pipeline.
- **Ticket type resets the fields**: When you change **Ticket Type** to a runtime input, Harness clears the field values that you configured. The fields depend on the ticket type, so Harness cannot keep values for a type that is not yet known.
- **Dependent fields**: Fields whose options depend on another field can be runtime inputs. Harness loads the options after you provide the value that they depend on.
* * *

## View the created ticketDirect link to heading(view-the-created-ticket)

After the pipeline runs, select the **ServiceNow Create Ticket** step in the execution view, and then select the **Output** tab to review the new ticket.
* * *

## YAML referenceDirect link to heading(yaml-reference)

The following table lists the supported keys for the `serviceNowCreate` step.

Key

Required

Type

`connector`

Yes

string

Identifier of the ServiceNow connector. Use `account.`, `org.`, or no prefix for the matching scope.

ServiceNow ticket type, which is the ServiceNow table, for example, `change_request`.

No

list

ServiceNow fields to set. Each entry maps a ServiceNow field name to its value, for example, `- assigned_to: jsmith`.

How to create the ticket. Set to `Form Template` to create the ticket from a form template.

Name of the form template. Use with `create_ticket_options: Form Template`.

Log verbosity: `info`, `warn`, `error`, `debug`, `trace`. Default: `info`.
* * *

## Next stepsDirect link to heading(next-steps)
- Go to [ServiceNow update step](../../../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1/ticketing/servicenow-update.md) to update a ticket from a pipeline.
- Go to [ServiceNow import set step](../../../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1/ticketing/servicenow-import-set.md) to import data through a staging table.
- Go to [ServiceNow approval step](../../../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1/approvals/service-now-approval.md) to gate a pipeline on a ServiceNow ticket.
- Go to [Add a ServiceNow connector](../../../../../../harness-platform/new-experience/harness-platform-resources/connectors/ticketing-systems/add-servicenow-connector.md) to set up the required connector.
- Go to [Steps overview](../../../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1.md) to review all step types.

| [Previous Jira update step](../../../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1/ticketing/jira-update.md) | [Next ServiceNow update step](../../../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1/ticketing/servicenow-update.md) |

Last updated 4 days ago

Was this helpful?
```
pipeline:
 id: servicenow_create_pipeline
 name: ServiceNow Create Pipeline
 description: Creates a ServiceNow ticket.
 stages:
  - name: my-stage
   id: my_stage
   steps:
    - name: ServiceNow Create Ticket
     id: servicenow_create_ticket
     deploy:
      # Template that creates the ticket
      uses: serviceNowCreate
      with:
       # Required. ServiceNow connector, with its scope prefix
       connector: account.my-servicenow-connector
       # Required. ServiceNow ticket type, which is the ServiceNow table
       ticket_type: sn_ai_governance_assessment_request
       # Optional. ServiceNow fields to set on the new ticket
       fields:
        - assigned_to: jsmith
        - asset: my-asset
       # Optional. One of info, warn, error, debug, trace. Default is info
       log_level: info
```
```
with:
 connector: account.my-servicenow-connector
 ticket_type: sn_ai_governance_assessment_request
 create_ticket_options: Form Template
 form_template: my-form-template
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The **ServiceNow Create Ticket** step creates a ticket in ServiceNow from a pipeline. You select the ServiceNow connector and the ticket type, and then set the ticket fields or use a template. Each run of the step creates a new ticket.