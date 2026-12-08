---
title: "azure-web-app-stop"
path: /resilience-testing/chaos-testing/chaos-faults/azure/azure-web-app-stop.md
depth: 4
in_degree: 3
out_degree: 9
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Web app unavailable:** When the web app stops, do dependent services degrade gracefully?
- **Traffic Manager / Front Door:** Does traffic shift to a healthy region inside the failover SLA?
- **Slot-aware deployments:** With deployment slots configured, does the staging slot take production traffic correctly?
- **Monitoring fidelity:** Do alerts on `Microsoft.Web/sites/Availability` and HTTP-error metrics fire within the alerting SLA?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **Target web apps reachable:** Each entry in `AZURE_WEB_APP_NAMES` exists in `RESOURCE_GROUP`.
- **Web app in**`Running`**state:** The fault refuses to stop a web app that is already `Stopped`.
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

Configure the following tunables when you add Azure web app stop to an experiment in Chaos Studio.

**Required**

Tunable

Description

Default

`AZURE_WEB_APP_NAMES`

Comma-separated list of web app names.

`RESOURCE_GROUP`

Resource group that contains the web apps.

**Chaos**

`TOTAL_CHAOS_DURATION`

Total duration of the fault in seconds. The web apps stay stopped for this period.

`30`

`CHAOS_INTERVAL`

Delay in seconds between successive iterations when running for more than one cycle.

`SEQUENCE`

Order in which multiple web apps are stopped: `parallel` or `serial`.

`parallel`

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

The fault calls the Azure App Service `stop` API on each web app in `AZURE_WEB_APP_NAMES` \(in `RESOURCE_GROUP`\), waits for `TOTAL_CHAOS_DURATION` seconds, then calls the `start` API to bring them back.
- Each affected web app returns `403 Web App Stopped` \(or `404 Site Not Available`\) for the duration.
- Inbound HTTP/HTTPS connections to the web app are immediately closed.
- Traffic Manager / Front Door health probes start failing on the affected backends and traffic shifts.
- Azure Monitor `Microsoft.Web/sites/Availability` drops to 0.
- After the duration ends, the web apps restart; cold-start time depends on the runtime stack.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Web app availability:** Use an [HTTP probe](../../../../resilience-testing/chaos-testing/probes/http-probe.md) on the web app URL and assert the expected error status during the chaos window.
- **Failover:** If Traffic Manager / Front Door is in front, use an HTTP probe on the public endpoint and assert it stays available.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the fault takes effect and then clears:
1. Inspect web app state.
The state should be `Stopped` during the chaos window and `Running` afterwards.
2. Hit the web app URL.
The response should be `403 Web App Stopped` during the chaos window.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The chaos pod calls `start` on every web app.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio also calls `start`.
- **Manual recovery:** Run `az webapp start --resource-group <rg> --name <webapp>` for any web app that stayed stopped.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Resource group scope:** All entries in `AZURE_WEB_APP_NAMES` must be in `RESOURCE_GROUP`.
- **Deployment slots:** The fault stops the production slot. To target a non-production slot, manage the slot separately.
- **Cold start:** Restart time depends on the runtime stack and app size; budget at least 30 seconds for large apps.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

Azure web app stop fails with AuthorizationFailed

The Azure principal is missing `Microsoft.Web/sites/stop/action` or `Microsoft.Web/sites/start/action`. Assign `Website Contributor` \(or a custom role with these actions\) on the target resource group or subscription. Go to [Azure fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/azure/permissions.md) for the actions each fault needs.

Web app did not return 403 during Azure web app stop

Verify the web app actually stopped with `az webapp show -g <resource-group> -n <webapp-name> --query state`. If state is `Running`, the chaos pod's stop call may have failed \(check the chaos pod logs\). Some custom error pages or front-end caches may also mask the 403.

Web app stayed Stopped after the experiment ended

Run `az webapp start --resource-group <resource-group> --name <webapp-name>` to start it manually. Inspect Azure Activity Log for failed start actions to root-cause why the chaos pod could not start it.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [Azure web app access restrict](../../../../resilience-testing/chaos-testing/chaos-faults/azure/azure-web-app-access-restrict.md): Block traffic with an access restriction rule instead of stopping the web app.
- [Azure instance stop](../../../../resilience-testing/chaos-testing/chaos-faults/azure/azure-instance-stop.md): Stop a VM hosting the workload instead of an App Service web app.

| [Previous Azure Web App Access Restrict](../../../../resilience-testing/chaos-testing/chaos-faults/azure/azure-web-app-access-restrict.md) | [Next GCP](../../../../resilience-testing/chaos-testing/chaos-faults/gcp.md) |

Last updated 12 days ago

Was this helpful?
```
{
 "Name": "Harness Chaos Web App Stop",
 "Actions": [
  "Microsoft.Web/sites/read",
  "Microsoft.Web/sites/start/action",
  "Microsoft.Web/sites/stop/action"
 ],
 "AssignableScopes": ["/subscriptions/<SUBSCRIPTION_ID>"]
}
```
```bash
az webapp show --resource-group <rg> --name <webapp> --query state
```
```bash
curl -i https://<webapp>.azurewebsites.net
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Azure web app stop stops one or more App Service web apps listed in `AZURE_WEB_APP_NAMES` \(in `RESOURCE_GROUP`, subscription `AZURE_SUBSCRIPTION_ID`\) for `TOTAL_CHAOS_DURATION` seconds, then starts them again. While stopped, the web app returns `403 Web App Stopped` to all incoming requests.

Use Azure web app stop to test how clients behave when an App Service web app is unavailable: whether dependent services degrade gracefully, whether Traffic Manager / Front Door fail traffic over to a healthy region, and whether monitoring detects the outage within the alerting SLA.

Property

Value

**Fault ID**

`azure-web-app-stop`

**Target**

App Service web apps

**Failure type**

State

**Chaos infrastructure**

Kubernetes

**Supported environments**

All

**Reversible**

Yes. The fault starts the web apps again when it ends.