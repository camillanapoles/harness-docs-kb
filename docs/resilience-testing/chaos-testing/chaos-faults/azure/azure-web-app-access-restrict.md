---
title: "azure-web-app-access-restrict"
path: /resilience-testing/chaos-testing/chaos-faults/azure/azure-web-app-access-restrict.md
depth: 4
in_degree: 2
out_degree: 9
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Web app blocked at the front-end:** When the Access Restriction returns 403 to every caller, do Traffic Manager / Front Door route around the web app inside the failover SLA?
- **Subset blocked:** Set `IP_ADDRESS_BLOCK` to a specific subnet to simulate blocking a single caller \(for example, the API gateway\).
- **Monitoring fidelity:** Do alerts on `Http4xx` or `Http403` fire inside the alerting SLA?
- **Recovery rehearsal:** Validate the runbook for removing an Access Restriction in case one is left over from a misconfiguration.
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **Target web apps reachable:** Each entry in `AZURE_WEB_APP_NAMES` exists in `RESOURCE_GROUP`.
- **Azure credentials available:** A service principal in a Harness file secret, workload identity, or a managed identity. Go to [Azure fault authentication](../../../../resilience-testing/chaos-testing/chaos-faults/azure/authentication.md) to set one up.
- **RBAC granted:** The principal includes the role listed below.

### PermissionsDirect link to heading(permissions)

The Azure principal used by the chaos pod needs the following role on the target resource group or subscription.

**Recommended built-in role:** `Website Contributor`

**Custom role \(minimum actions\):**

Go to [Azure fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/azure/permissions.md) for the combined permissions that cover every Azure fault.

### AuthenticationDirect link to heading(authentication)

The fault authenticates with a service principal file secret in `AZURE_AUTHENTICATION_SECRET`, workload identity, or a managed identity. Go to [Azure fault authentication](../../../../resilience-testing/chaos-testing/chaos-faults/azure/authentication.md) to set one up.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add Azure web app access restrict to an experiment in Chaos Studio.

**Required**

Tunable

Description

Default

`AZURE_WEB_APP_NAMES`

Comma-separated list of web app names.

`RESOURCE_GROUP`

Resource group that contains the web apps.

**Rule parameters**

`RULE_NAME`

Name of the Access Restriction rule the fault creates.

`chaos-experiment-rule`

`ACTION`

Rule action: `Deny` \(block\) or `Allow` \(whitelist\).

`Deny`

`PRIORITY`

Priority of the rule \(lower numbers take precedence\).

`300`

`IP_ADDRESS_BLOCK`

CIDR block that the rule applies to.

`0.0.0.0/0`

**Chaos**

`TOTAL_CHAOS_DURATION`

Total duration of the fault in seconds. The rule stays in effect for this period.

`60`

`CHAOS_INTERVAL`

Delay in seconds between successive iterations when running for more than one cycle.

**Authentication**

`AZURE_SUBSCRIPTION_ID`

Target Azure subscription ID.

`""`

`AZURE_CLIENT_ID`

Client ID of a user-assigned managed identity.

`""`

`AZURE_AUTHENTICATION_SECRET`

Identifier of the **File Secret in Harness Secret Manager** that contains the service principal JSON.

`""`

The fault also supports the [common tunables](../../../../resilience-testing/chaos-testing/chaos-faults/common-tunables.md) shared by every fault.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The fault updates the `ipSecurityRestrictions` of each web app in `AZURE_WEB_APP_NAMES` to add an entry named `RULE_NAME` with action `ACTION`, priority `PRIORITY`, applied to `IP_ADDRESS_BLOCK`. Waits for `TOTAL_CHAOS_DURATION`, then removes the rule and writes back the config.
- The web app's front-end immediately enforces the new rule; matching traffic receives `403 Forbidden` \(Deny\) or non-matching traffic receives `403 Forbidden` \(Allow with a narrow IP block\).
- Existing connections may stay open briefly before the front-end recycles them.
- Azure Monitor shows a spike in `Http4xx` / `Http403` on the affected web apps.
- After the duration ends, the rule is removed and the web app accepts traffic normally again.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **External availability:** Use an [HTTP probe](../../../../resilience-testing/chaos-testing/probes/http-probe.md) from a caller in the affected IP range and assert `403` during the chaos window.
- **Failover:** If Traffic Manager / Front Door is in front, use an HTTP probe on the public endpoint and assert it stays available.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the fault takes effect and then clears:
1. Inspect the Access Restrictions on the web app.
You should see an entry named `RULE_NAME` during the chaos window and none after.
2. Hit the web app URL from a caller in the blocked range.
Expect `403 Forbidden` during the chaos window.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The chaos pod removes the `RULE_NAME` rule from each web app's `ipSecurityRestrictions`.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio also removes the rule.
- **Manual recovery:** Run `az webapp config access-restriction remove --resource-group <rg> --name <webapp> --rule-name <RULE_NAME>` for any web app that still has the rule.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Front-end enforcement:** Access Restrictions are enforced at the App Service front-end; in-region private endpoints may bypass them depending on configuration.
- **Same-subscription targeting:** A single experiment targets one `AZURE_SUBSCRIPTION_ID`.
- **Rule name collision:** If a rule named `RULE_NAME` already exists, the API call fails. Override `RULE_NAME` per experiment.
- **PRIORITY collisions:** If `PRIORITY` collides with an existing rule, the API call fails; choose an unused priority \(300 is the default\).
* * *

## TroubleshootingDirect link to heading(troubleshooting)

Azure web app access restrict fails with rule already exists

A rule named `RULE_NAME` \(default `chaos-experiment-rule`\) already exists on the web app. Remove it with `az webapp config access-restriction remove -g <resource-group> -n <webapp-name> --rule-name <rule-name>`, or set `RULE_NAME` to a unique value.

Azure web app access restrict fails with AuthorizationFailed

The Azure principal is missing `Microsoft.Web/sites/config/write`. Assign `Website Contributor` \(or a custom role with the listed actions\) on the target resource group or subscription. Go to [Azure fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/azure/permissions.md) for the actions each fault needs.

Rule was not removed after the experiment ended

If the chaos pod exited before cleanup, run `az webapp config access-restriction remove --resource-group <resource-group> --name <webapp-name> --rule-name <rule-name>`. Inspect the chaos pod logs to root-cause why cleanup failed.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [Azure web app stop](../../../../resilience-testing/chaos-testing/chaos-faults/azure/azure-web-app-stop.md): Stop the web app entirely instead of blocking traffic with a rule.
- [Azure instance stop](../../../../resilience-testing/chaos-testing/chaos-faults/azure/azure-instance-stop.md): Stop a VM hosting the workload instead of an App Service web app.

| [Previous Azure Service Bus Queue State Change](../../../../resilience-testing/chaos-testing/chaos-faults/azure/azure-service-bus-queue-state-change.md) | [Next Azure Web App Stop](../../../../resilience-testing/chaos-testing/chaos-faults/azure/azure-web-app-stop.md) |

Last updated 12 days ago

Was this helpful?
```
{
 "Name": "Harness Chaos Web App Access Restrict",
 "Actions": [
  "Microsoft.Web/sites/read",
  "Microsoft.Web/sites/config/read",
  "Microsoft.Web/sites/config/write"
 ],
 "AssignableScopes": ["/subscriptions/<SUBSCRIPTION_ID>"]
}
```
```bash
az webapp config access-restriction show \

 --resource-group <rg> \

 --name <webapp>
```
```bash
curl -i https://<webapp>.azurewebsites.net
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Azure web app access restrict adds an Access Restriction rule \(`RULE_NAME`\) to one or more App Service web apps listed in `AZURE_WEB_APP_NAMES` \(in `RESOURCE_GROUP`, subscription `AZURE_SUBSCRIPTION_ID`\) with `ACTION` against `IP_ADDRESS_BLOCK` at priority `PRIORITY` for `TOTAL_CHAOS_DURATION` seconds, then removes the rule. With the defaults \(`Deny` against `0.0.0.0/0`\), the web app rejects every inbound request from the front-end with `403 Forbidden` while the rule is in effect.

Use Azure web app access restrict to test how clients behave when traffic to an App Service web app is blocked without the app being stopped: whether Traffic Manager / Front Door reroute traffic, whether dependent services degrade gracefully, and whether monitoring detects the outage within the alerting SLA.

Property

Value

**Fault ID**

`azure-web-app-access-restrict`

**Target**

App Service web apps

**Failure type**

Network

**Chaos infrastructure**

Kubernetes

**Supported environments**

All

**Reversible**

Yes. The fault removes its access restriction rule when it ends.