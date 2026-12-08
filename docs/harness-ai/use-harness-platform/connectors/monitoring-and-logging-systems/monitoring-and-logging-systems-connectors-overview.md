---
title: "monitoring-and-logging-systems-connectors-overview"
path: /harness-ai/use-harness-platform/connectors/monitoring-and-logging-systems/monitoring-and-logging-systems-connectors-overview.md
depth: 4
in_degree: 12
out_degree: 14
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- **Supported providers:** Where to find the for each monitoring and logging system connectors Harness supports.
- **Connector scopes:** How to choose the right for a connector.
* * *

## Available connectorsDirect link to heading(available-connectors)

Go to the page for your provider to add the connector:
<details>
<summary>Menu</summary>

- [Add a PagerDuty connector](../../../../harness-ai/use-harness-platform/connectors/monitoring-and-logging-systems/add-a-pagerduty-connector.md): Connect to PagerDuty as a verification provider.
- [Add an ElasticSearch connector](../../../../harness-ai/use-harness-platform/connectors/monitoring-and-logging-systems/add-an-elasticsearch-connector.md): Connect to ElasticSearch as a verification provider.
- [Add an AppDynamics connector](../../../../harness-ai/use-harness-platform/connectors/monitoring-and-logging-systems/add-an-appdynamics-connector.md): Connect to AppDynamics to verify application performance metrics.
- [Add a Custom Health connector](../../../../harness-ai/use-harness-platform/connectors/monitoring-and-logging-systems/add-a-custom-health-connector.md): Connect to any metrics or health provider that exposes an HTTP API.
- [Add a Datadog connector](../../../../harness-ai/use-harness-platform/connectors/monitoring-and-logging-systems/add-a-datadog-connector.md): Connect to Datadog to fetch metrics and logs.
- [Add a Dynatrace connector](../../../../harness-ai/use-harness-platform/connectors/monitoring-and-logging-systems/add-a-dynatrace-connector.md): Connect to Dynatrace Classic for metrics or Dynatrace Grail for logs.
- [Add a New Relic connector](../../../../harness-ai/use-harness-platform/connectors/monitoring-and-logging-systems/add-a-new-relic-connector.md): Connect to New Relic through the NerdGraph API.
- [Add a Prometheus connector](../../../../harness-ai/use-harness-platform/connectors/monitoring-and-logging-systems/add-a-prometheus-connector.md): Connect to a Prometheus server to fetch metrics.
- [Add a Splunk connector](../../../../harness-ai/use-harness-platform/connectors/monitoring-and-logging-systems/add-a-splunk-connector.md): Connect to Splunk to fetch logs.
- [Add a Splunk Observability connector](../../../../harness-ai/use-harness-platform/connectors/monitoring-and-logging-systems/add-a-splunk-observability-connector.md): Connect to Splunk Observability, formerly SignalFx, to fetch metrics.
- [Add a Sumo Logic connector](../../../../harness-ai/use-harness-platform/connectors/monitoring-and-logging-systems/add-a-sumo-logic-connector.md): Connect to Sumo Logic as a verification provider.
* * *

</details>


## Connector scopesDirect link to heading(connector-scopes)

You can add a monitoring and logging connector at the account, org, or project scope. Each connector page explains the steps at the project scope. The process is the same for org and account scope, starting from the corresponding **Connectors** page.
* * *

## Delegate selection and secretsDirect link to heading(delegate-selection-and-secrets)

Every connector in this section shares the same two conventions.
- **Delegate selection:** In the **Delegates Setup** step, select **Connect via any available delegate**, or select **Connect only via delegates with all the following tags**. If you select specific delegates, Harness always uses those delegates for the connector. Go to [Use delegate selectors](../../../../harness-ai/use-harness-platform/delegates/delegate/manage-delegates/select-delegates-with-selectors.md) to control which delegates a connector can use.
- **Secrets:** Store API keys, tokens, and passwords as [Harness encrypted text secrets](../../../../harness-ai/use-harness-platform/secrets/add-use-text-secrets.md). The connector usage scope is inherited from the secrets you select.
* * *

## Next stepsDirect link to heading(next-steps)
- [Add an AppDynamics connector](../../../../harness-ai/use-harness-platform/connectors/monitoring-and-logging-systems/add-an-appdynamics-connector.md): Connect to AppDynamics.
- [Add a Datadog connector](../../../../harness-ai/use-harness-platform/connectors/monitoring-and-logging-systems/add-a-datadog-connector.md): Connect to Datadog.
- [Add a Prometheus connector](../../../../harness-ai/use-harness-platform/connectors/monitoring-and-logging-systems/add-a-prometheus-connector.md): Connect to Prometheus.
- [Add a Splunk connector](../../../../harness-ai/use-harness-platform/connectors/monitoring-and-logging-systems/add-a-splunk-connector.md): Connect to Splunk.

| [Previous Monitoring and logging systems](../../../../harness-ai/use-harness-platform/connectors/monitoring-and-logging-systems.md) | [Next Add an AppDynamics connector](../../../../harness-ai/use-harness-platform/connectors/monitoring-and-logging-systems/add-an-appdynamics-connector.md) |

Last updated 7 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Harness monitoring and logging connectors connect your Harness account to your health, metrics, and log providers. Pipelines and Continuous Verification use these connectors to fetch metrics and logs and to verify the health of a deployment.

You add a connector once, then reuse it across pipelines in the same account, organization, or project. You can add a connector inline when you develop your pipeline, or separately in the **Connectors** page of your account, org, or project.