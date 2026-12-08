---
title: "azure-service-bus-queue-state-change"
path: /resilience-testing/chaos-testing/chaos-faults/azure/azure-service-bus-queue-state-change.md
depth: 4
in_degree: 2
out_degree: 10
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Producer behavior:** When `ACTION=sendDisabled`, do producers fail messages cleanly with a clear error and retry inside the SLA?
- **Consumer behavior:** When `ACTION=receiveDisabled`, do consumers stop polling and resume cleanly when the queue is restored?
- **Full outage:** When `ACTION=disabled`, do dependent services degrade gracefully and recover?
- **Dead-letter behavior:** Do messages move to the DLQ correctly when delivery counts are exceeded during the chaos window?
- **Monitoring fidelity:** Do alerts on `Microsoft.ServiceBus/namespaces/queues/Status` and producer/consumer error counters fire inside the alerting SLA?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **Target queues reachable:** Each entry in `QUEUE_NAMES` exists in the namespace `AZURE_NAMESPACE_NAME` inside `RESOURCE_GROUP`.
- **Queues in**`Active`**state:** The fault skips queues that are already disabled.
- **Azure credentials available:** A service principal in a Harness file secret, workload identity, or a managed identity. Go to [Azure fault authentication](../../../../resilience-testing/chaos-testing/chaos-faults/azure/authentication.md) to set one up.
- **RBAC granted:** The principal includes the role listed below.

### PermissionsDirect link to heading(permissions)

The Azure principal used by the chaos pod needs the following role on the Service Bus namespace.

**Recommended built-in role:** `Azure Service Bus Data Owner` plus `Contributor` on the namespace \(to change queue status\), or a custom role with the actions below.

**Custom role \(minimum actions\):**

Go to [Azure fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/azure/permissions.md) for the combined permissions that cover every Azure fault.

### AuthenticationDirect link to heading(authentication)

The fault authenticates with a service principal file secret in `AZURE_AUTHENTICATION_SECRET`, workload identity, or a managed identity. Go to [Azure fault authentication](../../../../resilience-testing/chaos-testing/chaos-faults/azure/authentication.md) to set one up.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add Azure Service Bus queue state change to an experiment in Chaos Studio.

**Required**

Tunable

Description

Default

`AZURE_NAMESPACE_NAME`

Name of the Service Bus namespace that contains the queues.

`QUEUE_NAMES`

Comma-separated list of Service Bus queue names.

`RESOURCE_GROUP`

Resource group that contains the Service Bus namespace.

**Chaos**

`ACTION`

New queue status: `disabled`, `sendDisabled`, or `receiveDisabled`.

`disabled`

`TOTAL_CHAOS_DURATION`

Total duration of the fault in seconds. The queue stays in the requested state for this period.

`30`

`CHAOS_INTERVAL`

Delay in seconds between successive iterations when running for more than one cycle.

`SEQUENCE`

Order in which multiple queues are changed: `parallel` or `serial`.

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

The fault calls the Service Bus management API to set the `status` of each queue in `QUEUE_NAMES` to the value of `ACTION`, waits for `TOTAL_CHAOS_DURATION` seconds, then sets the status back to `Active`.
- `ACTION=disabled`**:** Producers receive `MessagingEntityDisabled` errors on send, consumers receive the same on receive. The queue is fully unavailable.
- `ACTION=sendDisabled`**:** Producers receive `MessagingEntityDisabled` on send; consumers continue to drain the queue.
- `ACTION=receiveDisabled`**:** Producers continue to enqueue; consumers receive `MessagingEntityDisabled` on receive \(queue depth grows\).
- After the duration ends, the queue returns to `Active` and producers/consumers resume.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Queue state:** Use a [command probe](../../../../resilience-testing/chaos-testing/probes/command-probe.md) running `az servicebus queue show -g <rg> --namespace-name <ns> --name <q> --query status`.
- **Producer error rate:** Use a [Prometheus probe](../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on the producer's send-error counter.
- **Consumer lag:** Use a Prometheus probe on the consumer's queue-depth metric \(or Azure Monitor `ActiveMessages`\).
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the fault takes effect and then clears:
1. Inspect queue status.
The status should match `ACTION` during the chaos window and `Active` afterwards.
2. Inspect Azure Monitor. `Microsoft.ServiceBus/namespaces/queues/ActiveMessages` and producer/consumer error counters should shift in the expected direction.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The chaos pod sets `status` back to `Active` on every queue.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio also restores the queues.
- **Manual recovery:** Run `az servicebus queue update --resource-group <rg> --namespace-name <namespace> --name <queue> --status Active` for any queue still in a non-Active state.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Queues only:** Topics and subscriptions are not supported by the fault.
- **Same-namespace targeting:** All queues in `QUEUE_NAMES` must belong to `AZURE_NAMESPACE_NAME`.
- **Same-subscription targeting:** A single experiment targets one `AZURE_SUBSCRIPTION_ID`.
- **Client connection lifecycle:** Some client SDKs hold connections that may need to be recreated when the queue is re-enabled.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

Azure Service Bus queue state change fails with AuthorizationFailed

The Azure principal is missing `Microsoft.ServiceBus/namespaces/queues/write`. Assign `Contributor` on the Service Bus namespace \(or a custom role with the listed actions\). Go to [Azure fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/azure/permissions.md) for the actions each fault needs.

Producer/consumer continued to work during Azure Service Bus queue state change

Verify the queue status actually changed with `az servicebus queue show --query status`. The fault skips queues that are already disabled. Also check the client SDK is reading the status; some older SDKs cache the queue handle.

Queue stayed disabled after the experiment ended

Run `az servicebus queue update --resource-group <resource-group> --namespace-name <namespace> --name <queue> --status Active` to restore manually. Check the chaos pod logs to root-cause why cleanup failed.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [Azure web app stop](../../../../resilience-testing/chaos-testing/chaos-faults/azure/azure-web-app-stop.md): Stop the consumer web app instead of disabling the queue.
- [Azure instance stop](../../../../resilience-testing/chaos-testing/chaos-faults/azure/azure-instance-stop.md): Stop the VM running the producer or consumer.

| [Previous Azure Instance Stop](../../../../resilience-testing/chaos-testing/chaos-faults/azure/azure-instance-stop.md) | [Next Azure Web App Access Restrict](../../../../resilience-testing/chaos-testing/chaos-faults/azure/azure-web-app-access-restrict.md) |

Last updated 12 days ago

Was this helpful?
```
{
 "Name": "Harness Chaos Service Bus Queue State Change",
 "Actions": [
  "Microsoft.ServiceBus/namespaces/read",
  "Microsoft.ServiceBus/namespaces/queues/read",
  "Microsoft.ServiceBus/namespaces/queues/write"
 ],
 "AssignableScopes": ["/subscriptions/<SUBSCRIPTION_ID>"]
}
```
```bash
az servicebus queue show \

 --resource-group <rg> \

 --namespace-name <namespace> \

 --name <queue> \

 --query status
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Azure Service Bus queue state change changes the status of one or more Service Bus queues listed in `QUEUE_NAMES` \(in `AZURE_NAMESPACE_NAME`, resource group `RESOURCE_GROUP`, subscription `AZURE_SUBSCRIPTION_ID`\) to the value of `ACTION` \(`disabled`, `sendDisabled`, or `receiveDisabled`\) for `TOTAL_CHAOS_DURATION` seconds, then restores the queue to `Active`.

Use Azure Service Bus queue state change to test how producers and consumers handle Service Bus queue state disruptions: whether producers retry on `SendDisabled`, whether consumers stop polling on `ReceiveDisabled`, whether retry/backoff logic recovers cleanly when the queue returns to `Active`, and whether monitoring detects the state change within the alerting SLA.

Property

Value

**Fault ID**

`azure-service-bus-queue-state-change`

**Target**

Service Bus queues

**Failure type**

State

**Chaos infrastructure**

Kubernetes

**Supported environments**

All except the Service Bus Basic tier, topics, and subscriptions

**Reversible**

Yes. The fault sets each queue back to `Active` when it ends.