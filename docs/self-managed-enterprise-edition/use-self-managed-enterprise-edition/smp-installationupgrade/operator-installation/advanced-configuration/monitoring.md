---
title: "monitoring"
path: /self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/advanced-configuration/monitoring.md
depth: 5
in_degree: 3
out_degree: 2
images_b64: 0
---
## Enable monitoringDirect link to heading(enable-monitoring)
1. Go to **Operator UI > Install Workflow**.
2. Run the `harness-monitoring` step.
3. Set `harnessMonitoring` to `true` under **Global Variables > Input Variables > Show All**.
4. Trigger a Helm upgrade for the `harness` release.

Enabling monitoring activates:
- **Database metric exporters** — MongoDB, Redis, TimescaleDB, PostgreSQL
- **Prometheus annotations** on pods
- **PodMonitors** for all Harness services via `global.monitoring.enabled`
* * *

## Access Grafana and PrometheusDirect link to heading(access-grafana-and-prometheus)

Navigate to **Platform Installer > Service Access** to reach:
- **Grafana** — pre-built dashboards for Kubernetes and Harness modules
- **Prometheus** — raw metrics query interface

Authentication is handled automatically — no login required.
* * *

## Configure alertsDirect link to heading(configure-alerts)

Alerts are off by default. Override the `harness-monitoring` Helm values to configure them.

### Alert rulesDirect link to heading(alert-rules)

Define PrometheusRule CRs:

### Notification routingDirect link to heading(notification-routing)

Route alerts via AlertmanagerConfig to a webhook, Slack, or email:

Apply these values as an override to the `harness-monitoring` Helm release.

| [Previous Resource Sizing](../../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/advanced-configuration/resource-sizing.md) | [Next RBAC and Authentication](../../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/advanced-configuration/rbac.md) |

Last updated 6 days ago

Was this helpful?
```php
customAlertRules:
 enabled: true
 groups:
  - name: pod.state
   rules:
    - alert: PodCrashLoopBackOff
     expr: max_over_time(kube_pod_container_status_waiting_reason{reason="CrashLoopBackOff"}[5m]) > 0
     for: 5m
     labels:
      severity: warning
     annotations:
      summary: "Pod {{ $labels.pod }} is in CrashLoopBackOff"
    - alert: PodNotReady
     expr: kube_pod_status_ready{condition="true"} == 0
     for: 10m
     labels:
      severity: critical
     annotations:
      summary: "Pod {{ $labels.pod }} has been not ready for 10m"
```
```
alertNotifications:
 enabled: true
 config:
  route:
   receiver: webhook
   groupBy: [alertname, namespace]
   groupWait: 30s
   groupInterval: 5m
   repeatInterval: 1h
  receivers:
   - name: webhook
    webhookConfigs:
     - url: "https://hooks.example.com/alerts"
      sendResolved: true
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Enable and configure monitoring for the Harness SMP.

**Supported from:** Workflow `0.49.0`

The platform includes a built-in `harness-monitoring` stack that deploys Prometheus, Alertmanager, and Grafana. Harness service metrics collection is disabled by default.