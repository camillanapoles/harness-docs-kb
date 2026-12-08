---
title: "platform"
path: /harness-platform/new-experience/harness-cli/cli/harness-cli-commands/platform.md
depth: 5
in_degree: 10
out_degree: 4
images_b64: 0
---
## What you will learn in this topicDirect link to heading(what-you-will-learn-in-this-topic)

By the end of this page, you will know how to:
- List and inspect organizations, projects, and the account itself.
- View users, user groups, roles, and role assignments across scopes.
- Create, update, and delete connectors and secrets.
- Manage delegates and delegate tokens.
- Work with multi-level resources using the `--level` flag.
- Create, update, and enforce OPA governance policies and policy sets.
- Query the account-wide audit trail for historical actions.

## Before you beginDirect link to heading(before-you-begin)
- **Harness CLI installed and authenticated:** Go to [Install and upgrade](../../../../../harness-platform/new-experience/harness-cli/cli/overview.md) and [Authenticate](../../../../../harness-platform/new-experience/harness-cli/cli/authenticate-the-harness-cli.md) for setup steps.
- **Scope configured:** Ensure your profile has a default org and project set, or pass `--org` and `--project` on each command. Go to for details.

### AccountDirect link to heading(account)

Your Harness account is the top-level container that holds all organizations, projects, and resources. Use `get account` to view account details such as the account name, ID, and license information.

### OrganizationsDirect link to heading(organizations)

Organizations group related projects under a shared administrative and governance boundary. They sit directly below the account level and provide a way to separate teams, business units, or product lines. Each organization has its own set of RBAC, connectors, and secrets that its child projects can inherit.

Create a new organization:

Update an organization \(the CLI fetches the current state, applies your changes, and saves the result\):

Delete an organization:

### ProjectsDirect link to heading(projects)

Projects are the primary unit of work in Harness. They live inside an organization and contain your pipelines, services, environments, connectors, and other module-specific resources. Most day-to-day operations happen at the project level.

Create a project:

Update a project:

Delete a project:

Projects support multi-level listing to view all projects across the account or narrow down to a specific org:

### Users and user groupsDirect link to heading(users-and-user-groups)

Users are the individual identities that interact with your Harness account. User groups bundle users together for role assignments and notification preferences.

Both are multi-level resources, meaning they can exist at account, org, or project scope.

### Roles, role assignments, and resource groupsDirect link to heading(roles-role-assignments-and-resource-groups)

Roles define a set of permissions \(what actions are allowed\). Role assignments bind a role to a user or user group at a specific scope. Resource groups define which resources a role can act on. Together, these three resources form the Harness RBAC model.

List all available permissions in the system:

### Service accountsDirect link to heading(service-accounts)

Service accounts are non-human identities used for API access and automation. They hold their own API keys and role bindings, independent of individual users.

Use service accounts for CI runners, scripts, and integrations that need long-lived credentials.

### ConnectorsDirect link to heading(connectors)

Connectors are integrations that connect Harness to external services such as cloud providers, source code repositories, container registries, and secret managers.

They are multi-level resources, meaning you can create them at account, organization, or project scope for different inheritance patterns.

Create a connector:

Update a connector:

Test connector connectivity \(verifies that Harness can reach the external service through a delegate\):

Delete a connector:

### SecretsDirect link to heading(secrets)

Secrets store sensitive values such as API tokens, passwords, certificates, and SSH keys. They are multi-level resources, so you can define them at account scope \(shared across everything\), organization scope \(shared within an organization\), or project scope \(limited to one project\).

Secrets are referenced by connectors, pipelines, and other resources that need credentials at runtime.

Create a secret:

Update a secret:

Delete a secret:

### DelegatesDirect link to heading(delegates)

Delegates are lightweight agents that run in your infrastructure \(Kubernetes cluster, VM, or Docker host\) and execute tasks on behalf of Harness. They handle operations like deploying services, running pipelines, verifying connectivity, and pulling artifacts.

Delegate tokens authenticate a delegate instance with your Harness account.

Manage delegate tokens:

### SettingsDirect link to heading(settings)

Account and project settings control platform-wide behaviors such as session timeout, default connectors, and feature toggles. Use the CLI to view current settings values. The `--category` flag is required when listing settings.

Available categories: `CD`, `CI`, `CE`, `CV`, `CF`, `STO`, `CORE`, `PMS`, `TEMPLATESERVICE`, `GOVERNANCE`, `CHAOS`, `SCIM`, `GIT_EXPERIENCE`, `CONNECTORS`, `NOTIFICATIONS`, `AR`.

### Entity usageDirect link to heading(entity-usage)

Entity usage shows you where a specific resource is referenced across your account. Use it to check dependencies before deleting a connector, secret, or other shared resource. Pass the entity as `<type>/<identifier>`.

### Governance policiesDirect link to heading(governance-policies)

Governance enforces organizational standards through OPA \(Open Policy Agent\) policies. A policy is a Rego rule that evaluates against Harness resources such as pipelines, connectors, or secrets at runtime. Use policies to codify your team's guardrails so they are automatically enforced rather than manually reviewed.

List policies:

Get policy details:

Create a policy:

Update a policy:

Delete a policy:

### Policy setsDirect link to heading(policy-sets)

A policy set groups one or more policies and binds them to a trigger event \(such as "on pipeline save" or "on pipeline run"\). Use policy sets to control when and where your governance rules evaluate, and whether violations block the action or only warn.

List policy sets:

Get policy set details:

Create a policy set:

Update a policy set:

Delete a policy set:

### Policy evaluationsDirect link to heading(policy-evaluations)

A policy evaluation is the recorded result of policies running against a resource. Every time a policy set fires, Harness stores the evaluation outcome. View evaluations to debug why a resource was blocked, confirm compliance, or investigate policy failures.

### Audit eventsDirect link to heading(audit-events)

The audit trail records every action taken on any Harness resource across your entire account: creates, updates, deletes, logins, and pipeline executions. Use audit events for compliance investigations, security analysis, and debugging who changed what and when.

#### List audit eventsDirect link to heading(list-audit-events)

View recent audit events across your account or filter by time range, user, or resource type.

#### Get audit event detailsDirect link to heading(get-audit-event-details)

Retrieve the full details of a specific audit event, including the before and after state of the resource that was modified.

### TroubleshootingDirect link to heading(troubleshooting)
- **A multi-level command returns no results:** Pass the matching `--level`, `--org`, and `--project` flags together, since a multi-level resource only resolves at the scope you specify.
- `list setting`**fails with a missing category error:** The `--category` flag is required when listing settings, since settings are grouped by module.
- **A connector or secret cannot be deleted:** Check `entity_usage` for the resource first, since other pipelines, connectors, or secrets may still reference it.

### Related conceptsDirect link to heading(related-concepts)
- [Continuous Delivery](../../../../../harness-platform/new-experience/harness-cli/cli/harness-cli-commands/continuous-delivery.md): Manage pipelines and executions.
- [Supported resources and actions](../../../../../harness-platform/new-experience/harness-cli/cli/supported-resources-and-actions.md): Review the full capability matrix.

| [Previous Harness CLI Commands](../../../../../harness-platform/new-experience/harness-cli/cli/harness-cli-commands.md) | [Next Continuous Delivery](../../../../../harness-platform/new-experience/harness-cli/cli/harness-cli-commands/continuous-delivery.md) |

Last updated 7 days ago

Was this helpful?
```bash
harness get account
harness get account --format json
```
```bash
harness list organization
harness list organization --format json --all
harness get organization <org_id>
harness get organization <org_id> --format json
```
```bash
harness create organization \

 --set identifier=<org_id> \

 --set name="<org_name>"
```
```bash
harness update organization <org_id> --set description="<description>"
harness update organization <org_id> --set tags.<key>=<value>
harness update organization <org_id> --del tags.<key>
```
```
harness delete organization <org_id>
```
```bash
harness list project --org <org_id>
harness list project --org <org_id> --format json --all
harness get project <project_id> --org <org_id>
```
```bash
harness create project \

 --org <org_id> \

 --set identifier=<project_id> \

 --set name="<project_name>"
```
```bash
harness update project <project_id> --org <org_id> --set tags.<key>=<value>
```
```bash
harness delete project <project_id> --org <org_id>
```
```bash
harness list project --level account
harness list project --level org --org <org_id>
```
```bash
harness list user --level account
harness list user --level org --org <org_id>
harness list user --level project --org <org_id> --project <project_id>

harness get user <user_email> --level account

harness list user_group --level account
harness get user_group <group_id> --level org --org <org_id>
```
```bash
harness list role --level account
harness list role --level org --org <org_id>
harness get role <role_id> --level account

harness list role_assignment --level project --org <org_id> --project <project_id>
harness get role_assignment <assignment_id> --level project --org <org_id> --project <project_id>

harness list resource_group --level account
harness get resource_group <group_id> --level org --org <org_id>
```
```
harness list permission
harness get permission <permission_id>
```
```bash
harness list service_account --level account
harness list service_account --level project --org <org_id> --project <project_id>
harness get service_account <service_account_id> --level project --org <org_id> --project <project_id>
```
```bash
harness list connector --level account
harness list connector --level project --org <org_id> --project <project_id>
harness list connector --level project --org <org_id> --project <project_id> --search "<search_term>"

harness get connector <connector_id> --level project --org <org_id> --project <project_id>
harness get connector <connector_id> --level project --org <org_id> --project <project_id> --format json
```
```bash
harness create connector \

 --set identifier=<connector_id> \

 --set name="<connector_name>" \

 --set type=<connector_type> \

 --set spec.dockerRegistryUrl="<registry_url>" \

 --set spec.auth.type=<auth_type>
```
```bash
harness update connector <connector_id> \

 --set description="<description>"
```
```bash
harness execute connector:test <connector_id> \

 --level project --org <org_id> --project <project_id>
```
```bash
harness delete connector <connector_id> --level project --org <org_id> --project <project_id>
```
```bash
harness list secret --level account
harness list secret --level project --org <org_id> --project <project_id>
harness list secret --level project --org <org_id> --project <project_id> --search "<search_term>"

harness get secret <secret_id> --level project --org <org_id> --project <project_id>
```
```bash
harness create secret \

 --set identifier=<secret_id> \

 --set name="<secret_name>" \

 --set type=<secret_type> \

 --set spec.value="<secret_value>" \

 --set spec.valueType=Inline
```
```
harness update secret <secret_id> \

```
harness delete secret <secret_id> --level project --org <org_id> --project <project_id>
```
```bash
harness list delegate --level account
harness list delegate --level project --org <org_id> --project <project_id>
harness get delegate <delegate_id> --level account --format json
```
```bash
harness list delegate_token
harness create delegate_token --set name=<token_name>
harness delete delegate_token <token_name>
```
```bash
harness list setting --level account --category <category>
harness list setting --level project --org <org_id> --project <project_id> --category <category>
harness get setting <setting_id> --level project --org <org_id> --project <project_id>
```
```bash
harness list entity_usage <entity_type>/<entity_id> --level account
harness list entity_usage <entity_type>/<entity_id> --level project --org <org_id> --project <project_id>
```
```bash
harness list policy
harness list policy --all --format json
```
```bash
harness get policy <policy_id>
harness get policy <policy_id> --format json
```
```bash
harness create policy \

--set identifier=<policy_id> \

--set name="<policy_name>" \

--set rego="<rego_code>"
```
```bash
harness update policy <policy_id> \

--set rego="<updated_rego_code>"
```
```
harness delete policy <policy_id>
```
```bash
harness list policy_set
harness list policy_set --format json
```
```bash
harness get policy_set <policy_set_id>
harness get policy_set <policy_set_id> --format json
```
```bash
harness create policy_set \

--set identifier=<policy_set_id> \

--set name="<policy_set_name>" \

--set action=<trigger_action> \

--set type=<resource_type>
```
```bash
harness update policy_set <policy_set_id> --set enabled=true
```
```
harness delete policy_set <policy_set_id>
```
```bash
harness list policy_evaluation
harness list policy_evaluation --format json --limit 20
```
```bash
harness list audit_event
harness list audit_event --all --format json
harness list audit_event --limit 50
```
```bash
harness get audit_event <event_id>
harness get audit_event <event_id> --format json
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Use the Harness CLI to manage the Harness Platform module, including organizations, projects, users, roles, connectors, secrets, delegates, OPA governance policies, and audit events.

The Platform module manages the foundational resources in your Harness account, including the organization-project hierarchy, RBAC, connectors, secrets, delegates, governance policies, and audit data. Most other Harness modules depend on these resources being configured correctly.