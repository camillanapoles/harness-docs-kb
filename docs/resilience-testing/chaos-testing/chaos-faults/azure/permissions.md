---
title: "permissions"
path: /resilience-testing/chaos-testing/chaos-faults/azure/permissions.md
depth: 4
in_degree: 10
out_degree: 3
images_b64: 0
---
## Before you beginDirect link to heading(before-you-begin)
- **Authentication:** You know which identity the faults run as. Go to [Azure fault authentication](../../../../resilience-testing/chaos-testing/chaos-faults/azure/authentication.md) to set it up.
- **Role assignment access:** You can create custom roles and assign them at the subscription or resource group, for example as an Owner or User Access Administrator.
* * *

## Combined roleDirect link to heading(combined-role)

This custom role grants the actions every Azure fault uses. Replace `<SUBSCRIPTION_ID>` with your subscription ID.

chaos-azure-faults-role.json

```
{
 "Name": "Harness Chaos Azure Faults",
 "IsCustom": true,
 "Description": "Actions used by every Harness Azure chaos fault.",
 "Actions": [
  "Microsoft.Compute/disks/read",
  "Microsoft.Compute/disks/write",
  "Microsoft.Compute/virtualMachines/read",
  "Microsoft.Compute/virtualMachines/write",
  "Microsoft.Compute/virtualMachines/instanceView/read",
  "Microsoft.Compute/virtualMachines/start/action",
  "Microsoft.Compute/virtualMachines/powerOff/action",
  "Microsoft.Compute/virtualMachines/deallocate/action",
  "Microsoft.Compute/virtualMachines/runCommand/action",
  "Microsoft.Compute/virtualMachines/runCommands/read",
  "Microsoft.Compute/virtualMachines/runCommands/write",
  "Microsoft.Compute/virtualMachines/runCommands/delete",
  "Microsoft.Compute/virtualMachineScaleSets/read",
  "Microsoft.Compute/virtualMachineScaleSets/virtualMachines/read",
  "Microsoft.Compute/virtualMachineScaleSets/virtualMachines/write",
  "Microsoft.Compute/virtualMachineScaleSets/virtualMachines/instanceView/read",
  "Microsoft.Compute/virtualMachineScaleSets/virtualMachines/start/action",
  "Microsoft.Compute/virtualMachineScaleSets/virtualMachines/powerOff/action",
  "Microsoft.Compute/virtualMachineScaleSets/virtualMachines/deallocate/action",
  "Microsoft.Compute/virtualMachineScaleSets/virtualMachines/runCommand/action",
  "Microsoft.ContainerService/managedClusters/read",
  "Microsoft.ContainerService/managedClusters/agentPools/read",
  "Microsoft.Resources/subscriptions/resourceGroups/read",
  "Microsoft.ServiceBus/namespaces/read",
  "Microsoft.ServiceBus/namespaces/queues/read",
  "Microsoft.ServiceBus/namespaces/queues/write",
  "Microsoft.Web/sites/read",
  "Microsoft.Web/sites/start/action",
  "Microsoft.Web/sites/stop/action",
  "Microsoft.Web/sites/state/action",
  "Microsoft.Web/sites/config/read",
  "Microsoft.Web/sites/config/list/action",
  "Microsoft.Web/sites/config/write"
 ],
 "NotActions": [],
 "DataActions": [],
 "NotDataActions": [],
 "AssignableScopes": [
  "/subscriptions/<SUBSCRIPTION_ID>"
 ]
}
```
Create the role and assign it to the identity the faults run as:
* * *

## Built-in rolesDirect link to heading(built-in-roles)

If you prefer built-in roles to a custom role, assign the role each fault page names under **Permissions**:

Faults

Built-in role

Instance stop, instance CPU, memory, and IO stress, and disk loss

`Virtual Machine Contributor`

AKS node down

`Virtual Machine Contributor` on the AKS node resource group \(`MC_<resource-group>_<cluster>_<region>`\)

Web app stop and web app access restrict

`Website Contributor`

Service Bus queue state change

`Azure Service Bus Data Owner`, plus `Contributor` on the namespace to change queue status

Built-in roles grant more than the faults use. `Contributor` on a Service Bus namespace, for example, can delete the namespace.
* * *

## Least-privilege rolesDirect link to heading(least-privilege-roles)

The combined role is the quickest way to run every fault, but it grants more than a single fault needs. To follow least privilege:
- **Grant per fault:** Start from the custom role on the fault page you plan to run, and add the actions of other faults as you adopt them.
- **Narrow the scope:** Assign the role at the resource group that holds the targets rather than the subscription. Add each resource group to `AssignableScopes`.
- **Separate subscriptions:** Assign the role in each target subscription. One identity can hold assignments in several subscriptions; set `AZURE_SUBSCRIPTION_ID` on each fault to choose the target.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

An Azure fault fails with AuthorizationFailed although the combined role is assigned

The role is assigned to a different identity than the one the fault runs as, or at a scope that does not contain the target. New role assignments can also take a few minutes to apply. Check the assignment with `az role assignment list --assignee <PRINCIPAL_ID> --all`, and confirm the scope covers the target resource group.

az role definition create fails with an invalid scope error

`AssignableScopes` still contains the `<SUBSCRIPTION_ID>` placeholder, or names a subscription you cannot manage. Replace it with the full ID of a subscription where you hold Owner or User Access Administrator.
* * *

## Next stepsDirect link to heading(next-steps)
- Go to [Azure fault authentication](../../../../resilience-testing/chaos-testing/chaos-faults/azure/authentication.md) to choose how the faults authenticate.
- Go to [Azure](../../../../resilience-testing/chaos-testing/chaos-faults/azure.md) to find a fault and its own permissions.

| [Previous Azure Fault Authentication](../../../../resilience-testing/chaos-testing/chaos-faults/azure/authentication.md) | [Next Azure AKS Node Down](../../../../resilience-testing/chaos-testing/chaos-faults/azure/azure-aks-node-down.md) |

Last updated 12 days ago

Was this helpful?
```bash
az role definition create --role-definition chaos-azure-faults-role.json
az role assignment create \

 --assignee <PRINCIPAL_ID> \

 --role "Harness Chaos Azure Faults" \

 --scope /subscriptions/<SUBSCRIPTION_ID>
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Every Azure fault calls the Azure Resource Manager API as an Azure identity: the service principal in a Harness file secret, a workload identity, or a managed identity. That identity needs the RBAC actions the fault uses on the target scope. Each fault page lists its own actions and a built-in role under **Permissions**; this page gives one custom role that covers them all.