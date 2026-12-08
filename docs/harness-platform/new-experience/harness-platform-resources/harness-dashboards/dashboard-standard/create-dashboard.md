---
title: "create-dashboard"
path: /harness-platform/new-experience/harness-platform-resources/harness-dashboards/dashboard-standard/create-dashboard.md
depth: 5
in_degree: 4
out_degree: 2
images_b64: 0
---
### OverviewDirect link to heading(overview)

Harness Dashboards let you build custom views to track deployments, costs, builds, and other platform data in one place. You can create dashboards manually or use the [AI chat assistant](../../../../../harness-platform/new-experience/harness-platform-resources/harness-dashboards/dashboard-standard/ai-assisted-dashboard.md) to generate them from a natural language description.

### Navigate to DashboardsDirect link to heading(navigate-to-dashboards)
1. In the left sidebar, click the module selector \(grid icon\) next to the Harness logo.
2. Select **Dashboards**.

The Dashboard page shows two sections:

**1. AI chat window:** An AI chat panel on the left side of the page. You can type a plain-language request such as "Create a dashboard showing deployment failure rates for the last 30 days" and the assistant generates a dashboard for you. The panel also offers quick-action buttons like **List pipelines**, **Ask a support question**, and **Analyze Pipeline Errors** to help you get started quickly. **2. All Dashboards:** A searchable, filterable list of every dashboard in the account, including ones you or your team have created. Use the **Search** bar, **Add filter**, or the sort dropdown \(for example, **Recently Updated**\) to find a specific dashboard.

### All DashboardsDirect link to heading(all-dashboards)

The **All Dashboards** section lists every dashboard available in your account, including dashboards created by you, your team members, and Harness. Each dashboard is displayed as a row in a table.

#### Search and pin dashboardsDirect link to heading(search-and-pin-dashboards)
- **Search:** Use the search bar at the top of the list to find dashboards by name or description. The search is not case-sensitive.
- **Pin:** Select the pin icon next to the search bar to show only your pinned dashboards. Select the icon again to return to the full list. Pinning a dashboard does not affect other users.

#### Filter dashboardsDirect link to heading(filter-dashboards)

Select **\+ Add filter** to narrow the dashboard list. You can filter by:
- **Tags:** Select one or more tags. Only dashboards that match all selected tags are shown.
- **Owner:** Select an owner to show only their dashboards.

After applying a filter, a **Tags** dropdown and **\+ Filter** option appear below the search bar. Select **Reset** to clear all active filters and return to the full list.

#### Sort dashboardsDirect link to heading(sort-dashboards)

Use the sort dropdown on the right side of the search bar to change the order of the list. The following sort options are available:
- **Recently Updated** \(default\)
- **Recently Created**
- **Name \(A-Z\)**
- **Name \(Z-A\)**

#### Dashboard list columnsDirect link to heading(dashboard-list-columns)

Each row in the dashboard list displays the following information:

Column

Description

**Name**

The dashboard name and a short description, if one was provided during creation.

**Tags**

Labels assigned to the dashboard for filtering and organization.

**Owner**

The user who created or manages the dashboard.

**Created**

The date and time when the dashboard was created.

**Updated**

The date and time when the dashboard was last modified.

#### Dashboard actionsDirect link to heading(dashboard-actions)

Each row has a three-dot menu \(**...**\) at the end. Select it to access the following actions:
- **Pin:** Pin the dashboard to the top of your list for quick access. To unpin, open the same menu and select **Unpin**.
- **Update Tags:** Add or remove tags on the dashboard to keep it organized.
- **Clone:** Create a copy of the dashboard. This is useful when you want to reuse an existing layout or set of widgets as a starting point.
- **Delete:** Permanently remove the dashboard. This action cannot be undone.

### Create a dashboardDirect link to heading(create-a-dashboard)

There are two ways to create a dashboard: manually through the UI, or with the AI chat assistant.
1. On the Dashboards landing page, click **\+ Create Dashboard** in the top-right corner.
2. In the **Create New Dashboard** panel:
  - Enter a **Name**.
  - \(Optional\) Add a **Description**.
  - \(Optional\) Add **Tags** to help organize and filter dashboards.
3. Click **Submit**.

Your new dashboard opens in edit mode with a blank canvas. You are ready to add widgets. Go to [Create widgets](../../../../../harness-platform/new-experience/harness-platform-resources/harness-dashboards/dashboard-standard/create-widgets.md) to configure your first widget.

The AI chat assistant is available on the left side of the Dashboards landing page. It provides quick actions and lets you describe dashboards in natural language.
1. On the Dashboards landing page, locate the **AI chat** panel on the left. You will see the prompt "How can I help today?" along with quick-action buttons such as **List pipelines**, **Ask a support question**, and **Analyze Pipeline Errors**.
2. In the text field at the bottom, describe the dashboard you want. For example: "Show me a dashboard with daily deployment counts and failure rates for the last 30 days."
3. The AI generates a complete dashboard with widgets, queries, and layout.
4. Review the result and make adjustments as needed.

For more details on supported query types, visualization options, and best practices, go to [AI-assisted dashboards](../../../../../harness-platform/new-experience/harness-platform-resources/harness-dashboards/dashboard-standard/ai-assisted-dashboard.md).

### Edit a dashboardDirect link to heading(edit-a-dashboard)

To modify a dashboard, click the **Edit** button in the header. This switches the dashboard to edit mode.

In edit mode, you can:
- **Change the title or subtitle:** Click directly on the title or subtitle text at the top of the dashboard. Type a new name and click outside the text area to apply it.
- **Add a new widget:** Click the **New Widget** button. This opens the widget configuration panel. Go to [Create widgets](../../../../../harness-platform/new-experience/harness-platform-resources/harness-dashboards/dashboard-standard/create-widgets.md) to learn how to configure each widget type.
- **Move a widget:** Click and hold a widget, then drag it to a new position on the grid. The widget snaps to the nearest grid position.
- **Resize a widget:** Hover over the bottom-right corner of a widget until you see a resize handle. Click and drag to make the widget larger or smaller.
- **Edit an existing widget:** Click the edit icon \(pencil\) on any widget to open its configuration panel.
- **Clone a widget:** Click the clone option on a widget to create an exact copy with the same query and display settings.
- **Delete a widget:** Click the delete option on a widget to remove it from the dashboard.

#### Save or discard your changesDirect link to heading(save-or-discard-your-changes)
- **Save:** Click the **Save** button to keep all your changes. The dashboard returns to view mode.
- **Cancel:** Click the **Cancel** button to discard all changes. If you have unsaved changes, a confirmation dialog appears.
- **Navigate away:** If you try to leave the page with unsaved changes, a warning dialog appears. You can choose to stay and save, or leave and lose your changes.
Save your work frequently. There is no auto-save feature, so unsaved changes are lost if you navigate away without saving.

### Next stepsDirect link to heading(next-steps)
- [Create widgets](../../../../../harness-platform/new-experience/harness-platform-resources/harness-dashboards/dashboard-standard/create-widgets.md) — Add and configure widgets on your dashboard.
- [AI-assisted dashboards](../../../../../harness-platform/new-experience/harness-platform-resources/harness-dashboards/dashboard-standard/ai-assisted-dashboard.md) — Generate dashboards from natural language descriptions.

| [Previous AI-assisted dashboards](../../../../../harness-platform/new-experience/harness-platform-resources/harness-dashboards/dashboard-standard/ai-assisted-dashboard.md) | [Next Create widgets](../../../../../harness-platform/new-experience/harness-platform-resources/harness-dashboards/dashboard-standard/create-widgets.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.