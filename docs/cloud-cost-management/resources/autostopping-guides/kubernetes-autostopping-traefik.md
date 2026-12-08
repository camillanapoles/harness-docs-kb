---
title: "kubernetes-autostopping-traefik"
path: /cloud-cost-management/resources/autostopping-guides/kubernetes-autostopping-traefik.md
depth: 3
in_degree: 3
out_degree: 2
images_b64: 0
---
### PrerequisitesDirect link to heading(prerequisites)

Make sure to meet the following prerequisites before you create an AutoStopping rule for Traefik.
- Make sure you are running at the least version 1.0.5 of `autostopping-controller` in your Kubernetes cluster.
- Traefik `ingressRoute` is configured and is routing traffic to the service as expected.
- Routing to external names is allowed in Traefik by setting the following flag: `--providers.kubernetescrd.allowexternalnameservices=true`
- You should have access to edit the Traefik ingressRoute.

Allowing traffic to external names by setting the flag `--providers.kubernetescrd.allowexternalnameservices=true` is required because the autostopping-router is an external name service for all other services.

### Set up your clusterDirect link to heading(set-up-your-cluster)

Create an AutoStopping rule in your cluster, either through the Harness UI or by applying YAML directly on the cluster of the form:

```bash
apiVersion: ccm.harness.io/v1
kind: AutoStoppingRule
metadata:
  name: test-rule
  namespace: default
  annotations:
    harness.io/cloud-connector-id: CloudAccountID
spec:
  service:
    name: echo
    port: 8080
  traefik:
    ingressRoute: httpbin
  idleTimeMins: 5
  hideProgressPage: false
```
After applying the YAML, an AutoStopping Rule is created in your cluster for service echo which is running on port 8080.

### Create Traefik middleware to pass the extra-headerDirect link to heading(create-traefik-middleware-to-pass-the-extra-header)

This header sends the AutoStoppingRule header to all the associated ingress routes.

The `AutoStoppingRule` header should be set to a value following the pattern `<namespace>-<rule>` which can be found from the metadata of the `AutoStoppingRule` you created above.

### Change IngressRouteDirect link to heading(change-ingressroute)

Once the Traefik ingressRoute is supported as a first class entity for AutoStopping, these changes will be automated.

After creating the AutoStopping Rule, make the following changes in your Traefik IngressRoute:
1. Change the destination

*From*

*To*
1. Add header middleware. Under the spec for the ingressroute, add the middleware that was created earlier.

Your ingressRoute should be similar to the following:

Now your traffic flows through the autostopping-router and the AutoStopping rule takes actions based on activity and inactivity.

| [Previous Kubernetes AutoStopping for Istio](../../../cloud-cost-management/resources/autostopping-guides/kubernetes-autostopping-for-istio.md) | [Next Kubernetes Autostopping eBPF](../../../cloud-cost-management/resources/autostopping-guides/kubernetes-v.md) |

Last updated 2 months ago

Was this helpful?
```
apiVersion: traefik.io/v1alpha1
kind: Middleware
metadata:
 name: test-rule-header
spec:
 headers:
  customRequestHeaders:
   AutoStoppingRule: default-test-rule
```
```bash
services:
- kind: Service
 name: echo
 port: 8080
```
```
services:
- kind: Service
 name: autostopping-router
 port: 80
```
```
....
middlewares:
 - name: test-rule-header
.....
```
```bash
apiVersion: traefik.io/v1alpha1
kind: IngressRoute
metadata:
 annotations:
  helm.sh/hook: post-install,post-upgrade
 name: echo-traefik
 labels:
  app: echo
  traefik_version: 10.20.1
spec:
 routes:
 - kind: Rule
  match: Host(`someip.nip.io`)
  services:
  - kind: Service
   name: autostopping-router
   port: 80
  middlewares:
   - name: test-rule-header
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Learn how to create AutoStopping rules for Kubernetes with the Traefik ingress controller.