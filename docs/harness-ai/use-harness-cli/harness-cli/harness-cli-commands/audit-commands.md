---
title: "audit-commands"
path: /harness-ai/use-harness-cli/harness-cli/harness-cli-commands/audit-commands.md
depth: 4
in_degree: 4
out_degree: 6
images_b64: 0
---
## What you will learn in this topicDirect link to heading(what-you-will-learn-in-this-topic)

By the end of this page, you will know how to:
- List audit events and understand the default time window.
- Filter events by date range, resource type, action, and principal.
- Retrieve a single event with the YAML diff of the change.
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Harness CLI installed and authenticated:** Go to [Install and upgrade](../../../../harness-ai/use-harness-cli/harness-cli/install-and-upgrade.md) to install the CLI, and [Authenticate](../../../../harness-ai/use-harness-cli/harness-cli/authenticate.md) to set up credentials.
- **Audit view permissions:** Reading the audit trail requires view access on the audit trail at the scope you query. Go to [Audit trail](../../../../harness-ai/use-harness-platform/governance/audit-trail/audit-trail.md) to learn about the permission model.
* * *

### Audit eventsDirect link to heading(audit-events)

An audit event is one recorded change to one resource. Every create, update, and delete in Harness produces an event, and the audit trail is read-only: you can query events but never modify them.

#### List audit eventsDirect link to heading(list-audit-events)

By default the command returns events from the last seven days.

#### Filter audit eventsDirect link to heading(filter-audit-events)

Narrow the trail with these flags:
- `--from`**:** Start of the time window.
- `--to`**:** End of the time window.
- `--resource-type`**:** Restricts results to one resource type.
- `--action`**:** Restricts results to one action, such as a create or a delete.
- `--principal`**:** Restricts results to changes made by one user or service account.

#### Get an audit eventDirect link to heading(get-an-audit-event)

Retrieve a single event. The response includes the YAML diff of the change, so you can see the before and after state of the resource.
* * *

### Related articlesDirect link to heading(related-articles)
- [Governance](../../../../harness-ai/use-harness-cli/harness-cli/harness-cli-commands/governance-commands.md): Manage the OPA policies that gate the changes the audit trail records.
- [Audit trail](../../../../harness-ai/use-harness-platform/governance/audit-trail/audit-trail.md): Understand the full audit model and streaming options.
- [Platform](../../../../harness-ai/use-harness-cli/harness-cli/harness-cli-commands/platform-commands.md): Manage account resources, connectors, and secrets.

| [Previous Governance](../../../../harness-ai/use-harness-cli/harness-cli/harness-cli-commands/governance-commands.md) | [Next Worker Agents](../../../../harness-ai/use-harness-cli/harness-cli/harness-cli-commands/worker-agent-commands.md) |

Last updated 1 month ago

Was this helpful?
```bash
harness list audit_event
harness list audit_event --all --format json
harness list audit_event --limit 50
```
```bash
harness list audit_event --from <start_date> --to <end_date>
harness list audit_event --resource-type <resource_type>
harness list audit_event --action <action>
harness list audit_event --principal <email|uid|id>
harness list audit_event --resource-type <resource_type> --action <action> --from <start_date>
```
```html
harness get audit_event <audit_event_id>
harness get audit_event <audit_event_id> --format json
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The Harness audit trail records every create, update, and delete across every Harness module. The CLI gives you read-only access to that trail, so you can answer who changed what and when from your terminal or from a script, and inspect the exact YAML diff of a change.

This page covers all Audit resources and actions available in the CLI.