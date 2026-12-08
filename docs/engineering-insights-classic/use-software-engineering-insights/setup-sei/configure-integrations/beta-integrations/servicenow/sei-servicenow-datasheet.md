---
title: "sei-servicenow-datasheet"
path: /engineering-insights-classic/use-software-engineering-insights/setup-sei/configure-integrations/beta-integrations/servicenow/sei-servicenow-datasheet.md
depth: 6
in_degree: 0
out_degree: 2
images_b64: 0
---
#### ServiceNow change requestsDirect link to heading(servicenow-change-requests)

Metadata
- SysId
- Number
- Short Description
- Priority
- Urgency
- State
- SysCreatedOn
- SysUpdatedOn
- ClosedAt
- ParentId
- AssignedTo
- CreatedBy
- ClosedBy
- Scope
- Impact
- Type
- StartDate
- EndDate
- CloseCode
- BusinessService
- BusinessServiceDepartment
- RequestedByDepartment

#### ServiceNow incidentsDirect link to heading(servicenow-incidents)
- SysId
- Number
- Short Description
- Priority
- Urgency
- State
- Severity
- SysCreatedOn
- SysUpdatedOn
- ResolvedAt
- ParentId
- AssignedTo
- CreatedBy
- ResolvedBy
- Escalation
- Impact
- SlaDue
- Category
- CloseCode
- BusinessService
- BusinessServiceDepartment

#### ServiceNow custom fieldsDirect link to heading(servicenow-custom-fields)

The system ingests all the custom fields as created by the user from the ServiceNow platform.

| [Previous Connect with ServiceNow](../../../../../../engineering-insights-classic/use-software-engineering-insights/setup-sei/configure-integrations/beta-integrations/servicenow/sei-servicenow.md) | [Next ServiceNow](../../../../../../engineering-insights-classic/use-software-engineering-insights/setup-sei/configure-integrations/beta-integrations/servicenow/index.md) |

Last updated 6 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

SEI uses Rest APIs to connect to the ServiceNow platform. Using these API calls SEI, which ingests metadata for ServiceNow Change Requests, Incidents, and Custom Fields. This metadata is used to generate engineering metrics and insights.