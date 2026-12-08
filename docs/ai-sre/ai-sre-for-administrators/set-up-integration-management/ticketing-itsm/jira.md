---
title: "jira"
path: /ai-sre/ai-sre-for-administrators/set-up-integration-management/ticketing-itsm/jira.md
depth: 4
in_degree: 3
out_degree: 7
images_b64: 0
---
### How AI SRE supports JiraDirect link to heading(how-ai-sre-supports-jira)

AI SRE supports Jira through two mechanisms. It tracks Jira deployments as a change source and automates ticket operations through runbook actions.
- **Change source:** Jira sends deployment activity to AI SRE through webhooks, so the [Deploy Change Investigator](../../../../ai-sre/ai-sre-for-administrators/set-up-change-management/deploy-change-investigator.md) can correlate Jira deployments with incidents.
- **Runbook actions:** Runbooks create, update, transition, and comment on Jira tickets during a response.

### Set up JiraDirect link to heading(set-up-jira)

Use these resources to connect Jira to AI SRE:
- Go to [Jira change source](../../../../ai-sre/ai-sre-for-administrators/set-up-change-management/sources/jira.md) to track Jira deployments through webhooks.
- Go to [Jira runbook actions](../../../../ai-sre/ai-sre-for-administrators/set-up-runbook-management/integrations/ticketing/jira.md) to automate ticket creation, updates, transitions, and comments.

### Related integrationsDirect link to heading(related-integrations)

Explore other ticketing and ITSM integrations that work with AI SRE:
- Go to [Jira Service Management Integration](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/ticketing-itsm/jira-service-management.md) to create Jira Service Management alerts from runbooks.
- Go to [Confluence Integration](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/ticketing-itsm/confluence.md) to create and update Confluence pages from runbooks.
- Go to [Integration Management](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/index.md) to review all AI SRE integrations.

### Next stepsDirect link to heading(next-steps)
- Go to the [runbooks documentation](../../../../ai-sre/ai-sre-for-administrators/set-up-runbook-management/runbooks.md) to automate Jira ticket actions during incident response.

| [Previous Confluence](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/ticketing-itsm/confluence.md) | [Next Jira Service Management](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/ticketing-itsm/jira-service-management.md) |

Last updated 12 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Jira is Atlassian's issue and project tracking tool for planning work, managing tickets, and tracking deployments.