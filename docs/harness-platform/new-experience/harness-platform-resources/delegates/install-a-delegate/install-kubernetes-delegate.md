---
title: "install-kubernetes-delegate"
path: /harness-platform/new-experience/harness-platform-resources/delegates/install-a-delegate/install-kubernetes-delegate.md
depth: 5
in_degree: 7
out_degree: 4
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to that route work to Delegate 3.x.
- How to .
- How to and .
- How to for CI stages, .
* * *

## Feature flagsDirect link to heading(feature-flags)

To use Delegate 3.x for different operations, you need to enable the appropriate feature flags in your Harness account:

Feature flag

Purpose

When to enable

`CI_V0_K8S_BUILDS_USE_RUNNER`

Routes CI stages with Kubernetes infrastructure to Delegate 3.x

Enable this if you want all CI stages with Kubernetes infrastructure to use Delegate 3.x account-wide. Alternatively, you can use a stage variable `HARNESS_CI_INTERNAL_ROUTE_TO_RUNNER` set to `true` for individual stages.

`PL_USE_RUNNER`

Enables Delegate 3.x for connector tests and secret manager operations

Enable this to use Delegate 3.x for connector connectivity tests and secret manager operations \(create, update, rename, delete secrets\).

Feature flags are account-level settings. Contact your Harness administrator to enable these flags if you do not have the necessary permissions.
* * *

## Get account ID, token, and Harness URLDirect link to heading(get-account-id-token-and-harness-url)

Before installing the delegate, you need to obtain your Harness account credentials. These values are required for the delegate to authenticate and connect to the Harness platform. Perform the following steps to get them:
1. In the left navigation, go to **Resources** and select **Delegates**.
2. Click **\+ New Delegate**.
3. Select **Docker** as the installation type. Even though you are installing in Kubernetes, selecting Docker prompts you for the required credentials.
4. Copy the values from the installation command:
  - `ACCOUNT_ID`: Your Harness account identifier
  - `DELEGATE_TOKEN`: Authentication token for the delegate
  - `MANAGER_HOST_AND_PORT`: Your Harness platform URL
Save these values for the next step. In the following sections, these will be referred to as your **Account ID**, **Delegate Token**, and **Harness URL**, respectively.
* * *

## Install the delegate in KubernetesDirect link to heading(install-the-delegate-in-kubernetes)

The Kubernetes delegate is deployed using a manifest that includes a namespace, a service account, RBAC permissions, secrets, a deployment, and a horizontal pod autoscaler.

### Download the Kubernetes manifestDirect link to heading(download-the-kubernetes-manifest)

Copy the Kubernetes manifest YAML below and save it to a file named `delegate_deployment.yaml` \(or any name you prefer\) on your local machine:

Click to view the complete Kubernetes manifest

### Configure the manifestDirect link to heading(configure-the-manifest)

Open the downloaded YAML file and replace the placeholders in the following table with your actual values:

Placeholder

Description

Example

`PUT_YOUR_DELEGATE_NAMESPACE`

Kubernetes namespace for the delegate

`harness-delegate`

`PUT_YOUR_DELEGATE_NAME`

Name for your delegate

`k8s-delegate`

`PUT_YOUR_DELEGATE_TOKEN`

Delegate token \(obtained in previous step\)

Base64-encoded token

`PUT_YOUR_DELEGATE_IMAGE`

Delegate container image

`us-docker.pkg.dev/gar-prod-setup/harness-public/harness/delegate:3.5.0`

`PUT_YOUR_ACCOUNT_ID`

Account ID \(obtained in previous step\)

Your Harness account ID

`PUT_YOUR_MANAGER_ENDPOINT`

Harness URL \(obtained in previous step\)

`https://app.harness.io`

`PUT_YOUR_DELEGATE_TAGS`

Comma-separated delegate tags

`k8s,runner,production`

**Delegate tags**: The `HARNESS_DELEGATE_TAGS` environment variable accepts a comma-separated string of tags. You can specify multiple tags to organize and filter delegates. For example: `k8s,runner,production,qa-signoff-k8s`. These tags are used when selecting delegates for connectors and pipeline stages.

### Deploy the delegateDirect link to heading(deploy-the-delegate)

After you configure all the placeholders in the manifest, apply it to your Kubernetes cluster:

The manifest creates the following Kubernetes resources:
- **Namespace**: Isolated environment for the delegate
- **ServiceAccount**: Kubernetes service account for the delegate pod
- **ClusterRoleBinding**: Grants cluster-admin permissions to the service account
- **Secret**: Stores the delegate token securely
- **Deployment**: Manages the delegate pod lifecycle
- **HorizontalPodAutoscaler**: Automatically scales the delegate based on CPU usage

### Verify installationDirect link to heading(verify-installation)

After applying the manifest, verify that the delegate is running:

You should see a pod with your delegate name in a `Running` state. Check the pod logs to ensure it is connecting to Harness:

After the pod is running, go to **Resources** -> **Delegates** in the Harness UI. Your new delegate should appear in the list with a **Connected** status, indicating it is successfully communicating with the Harness platform.
* * *

## Use the Kubernetes delegateDirect link to heading(using-the-kubernetes-delegate)

After your delegate is installed and connected, you can use it for CI stages with Kubernetes infrastructure, connector tests, and secret manager operations.

### CI stage with Kubernetes infrastructureDirect link to heading(ci-stage-with-kubernetes-infrastructure)

To use Delegate 3.x for CI builds, configure your pipeline stage to use Kubernetes infrastructure and route tasks to it.

**Create a Kubernetes cluster connector**

Perform the following steps to create the connector:
1. In your Harness project, go to **Connectors** and create a new **Kubernetes Cluster** connector.
2. In the **Overview** step, enter a name for your connector and click **Continue**.
3. In the **Details** step, select **Use the credentials of a specific Harness Delegate \(IAM role, service account, etc\)**.
4. In the **Delegates Setup** step, configure delegate selection:
  - Select **Only use Delegates with all of the following tags**
  - Add tags that match your delegate tags \(the tags you specified in `HARNESS_DELEGATE_TAGS` during installation\)
  - Verify that your delegate appears in the matching delegates list with a green checkmark
5. Save the connector. You may see a connector test error. This is expected because connector tests are not fully supported for Delegate 3.x. The connector works correctly even if the test connection is not successful.

**Configure CI stage infrastructure**

Perform the following steps to configure the stage infrastructure:
1. In your CI pipeline stage, go to the **Infrastructure** tab.
2. Select **Kubernetes** as your infrastructure type.
3. Select the Kubernetes cluster connector you created.
4. Specify a namespace where the builds will run. This should be a pre-existing namespace in your cluster.

**Enable Delegate 3.x routing**

To route CI tasks to Delegate 3.x, use one of the following options:
- **Use a stage variable** \(recommended for testing\): Go to your pipeline stage's **Advanced** tab, add a variable named `HARNESS_CI_INTERNAL_ROUTE_TO_RUNNER`, and set its value to `true`. This enables Delegate 3.x routing for that specific stage only.
- **Enable the feature flag** \(account-wide\): Enable `CI_V0_K8S_BUILDS_USE_RUNNER` in your Harness account \(go to for details\). This routes all CI stages with Kubernetes infrastructure to Delegate 3.x, while still respecting the delegate selectors configured in your Kubernetes connectors.

### Connector tests and secret manager operationsDirect link to heading(connector-tests-and-secret-manager-operations)

Perform the following steps to use Delegate 3.x for connector connectivity tests and secret manager operations \(create, update, rename, and delete secrets\):
1. Enable the feature flag `PL_USE_RUNNER` in your Harness account \(go to for details\).
2. In your connector's **Delegates Setup** section, select delegate tags that match your delegate installation.
3. When the tags match, Harness automatically uses the delegate for connector tests and secret manager operations.

For the full list of connectors supported by Delegate 3.x, go to on the Feature Parity page.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

The connector test fails after you save it

This is expected for Delegate 3.x. Connector tests are not fully supported, but the connector still works correctly even if the test connection does not succeed.

CI tasks are not routed to Delegate 3.x

Confirm that you set the `HARNESS_CI_INTERNAL_ROUTE_TO_RUNNER` stage variable \(or enabled the `CI_V0_K8S_BUILDS_USE_RUNNER` feature flag\). Also confirm that your delegate tags in the connector's **Delegates Setup** section match the tags set in `HARNESS_DELEGATE_TAGS` during installation.

Connector connectivity tests or secret manager operations are not using Delegate 3.x

Confirm that the `PL_USE_RUNNER` feature flag is enabled and that the delegate tags configured on the connector match your Delegate 3.x installation.
* * *

## Next stepsDirect link to heading(related-concepts)
- [Delegate 3.x Overview](../../../../../harness-platform/new-experience/harness-platform-resources/delegates/delegate-overview.md)
- [Feature Parity](../../../../../harness-platform/new-experience/harness-platform-resources/delegates/feature-parity.md)

| [Previous Install a Local Delegate on Windows](../../../../../harness-platform/new-experience/harness-platform-resources/delegates/install-a-delegate/install-delegate-windows.md) | [Next Delegate Configuration Reference](../../../../../harness-platform/new-experience/harness-platform-resources/delegates/install-a-delegate/configure-delegate.md) |

Last updated 11 days ago

Was this helpful?
```
apiVersion: v1
kind: Namespace
metadata:
 name: "PUT_YOUR_DELEGATE_NAMESPACE"

---

apiVersion: v1
kind: ServiceAccount
metadata:
 name: "PUT_YOUR_DELEGATE_NAME"
 namespace: "PUT_YOUR_DELEGATE_NAMESPACE"

---

apiVersion: rbac.authorization.k8s.io/v1
kind: ClusterRoleBinding
metadata:
 name: "PUT_YOUR_DELEGATE_NAME"
subjects:
 - kind: ServiceAccount
  name: "PUT_YOUR_DELEGATE_NAME"
  namespace: "PUT_YOUR_DELEGATE_NAMESPACE"
roleRef:
 kind: ClusterRole
 name: cluster-admin
 apiGroup: rbac.authorization.k8s.io

---

apiVersion: v1
kind: Secret
metadata:
 name: "PUT_YOUR_DELEGATE_NAME"
 namespace: "PUT_YOUR_DELEGATE_NAMESPACE"
type: Opaque
data:
 HARNESS_DELEGATE_TOKEN: "PUT_YOUR_DELEGATE_TOKEN"

---

apiVersion: apps/v1
kind: Deployment
metadata:
 labels:
  harness.io/name: "PUT_YOUR_DELEGATE_NAME"
 name: "PUT_YOUR_DELEGATE_NAME"
 namespace: "PUT_YOUR_DELEGATE_NAMESPACE"
spec:
 replicas: 1
 minReadySeconds: 10
 selector:
  matchLabels:
   harness.io/name: "PUT_YOUR_DELEGATE_NAME"
 template:
  metadata:
   labels:
    harness.io/name: "PUT_YOUR_DELEGATE_NAME"
   annotations:
    prometheus.io/scrape: "true"
    prometheus.io/port: "3000"
    prometheus.io/path: "/metrics"
  spec:
   serviceAccountName: "PUT_YOUR_DELEGATE_NAME"
   terminationGracePeriodSeconds: 600
   restartPolicy: Always
   containers:
   - image: "PUT_YOUR_DELEGATE_IMAGE"
    imagePullPolicy: Always
    name: delegate
    securityContext:
     allowPrivilegeEscalation: false
     runAsUser: 0
    resources:
     limits:
      memory: "256Mi"
     requests:
      cpu: "0.5"
      memory: "256Mi"
    livenessProbe:
     httpGet:
      path: /health
      port: 3000
     initialDelaySeconds: 10
     periodSeconds: 10
     failureThreshold: 5
     timeoutSeconds: 5
    readinessProbe:
     httpGet:
      path: /health
      port: 3000
     initialDelaySeconds: 5
     periodSeconds: 10
     failureThreshold: 5
     timeoutSeconds: 5
    envFrom:
    - secretRef:
      name: "PUT_YOUR_DELEGATE_NAME"
    env:
    - name: HARNESS_ACCOUNT_ID
     value: "PUT_YOUR_ACCOUNT_ID"
    - name: MANAGER_HOST_AND_PORT
     value: "PUT_YOUR_MANAGER_ENDPOINT"
    - name: HARNESS_DELEGATE_NAME
     value: "PUT_YOUR_DELEGATE_NAME"
    - name: HARNESS_DELEGATE_TAGS
     value: "PUT_YOUR_DELEGATE_TAGS"
    - name: POD_NAMESPACE
     valueFrom:
      fieldRef:
       fieldPath: metadata.namespace
    - name: POD_SERVICE_ACCOUNT_NAME
     valueFrom:
      fieldRef:
       fieldPath: spec.serviceAccountName

---

apiVersion: autoscaling/v1
kind: HorizontalPodAutoscaler
metadata:
  name: "PUT_YOUR_DELEGATE_NAME"
  namespace: "PUT_YOUR_DELEGATE_NAMESPACE"
  labels:
    harness.io/name: "PUT_YOUR_DELEGATE_NAME"
spec:
 scaleTargetRef:
  apiVersion: apps/v1
  kind: Deployment
  name: "PUT_YOUR_DELEGATE_NAME"
 minReplicas: 1
 maxReplicas: 1
 targetCPUUtilizationPercentage: 99
```
```bash
kubectl apply -f delegate_deployment.yaml
```
```bash
kubectl get pods -n <your-delegate-namespace>
```
```bash
kubectl logs -n <your-delegate-namespace> <delegate-pod-name> -f
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

**CLOSED BETA**

Delegate 3.x is in closed beta and available to selected users only. Access is determined by the product team. Go to [Feature Parity](../../../../../harness-platform/new-experience/harness-platform-resources/delegates/feature-parity.md) for current supported use cases.

This topic describes how to install Delegate 3.x in a Kubernetes cluster. The Kubernetes delegate runs as a deployment in your cluster and can execute CI builds and other Harness tasks. For supported connectors, CI steps, secret managers, and module support by deployment type, go to [Feature Parity](../../../../../harness-platform/new-experience/harness-platform-resources/delegates/feature-parity.md), which is the single source of truth and is kept up to date as support expands.

To understand Delegate 3.x, including architecture and how it compares to the legacy delegate, go to the [Delegate 3.x Overview](../../../../../harness-platform/new-experience/harness-platform-resources/delegates/delegate-overview.md).