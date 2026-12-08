---
title: "kubernetes-autostopping-quick-start-guide"
path: /cloud-cost-management/resources/autostopping-guides/kubernetes-autostopping-quick-start-guide.md
depth: 3
in_degree: 2
out_degree: 4
images_b64: 0
---
### Install a sample applicationDirect link to heading(install-a-sample-application)

To test AutoStopping, you can use a sample nginx application.

To install this sample application, apply the following YAML in your Kubernetes cluster. This installs a demo application named `autostopping-sample-app` that runs three pods running nginx in the `autostopping-sample` namespace.

```
apiVersion: v1
kind: Namespace
metadata:
 name: autostopping-sample

---

apiVersion: apps/v1
kind: Deployment
metadata:
 name: autostopping-sample-app
 namespace: autostopping-sample
 labels:
  app: autostopping-sample-app
spec:
 replicas: 1
 selector:
  matchLabels:
   app: autostopping-sample-app
 template:
  metadata:
   labels:
    app: autostopping-sample-app
  spec:
   containers:
   - name: autostopping-sample-app
    image: nginx:1.14.2
    ports:
    - containerPort: 80

---

apiVersion: v1
kind: Service
metadata:
 name: autostopping-sample-svc
 namespace: autostopping-sample
spec:
 selector:
  app: autostopping-sample-app
 ports:
  - protocol: TCP
   port: 80
   targetPort: 80
```
### Supported ingress controllers for Kubernetes AutoStoppingDirect link to heading(supported-ingress-controllers-for-kubernetes-autostopping)

Kubernetes AutoStopping support is fully available for the following ingress controllers and API gateways:
- Nginx
- [Istio](../../../cloud-cost-management/resources/autostopping-guides/kubernetes-autostopping-for-istio.md)
- [Traefik](../../../cloud-cost-management/resources/autostopping-guides/kubernetes-autostopping-traefik.md)
- [Ambassador](../../../cloud-cost-management/resources/autostopping-guides/kubernetes-autostopping-ambassador.md)
- HAProxy
1. You will need the following options set on your NGINX Ingress Controller:
1. Expose your application by creating an ingress rule. Apply the following YAML to the cluster.
1. Create an AutoStopping Rule. Before applying this YAML, make sure that the `cloud-connector-id` is updated and the namespace of the Rule is the same as the `autostopping-sample-app` application.

Your sample application is now managed by an AutoStopping Rule called `autostopping-sample-ru`.
1. Expose your application by creating an ingress rule.

Your sample application is now managed by an AutoStopping Rule called `autostopping-sample-rule`.

| [Previous AutoStopping VMs over SSH](../../../cloud-cost-management/resources/autostopping-guides/vm-ssh-preflight.md) | [Next Kubernetes AutoStopping for Istio](../../../cloud-cost-management/resources/autostopping-guides/kubernetes-autostopping-for-istio.md) |

Last updated 2 months ago

Was this helpful?
```
allow-snippet-annotations: true
annotations-risk-level: Critical
```
```typescript
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
 name: autostopping-sample-ig
 namespace: autostopping-sample
 annotations:
  nginx.ingress.kubernetes.io/rewrite-target: /
spec:
 ingressClassName: nginx
 rules:
 - http:
   paths:
   - path: /
    pathType: Prefix
    backend:
     service:
      name: autostopping-sample-svc
      port:
       number: 80
```
```
apiVersion: ccm.harness.io/v1
kind: AutoStoppingRule
metadata:
 name: autostopping-sample-rule
 namespace: autostopping-sample
 annotations:
   harness.io/cloud-connector-id: Lightwing_Non_Prod
spec:
  service:
    name: autostopping-sample-svc
    port: 80
  ingress:
    name: autostopping-sample-ig
    controllerName: nginx
  idleTimeMins: 5
  ahideProgressPage: false
```
```typescript
apiVersion: networking.istio.io/v1alpha3
kind: VirtualService
metadata:
 name: httpbin
 namespace: autostopping-sample
spec:
 gateways:
 - http-gateway
 http:
 - match:
  - uri:
    prefix: /autostopping-test
  route:
  - destination:
    port:
     number: 80
    host: autostopping-sample-svc
```
```
apiVersion: ccm.harness.io/v1
kind: AutoStoppingRule
metadata:
  name: autostopping-sample-rule
  namespace: autostopping-sample
  annotations:
    harness.io/cloud-connector-id: [CloudConnectorID]
spec:
  service:
    name: autostopping-sample-svc
    port: 80
  istio:
    virtualServices:
     - httpbin
  idleTimeMins: 5
  hideProgressPage: false
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This tutorial explains how to create and test an AutoStopping rule for your Kubernetes cluster.