---
title: "servicenow"
path: /ai-sre/ai-sre-for-administrators/set-up-integration-management/ticketing-itsm/servicenow.md
depth: 4
in_degree: 2
out_degree: 9
images_b64: 0
---
### How AI SRE supports ServiceNowDirect link to heading(how-ai-sre-supports-servicenow)

AI SRE supports ServiceNow through two mechanisms. It ingests change records as a change source and automates incident operations through runbook actions.
- **Change source:** When you save a ServiceNow connector, AI SRE automatically ingests change records so the [Deploy Change Investigator](../../../../ai-sre/ai-sre-for-administrators/set-up-change-management/deploy-change-investigator.md) can correlate ServiceNow changes with incidents.
- **Runbook actions:** Runbooks create, update, resolve, and comment on ServiceNow incidents during a response.

### Set up ServiceNowDirect link to heading(set-up-servicenow)

Use these resources to connect ServiceNow to AI SRE:
- Go to [ServiceNow change source](../../../../ai-sre/ai-sre-for-administrators/set-up-change-management/sources/servicenow.md) to ingest change records automatically.
- Go to [ServiceNow runbook actions](../../../../ai-sre/ai-sre-for-administrators/set-up-runbook-management/integrations/ticketing/servicenow.md) to automate incident creation, updates, resolution, and comments.

### Related integrationsDirect link to heading(related-integrations)

Explore other ticketing and ITSM integrations that work with AI SRE:
- Go to [Jira Integration](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/ticketing-itsm/jira.md) to track Jira deployments and automate ticket actions.
- Go to [Confluence Integration](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/ticketing-itsm/confluence.md) to create and update Confluence pages from runbooks.
- Go to [Integration Management](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/index.md) to review all AI SRE integrations.

### Next stepsDirect link to heading(next-steps)
- Go to the [runbooks documentation](../../../../ai-sre/ai-sre-for-administrators/set-up-runbook-management/runbooks.md) to automate ServiceNow incident actions during response.

| [Previous Jira Service Management](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/ticketing-itsm/jira-service-management.md) | [Next Communication](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/communication.md) |

Last updated 12 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

ServiceNow is an ITSM platform for managing change records, incidents, and IT workflows across an organization.