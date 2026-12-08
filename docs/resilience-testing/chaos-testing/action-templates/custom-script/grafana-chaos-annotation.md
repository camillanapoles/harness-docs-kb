---
title: "grafana-chaos-annotation"
path: /resilience-testing/chaos-testing/action-templates/custom-script/grafana-chaos-annotation.md
depth: 4
in_degree: 2
out_degree: 3
images_b64: 0
---
## OverviewDirect link to heading(overview)

This action creates annotations on Grafana dashboards to mark the start and duration of chaos experiments. Annotations appear as vertical lines or regions on your dashboards, making it easy to correlate chaos events with system behavior and performance metrics.

**Action type**

**Custom Script Action**

**Prerequisites**
- Grafana instance with API access enabled
- Grafana username and password with annotation write permissions
- Dashboard UID where annotations will be created
- Kubernetes cluster with chaos infrastructure installed
- Network connectivity from chaos infrastructure to Grafana API endpoint
* * *

## Action propertiesDirect link to heading(action-properties)

**Script details**

The action executes a custom script that:
1. Authenticates with Grafana API using username and password
2. Creates an annotation based on the specified mode \(SOT/EOT/Continuous\)
3. Tags the annotation for easy filtering and identification

**Command and Arguments**

**Command**: `actions`

**Arguments**:
- `-name grafana-chaos-annotation`
- `-uid <dashboard-uid>`

**Environment variables**

Variable

Description

Required

Default

Example

`GRAFANA_URL`

URL of the Grafana instance

Yes
`https://grafana.example.com`

`GRAFANA_USERNAME`

Username for Grafana authentication
`admin`

`GRAFANA_PASSWORD`

Password for Grafana authentication
`your-password`

`DASHBOARD_UID`

Dashboard UID of the Grafana instance
`abc123def456`

`MODE`

Mode of operation for the annotation
`SOT`, `EOT`, `Continuous`

`ADDITIONAL_TAGS`

Additional tags for the annotation

No
`chaos,k8s,production`
* * *

## Run propertiesDirect link to heading(run-properties)

Property

Type

`timeout`

Maximum time to wait for the action to complete \(e.g., `30s`, `1m`, `5m`\)

String

30s

`interval`

Time between action executions \(e.g., `1s`, `5s`, `10s`\)

1s

`iterations`

Number of times the action should execute

Integer

1

`maxRetries`

Number of retry attempts before marking the action as failed

`initialDelay`

Initial delay before starting the action \(e.g., `0s`, `10s`, `30s`\)
* * *

## ParametersDirect link to heading(parameters)

The following YAML snippet illustrates the use of these tunables:
* * *

## TroubleshootingDirect link to heading(troubleshooting)

No annotation appears on the Grafana dashboard

The action requires API access to Grafana, credentials with annotation write permissions, and network connectivity from the chaos infrastructure to the Grafana API endpoint. Confirm that `GRAFANA_URL` points to your Grafana instance, that the user in `GRAFANA_USERNAME` can write annotations, and that `DASHBOARD_UID` matches the UID of the dashboard where the annotation should appear.

The annotation marks the wrong point in the chaos experiment

`MODE` is required and controls when the annotation is created: `SOT` \(start of test\), `EOT` \(end of test\), or `Continuous`. Check that the value you set matches the point in the chaos experiment you want to mark, and that the action is positioned at that point in the experiment.
* * *

## Next stepsDirect link to heading(next-steps)
- [Learn about Datadog Chaos Event](../../../../resilience-testing/chaos-testing/action-templates/custom-script/datadog-chaos-event.md)
- [Explore Custom Script Actions](../../../../resilience-testing/chaos-testing/actions/custom-script-action.md)
- [Create experiments with actions](../../../../resilience-testing/chaos-testing/experiments.md)

Last updated 1 month ago

Was this helpful?
```
action:
 - name: "grafana-chaos-annotation"
  type: "customScript"
  customScript/inputs:
   command: "actions"
   args:
    - "-name"
    - "grafana-chaos-annotation"
    - "-uid"
    - ""
   env:
    # URL of the Grafana instance
    - name: GRAFANA_URL
     value: "https://grafana.example.com"
    # Username for Grafana authentication
    - name: GRAFANA_USERNAME
     value: "admin"
    # Password for Grafana authentication
    - name: GRAFANA_PASSWORD
     valueFrom:
      secretKeyRef:
       name: grafana-secret
       key: password
    # Dashboard UID of the Grafana instance
    - name: DASHBOARD_UID
     value: "abc123def456"
    # Mode of operation: SOT (Start of Test), EOT (End of Test), or Continuous
    - name: MODE
     value: "SOT"
    # Additional tags for the annotation
    - name: ADDITIONAL_TAGS
     value: "chaos,kubernetes,pod-delete"
  runProperties:
   timeout: "30s"
   interval: "1s"
   iterations: 1
   maxRetries: 1
   initialDelay: ""
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Grafana chaos annotation action annotates the grafana dashboard to highlight the chaos duration.

**Infrastructure type**
- **Kubernetes**

**Use cases**

Grafana Chaos Annotation action helps you:
- Visualize chaos injection periods directly on Grafana dashboards
- Correlate chaos events with metrics, logs, and alerts
- Track experiment timeline alongside application performance metrics
- Improve incident analysis and post-chaos debugging
- Create visual markers for chaos engineering activities