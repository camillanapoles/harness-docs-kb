---
title: "xmatters"
path: /ai-sre/ai-sre-for-administrators/set-up-runbook-management/integrations/incident-management/xmatters.md
depth: 5
in_degree: 3
out_degree: 5
images_b64: 0
---
### Use casesDirect link to heading(use-cases)

Use the xMatters integration to:
- Import on-call schedules from xMatters
- Synchronize on-call groups as escalation policies
- Maintain schedule consistency between xMatters and AI SRE
- Migrate from xMatters to AI SRE on-call management
* * *

### PrerequisitesDirect link to heading(prerequisites)
- xMatters account with administrator access
- xMatters API user credentials or API key with read permissions
- xMatters instance URL \(for example, `https://yourcompany.xmatters.com`\)
* * *

### Configure the xMatters integrationDirect link to heading(configure-the-xmatters-integration)

Set up the connector with these steps:
1. Go to **Project Settings**, then **Third-Party Integrations for AI SRE**.

Third-Party Integrations for AI SRE
2. Select the connector you want to use or create a new one.
3. Provide your xMatters credentials:
  - **Instance URL:** Your xMatters instance URL
  - **Username:** API user username
  - **Password:** API user password or API key
4. Test the connection.
5. Save the integration.

**ALTERNATIVE: ON-CALL SYNC APPROACH**

You can also configure xMatters directly in the **On-Call** section for schedule synchronization. Go to the **On-Call** section, select the **Sync from 3rd Party** tab, select **xMatters**, and follow the sync wizard to import schedules and on-call groups. This approach is specifically designed for bulk importing on-call data. Both approaches use the same connector but the On-Call sync provides a guided workflow for importing schedules, escalation policies, teams, and users.
* * *

### Available actionsDirect link to heading(available-actions)

xMatters provides two native runbook actions:
- **Create xMatters Event:** Create an event in xMatters from a runbook.
- **Close xMatters Event:** Close an event in xMatters from a runbook.

These actions require a feature flag. Contact Harness Support to enable them. There is no acknowledge action. After the on-call sync has run, the paging actions in a runbook resolve the current responder from the synced schedule.
* * *

### On-call synchronizationDirect link to heading(on-call-synchronization)

xMatters synchronization imports the following entities:

#### SchedulesDirect link to heading(schedules)

Import rotation schedules with shifts and time zones:
- Daily, weekly, and custom rotation patterns
- Shift assignments and handoff times
- Time zone configurations
- Schedule overrides

#### On-call groupsDirect link to heading(on-call-groups)

xMatters on-call groups are mapped to AI SRE escalation policies:
- Group members become escalation levels
- Rotation patterns are preserved
- Notification preferences are imported when available

#### Teams and usersDirect link to heading(teams-and-users)

Import team structure and user information:
- User groups mapped to Harness User Groups
- Contact information \(email, SMS, phone\)
- Team membership and assignments
* * *

### Use xMatters in AI SREDirect link to heading(use-xmatters-in-ai-sre)

After synchronizing schedules from xMatters:
1. **Route alerts** to imported escalation policies.
2. **Manage incidents** using AI SRE incident management.
3. **Use runbook actions** to create and close xMatters events, and use other integrations \(Slack, Jira, PagerDuty, OpsGenie\) for the rest of your automation.
4. **Re-sync periodically** to keep schedules up to date.
* * *

### Synchronization workflowDirect link to heading(synchronization-workflow)

Complete the on-call sync in these steps:
1. **Connect Source:** Configure xMatters API credentials.
2. **Select Entities:** Choose which services/groups to sync.
3. **Invite Users:** Select users to invite to Harness.
4. **Configure Rules:** Set sync strategy and conflict resolution.
5. **Start Sync:** Monitor import progress.
6. **Verify Import:** Review schedules and escalation policies.
* * *

### Post-sync configurationDirect link to heading(post-sync-configuration)

After completing the initial sync:
1. **Verify user mapping:** Make sure users are correctly mapped by email.
2. **Review schedules:** Check rotation patterns and time zones.
3. **Test escalation policies:** Verify escalation rules work as expected.
4. **Update service ownership:** Assign teams to services in the Service Directory.
5. **Configure route alerts:** Route alerts to imported escalation policies.
* * *

### Handle time zonesDirect link to heading(handle-time-zones)

xMatters schedules may use different time zone formats:
- AI SRE automatically converts xMatters time zones to IANA format
- Review imported schedules to verify conversions
- Manually adjust time zones if needed
* * *

### Hybrid approach for runbook actionsDirect link to heading(hybrid-approach-for-runbook-actions)

To use additional runbook actions, such as acknowledging alerts, while keeping xMatters schedules:
1. **Sync schedules from xMatters** to maintain on-call rotations.
2. **Configure PagerDuty or OpsGenie** for runbook actions.
3. **Route alerts to xMatters-imported policies** in AI SRE.
4. **Use PagerDuty/OpsGenie actions** in runbooks for incident management.

This approach keeps xMatters as the schedule source while enabling automation with other platforms.
* * *

### Integration comparisonDirect link to heading(integration-comparison)

Feature

xMatters

PagerDuty

OpsGenie

On-call sync

Yes

Create incidents

No

Add notes

Acknowledge alerts

Update status

Trigger escalations

xMatters provides the **Create xMatters Event** and **Close xMatters Event** actions, which are not part of the rows in this table.
* * *

### Security best practicesDirect link to heading(security-best-practices)

Follow these practices to secure the xMatters integration:
- Use dedicated API users with read-only permissions
- Rotate API credentials regularly
- Restrict API user access to necessary resources
- Audit sync activity regularly
- Test sync in non-production before production
* * *

### Next stepsDirect link to heading(next-steps)
- [xMatters On-Call Integration](../../../../../ai-sre/ai-sre-for-administrators/set-up-on-call-management/integrations/xmatters.md): Review detailed sync configuration.
- [PagerDuty Integration](../../../../../ai-sre/ai-sre-for-administrators/set-up-runbook-management/integrations/incident-management/pagerduty.md): Use PagerDuty for runbook action alternatives.
- [OpsGenie Integration](../../../../../ai-sre/ai-sre-for-administrators/set-up-runbook-management/integrations/incident-management/opsgenie.md): Use OpsGenie for runbook action alternatives.
- [Configure Runbook Actions](../../../../../ai-sre/ai-sre-for-administrators/set-up-runbook-management/create-runbook.md): Add automation to your incidents.

| [Previous PagerDuty](../../../../../ai-sre/ai-sre-for-administrators/set-up-runbook-management/integrations/incident-management/pagerduty.md) | [Next Ticketing and Documentation](../../../../../ai-sre/ai-sre-for-administrators/set-up-runbook-management/integrations/ticketing.md) |

Last updated 7 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Integrate xMatters with AI SRE to synchronize on-call schedules and escalation policies, and to create and close xMatters events from runbooks.

**ON-CALL SYNC AND EVENT ACTIONS**

The xMatters integration syncs on-call schedules and groups into AI SRE, and provides two native runbook actions: **Create xMatters Event** and **Close xMatters Event**. There is no acknowledge action. The two event actions require a feature flag. Contact Harness Support to enable them. Use other integrations for the rest of your incident response automation.