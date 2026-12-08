---
title: "srm-roles-and-permissions"
path: /service-reliability-management/troubleshooting-and-resources/srm-roles-and-permissions.md
depth: 2
in_degree: 2
out_degree: 7
images_b64: 0
---
## SRM specific permissionsDirect link to heading(srm-specific-permissions)

You can assign the following SRM specific permissions to roles in Harness:
- View SLO
- Create/edit SLO
- Delete SLO
- View monitored services
- Create/edit monitored services
- Delete monitored services
- Toggle monitored services
- View downtime
- Create/edit downtime
- Delete downtime

## Harness Platform roles and SRM permissionsDirect link to heading(harness-platform-roles-and-srm-permissions)

The following default Harness Platform roles come with specific SRM permissions:

### Account Admin roleDirect link to heading(account-admin-role)

The **Account Admin** role includes the following SRM specific permissions:

### Account Viewer roleDirect link to heading(account-viewer-role)

The **Account Viewer** role includes the following SRM specific permissions:
- View SLO
- View monitored services
- View downtime

### Org Admin roleDirect link to heading(org-admin-role)

The **Org Admin** role includes the following SRM specific permissions:

### Org Viewer roleDirect link to heading(org-viewer-role)

The **Org Viewer** role includes the following SRM specific permissions:

### Project Admin roleDirect link to heading(project-admin-role)

The **Project Admin** role includes the following SRM specific permissions:

### Project Viewer roleDirect link to heading(project-viewer-role)

The **Project Viewer** role includes the following SRM specific permissions:

## See alsoDirect link to heading(see-also)

The following topics can help you understand how to implement access control in Harness:
- [Manage users](../../harness-platform/use-harness-platform/platform-access-control/add-users.md)
- [Manage user groups](../../harness-platform/use-harness-platform/platform-access-control/add-user-groups.md)
- [Manage resource groups](../../harness-platform/use-harness-platform/platform-access-control/manage-resource-groups.md)
- [Manage roles](../../harness-platform/use-harness-platform/platform-access-control/add-manage-roles.md)

| [Previous Manage dashboards](../../service-reliability-management/use-srm/srm-dashboards/srm-manage-dashboard.md) | [Next FAQs](../../service-reliability-management/troubleshooting-and-resources/service-reliability-management-faqs.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Harness employs Role-Based Access Control \(RBAC\) to manage user and group access to Harness resources based on their roles. RBAC enhances security and operational efficiency.

The Harness Platform has a three-level hierarchical structure. The three levels, or scopes, are Account, Organization \(Org\), and Project. An Account contains Organizations and Projects. An Organization contains Projects.

To learn more about access control in Harness, go to [RBAC in Harness](../../harness-platform/use-harness-platform/platform-access-control.md).

This section describes the permissions available for Service Reliability Management \(SRM\).