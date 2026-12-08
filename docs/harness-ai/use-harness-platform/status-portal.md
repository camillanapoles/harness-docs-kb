---
title: "status-portal"
path: /harness-ai/use-harness-platform/status-portal.md
depth: 2
in_degree: 2
out_degree: 4
images_b64: 0
---
### What you will learn in this topicDirect link to heading(what-you-will-learn-in-this-topic)

By the end of this topic, you will be able to:
- .
- .
- .
- .
- .
* * *

### Before you beginDirect link to heading(before-you-begin)

Before you access your personalized status portal, ensure you have the following:
- **Harness account access:** An active Harness account with at least one module enabled. Go to [Get started with Harness Platform](../../harness-ai/new-to-harness-platform/get-started.md) to set up your account.
- **Module licenses:** At least one Harness module license, such as [CI](../../continuous-integration/index.md), [CD](../../continuous-delivery/index.md), or [CCM](../../cloud-cost-management/index.md). The status portal automatically detects enabled modules.
* * *

### Access the status portalDirect link to heading(access-the-status-portal)

The status portal opens and displays the current operational status of your enabled modules. To access the status portal:
1. Hover over your profile icon at the bottom of the navigation bar.

Click to view full size image
2. Select **Status Portal**.
* * *

### Status portal layoutDirect link to heading(status-portal-layout)

The status portal consists of four main sections accessible via tabs: **Overview**, **Products**, **Incidents**, and **Maintenance**.

#### Overview tabDirect link to heading(overview-tab)

The **Overview** tab provides a high-level summary of your system health.

**Status indicator**: The portal header displays the current operational state:
- **Operational**: All enabled modules are functioning normally.
- **Major Outage**: Critical services are down.

Hover over any day in the uptime bar to view incident details for that date. Only incidents that exceed a specific duration threshold appear in the uptime visualization.



Click to view full size image

**Uptime bar**: A 90-day uptime visualization displays service availability. Green sections indicate operational days, while colored markers show incidents. The uptime percentage is calculated based only on your enabled modules.

**Product Enabled**: The portal displays the count of enabled modules and shows tiles for the top five modules. Platform and Custom Dashboards modules are always included by default because they are present in all Harness accounts.

**Active Incidents**: If any incidents are currently affecting your services, they appear in this section with the incident title, affected module, status, and reported time.

**Show historical uptime**: Displays daily availability for each service across the selected period, indicating whether the service was fully operational, experienced minor degradation, or was affected by a major incident.


* * *

### View module-specific informationDirect link to heading(view-module-specific-information)

The **Products** tab organizes operational data by module.


1. Select the **Products** tab.
2. Select a time filter from the dropdown menu. The default time filter is **30 days**. Select **Select custom range** to customize your filter.

Click to view full size image
3. Review the list of enabled modules. Each module tile displays the following:
  - **Module name**: The Harness module \(for example, Continuous Integration, Continuous Delivery\).
  - **Subcomponents**: Specific services within the module \(for example, Self-Hosted Runners, Mac Cloud Builds, Windows Cloud Builds, Linux Cloud Builds for CI\).
  - **Known Issues**: The number of known issues or incidents that occurred in the selected time period.
  - **Operational status**: Current health state of the module.
4. Select any module tile to expand details.
5. Select an issue title to view the incident timeline.

Module tiles in the **Overview** tab are clickable and navigate to the corresponding module in the **Products** tab when selected.
* * *

### Review incident historyDirect link to heading(review-incident-history)

The **Incidents** tab provides detailed timelines for all service disruptions. If no incidents occurred in the selected time frame, the portal displays **All systems are operational.**.

Each incident displays the affected module names below the title. If multiple modules are impacted, they appear as a comma-separated list.


1. Select the **Incidents** tab.
2. Apply time filters from the dropdown menu to narrow the view. The default time filter is **30 days**. Use **Select custom range** to customize your filter. You can filter incidents based on their chronological order, status, severity, and order of reporting.
3. Select any incident to expand the timeline. The timeline shows all stages the incident passed through:
  - **Investigating:** The issue is being diagnosed.
  - **Identified:** The root cause is known.
  - **Monitoring:** A fix is deployed and being observed.
  - **Resolved:** The issue is confirmed fixed.
  - **Postmortem:** A detailed analysis is available.
4. Follow the link under the **Postmortem** status for the incident to view the full incident report.
* * *

### Track maintenance windowsDirect link to heading(track-maintenance-windows)

The **Maintenance** tab shows scheduled and completed maintenance activities.


1. Select the **Maintenance** tab. Apply time filters to narrow the view. You can filter maintenance windows by chronological order and by whether they were completed or scheduled first or last.
2. Review the **Planned Maintenance notification** and **Scheduled Maintenance** items for upcoming maintenance windows. This table includes the following:
  - **Title:** Description of the planned work.
  - **Affected modules:** Which services will be impacted.
  - **Created date:** When the maintenance was scheduled.
  - **Scheduled date:** When the maintenance is planned to begin.



If there are no scheduled maintenance windows, only the Completed Maintenance table appears. If no maintenance has occurred recently, the tab displays **No maintenance activity at this time.**.
* * *

### Respond to active incidentsDirect link to heading(respond-to-active-incidents)

When an incident occurs, the status portal automatically alerts you. A notification appears at the bottom right corner of the Harness UI when an incident is active.


1. Click **View Incident** to navigate directly to the status portal.
2. In the **Incidents** tab, select the incident title to view the complete timeline and updates. This includes the following:
  - **Incident title:** What is affected.
  - **Status:** Current investigation stage.
  - **Reported:** When the incident began.
  - **Affected modules:** Which services are impacted.
3. Apply time filters to narrow the view.

The status header changes color and displays the severity level \(Major Outage\) when incidents are active.
* * *

### TroubleshootingDirect link to heading(troubleshooting)

The enabled module count shows 2 more modules than I have licensed

Platform and Custom Dashboards are always included in the enabled module count because they are present in all Harness accounts by default, even though they do not appear in your license manager. Add 2 to your licensed module count to determine the total displayed count.

An incident does not appear in the uptime bar visualization

Only incidents that exceed a specific duration threshold appear in the uptime bar. Short incidents that were quickly resolved may not display in the visualization but will still appear in the Incidents tab.

The status portal shows incidents for modules I do not have enabled

Verify that the incident actually affects one of your enabled modules. Some incidents may impact shared infrastructure components like Platform, which is enabled for all accounts. Check the incident details to see all affected modules.
* * *

### Related articlesDirect link to heading(related-articles)
- [Severity overrides](../../harness-ai/use-harness-platform/status-portal/severity-overrides.md): Request a severity correction when the published severity does not match your account's actual experience.
- [Manage Subscriptions](../../harness-ai/subscriptions-and-licenses/subscriptions.md): Review and update the module licenses that determine which services appear in your status portal.
- [Manage account information](../../harness-ai/subscriptions-and-licenses/view-account-info-and-subscribe-to-alerts.md): View account details and subscribe to alerts for status and billing updates.

| [Previous Policy as Code FAQs](../../harness-ai/use-harness-platform/governance/policy-as-code/policy-as-code-faqs.md) | [Next Severity overrides](../../harness-ai/use-harness-platform/status-portal/severity-overrides.md) |

Last updated 5 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The Harness custom status portal displays real-time operational status, incidents, and maintenance windows for the modules enabled in your account. Unlike generic status pages that show all services, your custom status portal filters information to show only what matters to your organization.

The status portal uses optimized data fetching to provide near real-time updates while minimizing load times.