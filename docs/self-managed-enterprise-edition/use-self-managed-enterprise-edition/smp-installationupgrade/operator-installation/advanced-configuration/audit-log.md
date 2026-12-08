---
title: "audit-log"
path: /self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/advanced-configuration/audit-log.md
depth: 5
in_degree: 3
out_degree: 2
images_b64: 0
---
## Accessing the audit logDirect link to heading(accessing-the-audit-log)

Navigate to **Operator UI > Audit Log**.

The audit log supports filtering by:
- **Category** — auth, helm, k8s, upgrade, workflow and tasks, admin, support bundle, addons
- **Time range**
- **User**

Use the CSV download button to export entries.
* * *

## Visibility by roleDirect link to heading(visibility-by-role)

Role

Access

**Owner**

All users' entries, with filter by user

**Operator**

Own actions only

**Viewer**
* * *

## Audited operationsDirect link to heading(audited-operations)

Category

Actions

**Auth**

Login, logout, failed logins

**Helm**

Install, uninstall, upgrade, rollback, values save

**Kubernetes**

Apply, delete, scale, rollout restart, cordon/uncordon, drain

**Workflow**

Apply, cancel, restart, parameter changes

**Upgrade**

Operator upgrade, prepare, apply

**Admin**

User creation, role changes, deletion

**Support Bundle**

Generate, create, delete

**Addons**

Upload, delete

Read-only operations \(GET requests\) are not recorded.
* * *

## Configure retention periodDirect link to heading(configure-retention-period)

The default retention period is 30 days. Configure it via Helm values:

Cleanup runs every 24 hours and purges entries older than the configured threshold.

| [Previous RBAC and Authentication](../../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/advanced-configuration/rbac.md) | [Next CLI Reference](../../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/cli-reference.md) |

Last updated 6 days ago

Was this helpful?
```
auditRetentionDays: 20
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The Harness SMP Operator records significant platform operations in a local audit log, capturing the timestamp, user, action category, HTTP status, and operation description for each event.

**Supported from:** Platform Installer `1.0.12`