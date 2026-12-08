---
title: "account-license-limits"
path: /harness-ai/use-harness-platform/account-license-limits.md
depth: 2
in_degree: 4
out_degree: 13
images_b64: 0
---
### Resource group constraintsDirect link to heading(resource-group-constraints)

Resource groups have additional constraints that apply regardless of license type. These are hard limits that cannot be increased, as they impact overall platform stability.

Constraint

Limit

Notes

Resource identifiers per resource type in a ResourceGroup

1,300

Maximum number of identifiers allowed for each individual resource type within a ResourceGroup. Exceeding this limit will result in an error during creation.

Scopes per resource group \(specific organization and project selection\)

75

Maximum number of scopes \(organization/project combinations\) that can be defined when creating a resource group with specific org and project selections.

These resource group limits are fixed and cannot be adjusted. If you need to include more resources:
- **For resource type identifiers:** Use the "All" option for resource selection, or split resources across multiple resource groups.
- **For scopes:** Use broader selections \(such as "All Organizations" or "All Projects"\) instead of specifying individual scopes, or create multiple resource groups with different scope combinations.
* * *

### Limit increase requestsDirect link to heading(limit-increase-requests)

If your usage patterns require higher limits than the defaults, contact [Harness Support](mailto:support@harness.io) with the following information:
- **Account Identifier**: Your Harness account ID
- **Resource Type**: Which limit you need to increase \(for example, triggers, pipelines, connectors\)
- **Current Usage**: How many resources you currently have
- **Requested Limit**: The new limit you are requesting
- **Business Justification**: Why you need the higher limit

Harness will review your request and respond.

**NOTE**

Harness reserves the right to modify these limits at any time to ensure platform stability and resource management.

| [Previous Platform Rate Limits](../../harness-ai/use-harness-platform/rate-limits.md) | [Next Customize Branding](../../harness-ai/use-harness-platform/customize-harness-ui.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The Harness Platform enforces limits at account level to ensure optimal performance and system stability. These limits help manage resources and ensure that accounts operate within defined thresholds.
- Account limits define the maximum number of specific resources or entities that can be created under a particular account. Once the limits are reached, no additional entities can be created.
- You can configure alerts to get notified as you approach your usage limits. Harness supports email notifications for platform usage and license limits, allowing you to take action before limits are reached. Go to to set up these alerts.

**Note**: The resource limits displayed here represent default platform limits. These are not hard restrictions. If your requirements exceed these defaults, please contact [Harness Support](mailto:support@harness.io) to discuss adjustments tailored to your needs.

Harness account limits for different license types are specified below:

Resource

Resource variable name

Free

Essentials

Enterprise

MULTIPLE\_ORGANIZATIONS

1

5,000

MULTIPLE\_PROJECTS

100

12,500

[Secrets](../../harness-ai/use-harness-platform/secrets/add-use-text-secrets.md)

MULTIPLE\_SECRETS

250,000

[User Groups](../../harness-ai/use-harness-platform/platform-access-control/add-user-groups.md)

MULTIPLE\_USER\_GROUPS

50,000

[Users](../../harness-ai/use-harness-platform/platform-access-control/add-users.md)

MULTIPLE\_USERS

500

90,000

[Service Accounts](../../harness-ai/use-harness-platform/platform-access-control/add-and-manage-service-account.md)

MULTIPLE\_SERVICE\_ACCOUNTS

6,000

[Variables](../../harness-ai/use-harness-platform/variables-and-expressions/add-a-variable.md)

MULTIPLE\_VARIABLES

[API Keys](../../harness-ai/use-harness-platform/automation/api/add-and-manage-api-keys.md)

MULTIPLE\_API\_KEYS

[API Tokens](../../harness-ai/use-harness-platform/automation/api/add-and-manage-api-keys.md)

MULTIPLE\_API\_TOKENS

20,000

[Connectors](../../harness-ai/use-harness-platform/connectors/create-a-connector-using-yaml.md)

MULTIPLE\_CONNECTORS

75,000

[Secret Managers](../../harness-ai/use-harness-platform/secrets/secrets-management/harness-secret-manager-overview.md)

SECRET\_MANAGERS

N/A

16,000

[Roles](../../harness-ai/use-harness-platform/platform-access-control/add-manage-roles.md)

CUSTOM\_ROLES

5

21,000

[Resource Groups](../../harness-ai/use-harness-platform/platform-access-control/manage-resource-groups.md)

CUSTOM\_RESOURCE\_GROUPS

15,000

AUDIT\_STREAMING\_DESTINATION

15

[Role Assignments](../../harness-ai/use-harness-platform/platform-access-control/add-manage-roles.md)

ROLE\_ASSIGNMENT

95,000

Data Sinks

DATA\_SINK

10

[Triggers](../../harness-ai/use-harness-platform/triggers/triggers-overview.md)

MAX\_TRIGGER\_CREATION\_LIMIT

10,000