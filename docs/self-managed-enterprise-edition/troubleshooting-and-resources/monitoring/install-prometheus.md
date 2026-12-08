---
title: "Transfer chart to jumpbox or airgap environment"
path: /self-managed-enterprise-edition/troubleshooting-and-resources/monitoring/install-prometheus.md
depth: 3
in_degree: 3
out_degree: 2
images_b64: 0
---
# Transfer chart to jumpbox or airgap environment
helm install prometheus ./kube-prometheus -f override-prometheus.yaml -n prometheus --create-namespace
```
```bash
kubectl port-forward -n prometheus svc/prometheus-kube-prometheus-prometheus 9090:9090
```
```typescript
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
name: prometheus-ingress
namespace: prometheus
spec:
ingressClassName: <PrometheusNginxIngressClass>
rules:
 - http:
paths:
   - path: /
pathType: ImplementationSpecific
backend:
service:
name: prometheus-kube-prometheus-prometheus
port:
number: 9090
```
```typescript
apiVersion: networking.istio.io/v1alpha3
kind: VirtualService
metadata:
name: prometheus-virtualservice
namespace: prometheus
spec:
gateways:
 - <PrometheusGateway>
http:
 - match:
  - uri:
prefix: /
name: prometheus
rewrite:
uri: /
route:
  - destination:
host: prometheus-kube-prometheus-prometheus
port:
number: 9090
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

### Install open source PrometheusDirect link to heading(install-open-source-prometheus)

Harness supports using open source Prometheus to monitor your self-managed enterprise edition deployment. This guide walks you through installing Prometheus using the Bitnami `kube-prometheus` Helm chart and the `monitoring.coreos.com` CRDs.

### Before you beginDirect link to heading(before-you-begin)

Confirm you have Helm 3 and access to your Kubernetes cluster before you install Prometheus.

### PrerequisitesDirect link to heading(prerequisites)
- Helm 3 installed
- Access to your Kubernetes cluster
- Namespace `prometheus` \(or any preferred namespace\)
* * *

### Step 1: Configure Prometheus settingsDirect link to heading(step-1-configure-prometheus-settings)

Create an override file `override-prometheus.yaml` to customize resources and enable Prometheus to scrape metrics from pods using annotations:

```
prometheus:
resourcesPreset: "large"
image:
repository: bitnamilegacy/prometheus
thanos:
image:
repository: bitnamilegacy/thanos
additionalScrapeConfigs:
enabled: true
type: internal
internal:
jobList:
   - job_name: 'kubernetes-pods'
scrape_interval: 30s
kubernetes_sd_configs:
    - role: pod
relabel_configs:
    - source_labels: [__meta_kubernetes_pod_annotation_prometheus_io_scrape]
action: keep
regex: true
    - source_labels: [__meta_kubernetes_pod_annotation_prometheus_io_path]
action: replace
target_label: __metrics_path__
regex: (.+)
    - source_labels: [__address__, __meta_kubernetes_pod_annotation_prometheus_io_port]
action: replace
regex: ([^:]+)(?::\d+)?;(\d+)
replacement: $1:$2
target_label: __address__
    - action: labelmap
regex: __meta_kubernetes_pod_label_(.+)
    - source_labels: [__meta_kubernetes_namespace]
action: replace
target_label: kubernetes_namespace
    - source_labels: [__meta_kubernetes_pod_name]
action: replace
target_label: kubernetes_pod_name
kube-state-metrics:
image:
repository: bitnamilegacy/kube-state-metrics
node-exporter:
image:
repository: bitnamilegacy/node-exporter
operator:
image:
repository: bitnamilegacy/prometheus-operator
alertmanager:
image:
repository: bitnamilegacy/alertmanager
blackboxExporter:
image:
repository: bitnamilegacy/blackbox-exporter
thanosRuler:
image:
repository: bitnamilegacy/thanos
```
> This chart automatically installs the necessary CRDs. Use the `--skip-crds` flag in the Helm install command if you want to avoid CRD installation.
* * *

### Step 2: Install the Bitnami Kube-Prometheus chartDirect link to heading(step-2-install-the-bitnami-kube-prometheus-chart)

#### For connected environments:Direct link to heading(for-connected-environments)

#### For air-gapped environments:Direct link to heading(for-air-gapped-environments)
* * *

### Step 3: Access PrometheusDirect link to heading(step-3-access-prometheus)

#### Option 1: Port forwardingDirect link to heading(option-1-port-forwarding)

Then visit: [http://localhost](http://localhost/)

#### Option 2: Expose via ingressDirect link to heading(option-2-expose-via-ingress)

#### Option 3: Expose via Istio VirtualServiceDirect link to heading(option-3-expose-via-istio-virtualservice)

### TroubleshootingDirect link to heading(troubleshooting)

If pods do not scrape metrics, confirm the target pod has the `prometheus.io/scrape` annotation set and that it is reachable on the configured port. If the CRD installation step fails, retry with `--skip-crds` and install the CRDs separately.

| [Previous Monitoring Options](../../../self-managed-enterprise-edition/troubleshooting-and-resources/monitoring/overview-and-enabling-metrics.md) | [Next Install Grafana](../../../self-managed-enterprise-edition/troubleshooting-and-resources/monitoring/install-grafana.md) |

Last updated 1 month ago

Was this helpful?
```bash
helm repo add bitnami https://charts.bitnami.com/bitnami
helm repo update
helm install prometheus oci://registry-1.docker.io/bitnamicharts/kube-prometheus \

-f override-prometheus.yaml -n prometheus --create-namespace
```
```
helm pull bitnami/kube-prometheus