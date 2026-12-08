---
title: "adding-dashboards"
path: /self-managed-enterprise-edition/troubleshooting-and-resources/monitoring/adding-dashboards.md
depth: 3
in_degree: 3
out_degree: 2
images_b64: 0
---
GF_SECURITY_ADMIN_PASSWORD: password # <-- Modify password
---
apiVersion: grafana.integreatly.org/v1beta1
kind: Grafana
metadata:
name: grafana-instance
labels:
dashboards: "grafana-instance"
namespace: grafana
spec:
external:
url: http://grafana.grafana.svc.cluster.local # <-- Grafana endpoint
adminPassword:
name: grafana-admin-credentials
key: GF_SECURITY_ADMIN_PASSWORD
adminUser:
name: grafana-admin-credentials
key: GF_SECURITY_ADMIN_USER
```
```bash
kubectl apply -f grafana.yaml
```
```
git clone https://github.com/harness/harness-dashboards.git
cd harness-dashboards/chart
```
```bash
helm install harness-dashboards . -n grafana
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

### Before you beginDirect link to heading(before-you-begin)

Have a running Grafana instance and cluster access before you install the Grafana Operator.

### OverviewDirect link to heading(overview)

Harness provides curated dashboards for multiple modules such as CI, CD, STO, Platform and many more. To manage these dashboards efficiently, we recommend using the **Grafana Operator**, which allows you to:
- Deploy dashboards as Kubernetes custom resources \(CRs\).
- Maintain your monitoring setup via GitOps or Helm.
- Separate dashboards into logical folders using folder CRs.
- Automatically sync dashboards into your Grafana instance.

This guide walks you through installing the operator, connecting it to a running Grafana instance, and syncing dashboards from the Harness open-source dashboards repository.

### Install Grafana OperatorDirect link to heading(install-grafana-operator)

To install the Grafana Operator via Helm:

**NOTE**

We recommend using grafana operator v5.16.0 and above having several fixes with grafana operator specially related to Grafana Folders struct.

```bash
helm upgrade -i grafana-operator oci://ghcr.io/grafana/helm-charts/grafana-operator -n grafana
```
> This creates the operator in the `grafana` namespace, which will monitor and reconcile Grafana-related custom resources.

### Connect the Operator to GrafanaDirect link to heading(connect-the-operator-to-grafana)

The Grafana Operator needs credentials and the endpoint URL of your running Grafana instance to sync resources. This is done by defining a `Secret` and a `Grafana` custom resource.

Create a file named `grafana.yaml`:

Apply it in your cluster:
* * *

### Install and sync Harness dashboardsDirect link to heading(install-and-sync-harness-dashboards)

To install Harness-maintained dashboards and automatically sync them into your Grafana instance:
1. Clone the dashboards repo:
2. Install dashboards using Helm:

Once deployed, the Grafana Operator will sync these resources into your Grafana instance. The dashboards will be organized under a top-level folder titled **Harness**, containing subfolders for each module \(e.g., Platform, CI, CD\) and further grouped by services.

### TroubleshootingDirect link to heading(troubleshooting)

If dashboards do not sync, confirm the Grafana Operator can reach the `external.url` endpoint and that the admin credentials secret referenced in your `Grafana` custom resource is correct.

### SummaryDirect link to heading(summary)

You’ve now set up a scalable and declarative way to manage dashboards using the Grafana Operator. This approach enables structured, version-controlled observability tailored for your Harness environment.

| [Previous Enabling Tracing for Harness Leveraging OpenTelemetry](../../../self-managed-enterprise-edition/troubleshooting-and-resources/monitoring/enabling-tracing.md) | [Next Enable Redis Stream Monitors](../../../self-managed-enterprise-edition/troubleshooting-and-resources/monitoring/enable-redis-stream-monitors.md) |

Last updated 1 month ago

Was this helpful?
```
apiVersion: v1
kind: Secret
metadata:
name: grafana-admin-credentials
namespace: grafana
stringData:
GF_SECURITY_ADMIN_USER: admin # <-- Modify username