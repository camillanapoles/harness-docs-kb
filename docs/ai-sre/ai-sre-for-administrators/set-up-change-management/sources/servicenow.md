---
title: "servicenow"
path: /ai-sre/ai-sre-for-administrators/set-up-change-management/sources/servicenow.md
depth: 4
in_degree: 2
out_degree: 5
images_b64: 0
---
### Before you beginDirect link to heading(before-you-begin)
- **A ServiceNow connector:** A Harness ServiceNow connector configured in your organization, typically the one used for pipeline approvals. Go to [Connect to ServiceNow](../../../../harness-platform/use-harness-platform/connectors/ticketing-systems/connect-to-service-now.md) to create one.
- **Read access:** The connector must have read access to the `change_request` table in ServiceNow.
* * *

### How ServiceNow change ingestion worksDirect link to heading(how-servicenow-change-ingestion-works)

Ingestion is provisioned automatically when a ServiceNow connector is saved. You do not configure a webhook, and you do not create an ingestion job by hand.
- **Trigger:** Saving a ServiceNow connector provisions the ingestion automatically.
- **Mechanism:** AI SRE polls the ServiceNow Table API for change records. This is a scheduled poll, not a webhook.
- **Frequency:** The poll runs every 5 minutes.
- **Backfill:** On first activation, the job retrieves change records from the previous 90 days, then syncs incrementally using `sys_updated_on` checkpointing.
- **Authentication:** Basic authentication through the ServiceNow connector.

**DOCUMENT THE CONNECTOR, NOT A BUTTON**

Ingestion provisions when the connector is saved. Do not rely on a manual "New ServiceNow Ingestion" action to enable it.
* * *

### Fields capturedDirect link to heading(fields-captured)

Each change record is ingested with the following fields:

Field

Notes

`number`

Change record number

`state`

Current state

`cmdb_ci`

Configuration item

`business_service`

Affected business service

`risk`

Risk rating

`impact`

Impact rating

`type`

Change type

`start_date` / `end_date`

Planned change window

`assignment_group`

Owning group

`implementation_plan`

First-class field

`backout_plan`

Captured in a catch-all custom fields structure, not as a filterable field

`test_plan`
* * *

### Verify change ingestionDirect link to heading(verify-change-ingestion)

Confirm ServiceNow change records reach AI SRE and surface during incidents:
1. Confirm a ServiceNow connector exists and is saved in your organization.
2. Open an incident and review the RCA Change Agent theories panel.
3. Confirm ServiceNow change records appear alongside deployments and pull requests as candidate root causes.

Go to [RCA Change Agent](../../../../ai-sre/ai-sre-for-incident-responders/use-ai-agents/rca-change-agent.md) to understand how ServiceNow changes surface during incidents.
* * *

### TroubleshootingDirect link to heading(troubleshooting)

ServiceNow change records not appearing in the RCA Change Agent

Confirm a ServiceNow connector is saved in your organization and that the connector has read access to the change\_request table. Ingestion provisions automatically when the connector is saved, and the poll runs every 5 minutes.

ServiceNow backout plan or test plan fields are not filterable

This is expected. The backout\_plan and test\_plan fields are captured in a catch-all custom fields structure rather than as first-class, filterable fields. The implementation\_plan field is captured as a first-class field.
* * *

### Next stepsDirect link to heading(next-steps)
- Go to [RCA Change Agent](../../../../ai-sre/ai-sre-for-incident-responders/use-ai-agents/rca-change-agent.md) to understand how ServiceNow changes are correlated with incidents.
- Go to [Deploy Change Investigator](../../../../ai-sre/ai-sre-for-administrators/set-up-change-management/deploy-change-investigator.md) to set up build, deploy, and pull request correlation.

| [Previous Jira](../../../../ai-sre/ai-sre-for-administrators/set-up-change-management/sources/jira.md) | [Next Terraform](../../../../ai-sre/ai-sre-for-administrators/set-up-change-management/sources/terraform.md) |

Last updated 12 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

ServiceNow change records are ingested automatically as a change source. Once a Harness ServiceNow connector exists, the [RCA Change Agent](../../../../ai-sre/ai-sre-for-incident-responders/use-ai-agents/rca-change-agent.md) correlates change records with active incidents. No separate ingestion setup is required.