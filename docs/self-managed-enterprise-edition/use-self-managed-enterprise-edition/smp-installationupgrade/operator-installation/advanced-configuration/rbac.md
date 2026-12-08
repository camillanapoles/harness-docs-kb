---
title: "Kubernetes RBAC (ServiceAccount permissions per role)"
path: /self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/advanced-configuration/rbac.md
depth: 5
in_degree: 3
out_degree: 2
images_b64: 0
---
# Kubernetes RBAC (ServiceAccount permissions per role)
k8sRbac:
roles:
default:
rules:
    - apiGroups: ['*']
resources: ['*']
verbs: ['*']
viewer:
rules:
    - apiGroups: ['*']
resources: ['*']
verbs: ["get", "watch", "list"]
```
---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The Harness SMP Operator supports three authentication methods and an optional RBAC layer that controls what each authenticated user can do.

**Supported from:** Platform Installer `1.0.12`
* * *

## Authentication methodsDirect link to heading(authentication-methods)

Method

Flow

When used

**Local login**

Username and password stored in the Operator

Default admin access

**OIDC login**

Redirects to an external OIDC provider and validates the ID token

SSO via OIDC

**Platform login**

Validates a Harness JWT via internal gateway APIs

Accessing the Operator from the Harness Platform UI
* * *

## Enabling RBACDirect link to heading(enabling-rbac)

RBAC is disabled by default — all authenticated users receive full owner access when it is disabled.

```
authConfig:
rbacEnabled: true
rbacType: coarse
```
### RBAC typesDirect link to heading(rbac-types)

Type

Description

`coarse` \(default\)

All users sharing the same role use a single Kubernetes ServiceAccount

`fine`

Each user gets their own dynamically created ServiceAccount at login
* * *

## Roles and permissionsDirect link to heading(roles-and-permissions)

Role

UI access

Kubernetes access

**Owner**

Full access including user management

All verbs on all resources

**Operator**

Full access except user management

**Viewer**

Read-only, no sensitive variables

`get`, `watch`, `list` only
* * *

## Platform loginDirect link to heading(platform-login)

To validate Platform JWTs, the Operator needs the Harness account ID.
1. Copy the account ID from: `https://<YOUR_DNS>/ng/account/<ACCOUNT_ID>/...`
2. Navigate to **Global Variables > Input Variables > Show All**.
3. Set `harnessAccountId` to the copied value.

### Default role mappingDirect link to heading(default-role-mapping)

Harness role

Operator role

`_account_admin`

Everything else

**Custom role mapping**

The Operator matches each user's Harness role assignments against `group`. The first match wins. If no mapping matches and `autoAddUser` is enabled, the user receives the `autoAddUser.defaultRole`. If no match and `autoAddUser` is disabled, login is denied.

### Auto-add usersDirect link to heading(auto-add-users)

When enabled, users not already in the Operator are automatically created on their first login \(Platform and OIDC\).
* * *

## OIDC loginDirect link to heading(oidc-login)

**Step 1:** Create a Kubernetes secret:

**Step 2:** Configure the Operator:

Register the following callback URL in your OIDC provider:

### Group-based role mappingDirect link to heading(group-based-role-mapping)

Configure your OIDC provider to include a `groups` claim in the ID token, then:
* * *

## Full configuration referenceDirect link to heading(full-configuration-reference)

| [Previous Monitoring](../../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/advanced-configuration/monitoring.md) | [Next Audit Log](../../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/advanced-configuration/audit-log.md) |

Last updated 6 days ago

Was this helpful?
```
authConfig:
harnessGroups:
enabled: true
groupMapping:
   - group: "_account_admin"
role: "owner"
   - group: "_account_viewer"
role: "viewer"
   - group: ".*_admin"
role: "operator"
isRegex: true
```
```
authConfig:
autoAddUser:
enabled: true
defaultRole: "viewer"
```
```bash
kubectl -n harness create secret generic harness-operator-oidc-secret \

--from-literal=clientId=<your-client-id> \

--from-literal=clientSecret=<your-client-secret>
```
```
authConfig:
oidc:
enabled: true
clientSecretName: "harness-operator-oidc-secret"
clientSecretDataKey: "iam"
clientIdKey: "clientId"
clientSecretKey: "clientSecret"
providerUrl: "https://your-idp.example.com"
scopes:
   - openid
   - email
   - profile
```
```
https://<YOUR_DNS>/pi/api/login/oidc/callback
```
```
authConfig:
oidc:
enabled: true
groups:
enabled: true
groupsAttr: "groups"
groupMapping:
    - group: "harness-admins"
role: "owner"
    - group: "harness-operators"
role: "operator"
    - group: ".*-viewers"
role: "viewer"
isRegex: true
```
```
authConfig:
rbacEnabled: false # Enable RBAC (default: false)
rbacType: coarse # "coarse" or "fine"
sessionDurationMins: 240 # Session timeout in minutes
autoAddUser:
enabled: false
defaultRole: "viewer"
harnessAccountId: ""
harnessGroups:
enabled: false
groupMapping: []
oidc:
enabled: false
clientSecretName: "harness-operator-oidc-secret"
clientSecretDataKey: "iam"
clientIdKey: "clientId"
clientSecretKey: "clientSecret"
providerUrl: ""
scopes: [openid, email, profile]
groups:
enabled: false
groupsAttr: "groups"
groupMapping: []